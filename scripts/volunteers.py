#!/usr/bin/env python3
"""The volunteers section of README.md and README.en.md.

    python3 scripts/volunteers.py render            # rewrite the section from the data files (offline)
    python3 scripts/volunteers.py sync [--dry-run]  # read GitHub, update volunteers.json, comment, render

`sync` runs every day in .github/workflows/volunteers.yml. `--dry-run` (or DRY_RUN=true) prints what
it would do and changes nothing: no file, no comment, no closed issue.

Data files (repo root):
- volunteers.json: written by `sync`, one entry per claim issue whose author opened an Arabic PR:
  {"issue": 2, "login": "account", "repo": "owner/name", "pr": 784, "state": "open" | "merged"}.
  To take somebody off the list, close their claim issue and delete their entry.
- volunteers-credits.json: edited by hand, for credit that cannot be detected (a review, for example):
  {"login": "account", "repo": "owner/name", "pr": 12, "ar": "راجع الترجمة", "en": "Reviewed the translation"}.
  "repo" and "pr" are optional. "ar" and "en" are short plain text (no links, no markup).

A claim is an open issue in this repo whose title starts with "حجز:" or that has the label `claim`,
written by anybody except the repo owner. The claimed project is the "Project link" field of the
claim form, or else the `owner/name` right after "حجز:" in the title.

Which PR counts for a claim (find_pr):
- it is in the claimed project and its author is the account that wrote the claim;
- it was created after the claim, or at most EARLY_DAYS before it (some people open the PR first);
- it is open or merged (a PR closed without merge is never listed);
- its title, body or branch name mentions Arabic: "arabic", "عرب" (عربي، العربية), "تعريب",
  "taareeb", or an `ar` / `ar-XX` / `ar_XX` locale code standing alone (`ar.json`, `locales/ar`,
  `README.ar-EG.md`, "(ar)"). "RTL" alone is not enough.
The newest such PR wins.

Safety rules:
- Issue text is untrusted. Only an account name, an owner/name and numbers that pass the strict
  patterns below ever reach a URL or the README; titles and bodies are never copied anywhere.
- Every request goes to api.github.com. A failed request (network, rate limit, 404) changes nothing
  for that claim: nobody is removed, no comment is posted, no issue is closed.
- A claim gets at most one reminder and one thank-you: both carry a hidden marker that is looked up
  in the issue's comments before posting.
- Volunteers' PRs never enter prs.json, LIST.md or the totals.
"""
import datetime
import html
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "volunteers.json"
CREDITS = ROOT / "volunteers-credits.json"
READMES = (("README.md", True), ("README.en.md", False))
HOME = "moamen-ui/taareeb"
API = "https://api.github.com"
BEGIN, END = "<!-- volunteers:begin -->", "<!-- volunteers:end -->"

CLAIM_PREFIX = "حجز:"
CLAIM_LABEL = "claim"
EARLY_DAYS = 30      # a PR may be this much older than its claim
STALE_DAYS = 14      # a claim without a PR gets one reminder after this
MAX_CLAIMS = 50      # claims looked at per run, oldest first
MAX_CANDIDATES = 5   # PRs opened per claim
NUDGE = "<!-- taareeb-volunteers:nudge -->"
THANKS = "<!-- taareeb-volunteers:thanks -->"
BOT = "github-actions[bot]"

LOGIN = r"[A-Za-z0-9](?:-?[A-Za-z0-9]){0,38}"
NAME = r"[A-Za-z0-9._-]{1,100}"
LOGIN_RE = re.compile(LOGIN)
REPO_RE = re.compile(rf"({LOGIN})/({NAME})")
LINK_RE = re.compile(rf"\s*(?:https?://(?:www\.)?github\.com/)?({LOGIN})/({NAME})")
FIELD_RE = re.compile(r"^###[^\n]*Project link[^\n]*\n+([^\n]+)", re.M)
ARABIC_RE = re.compile(
    r"(?i:arabic|taareeb)|عرب|تعريب"
    r"|(?<![A-Za-z0-9])ar(?:[-_][A-Za-z]{2,4})?(?![A-Za-z0-9])")
TEXT_RE = re.compile(r"(?!.*://)[^|<>\[\]()`*_~\\\n\r]{1,80}")


class ApiError(Exception):
    pass


# A failed request, or an answer that does not have the expected shape: both leave things as they are.
FAILED = (ApiError, KeyError, TypeError, ValueError, AttributeError)


# ---------- validation ----------

def valid_login(s):
    return s if isinstance(s, str) and LOGIN_RE.fullmatch(s) else None


def valid_repo(s):
    """'owner/name' if s is exactly a GitHub repository name, else None."""
    m = REPO_RE.fullmatch(s) if isinstance(s, str) else None
    if not m or m.group(2) in (".", "..") or m.group(2).endswith(".git"):
        return None
    return s


def repo_at_start(text):
    """The owner/name (or github.com link) that `text` starts with, else None."""
    m = LINK_RE.match(text or "")
    if not m:
        return None
    name = m.group(2)
    if name.endswith(".git"):
        name = name[:-4]
    return valid_repo(f"{m.group(1)}/{name}")


def claimed_repo(title, body):
    field = FIELD_RE.search(body or "")
    if field:
        return repo_at_start(field.group(1))
    title = (title or "").strip()
    if title.startswith(CLAIM_PREFIX):
        return repo_at_start(title[len(CLAIM_PREFIX):])
    return None


def is_claim(issue, owner):
    if "pull_request" in issue:
        return False
    login = (issue.get("user") or {}).get("login") or ""
    if not valid_login(login) or login.lower() == owner.lower():
        return False
    labels = [l.get("name") for l in issue.get("labels") or [] if isinstance(l, dict)]
    return (issue.get("title") or "").strip().startswith(CLAIM_PREFIX) or CLAIM_LABEL in labels


def looks_arabic(*texts):
    return any(ARABIC_RE.search((t or "")[:20000]) for t in texts)


def when(stamp):
    return datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def check_entries(entries):
    """Entries of volunteers.json, checked. Raises ValueError on anything unexpected."""
    out = []
    for e in entries:
        if not (isinstance(e, dict) and valid_login(e.get("login")) and valid_repo(e.get("repo"))
                and type(e.get("pr")) is int and type(e.get("issue")) is int
                and e.get("state") in ("open", "merged")):
            raise ValueError(f"volunteers.json: bad entry {e!r}")
        out.append({k: e[k] for k in ("issue", "login", "repo", "pr", "state")})
    return sorted(out, key=lambda e: e["issue"])


def check_credits(credits):
    for c in credits:
        ok = (isinstance(c, dict) and valid_login(c.get("login"))
              and (c.get("repo") is None or valid_repo(c["repo"]))
              and (c.get("pr") is None or (type(c["pr"]) is int and c.get("repo")))
              and all(isinstance(c.get(k), str) and TEXT_RE.fullmatch(c[k]) for k in ("ar", "en")))
        if not ok:
            raise ValueError(f"volunteers-credits.json: bad entry {c!r}")
    return credits


# ---------- rendering ----------

def person(login):
    return (f'<img src="https://github.com/{login}.png?size=64" width="32" height="32" alt=""> '
            f"[{login}](https://github.com/{login})")


def project(repo):
    if not repo:
        return "—"
    return f"[{repo.split('/')[1].replace('_', chr(92) + '_')}](https://github.com/{repo})"


def pr_link(repo, pr):
    return f"[#{pr}](https://github.com/{repo}/pull/{pr})"


def section(ar, entries, credits):
    """The whole volunteers section, heading included, in Arabic or English."""
    states = {"open": "مفتوح", "merged": "مدموج"} if ar else {"open": "Open", "merged": "Merged"}
    rows = [f"| {person(e['login'])} | {project(e['repo'])} | {pr_link(e['repo'], e['pr'])} · {states[e['state']]} |"
            for e in sorted(check_entries(entries), key=lambda e: (e["state"] != "merged", e["issue"]))]
    for c in check_credits(credits):
        what = html.escape(c["ar" if ar else "en"].strip(), quote=False)
        if c.get("pr") is not None:
            what = f"{pr_link(c['repo'], c['pr'])} · {what}"
        rows.append(f"| {person(c['login'])} | {project(c.get('repo'))} | {what} |")
    if ar:
        lines = ["## المتطوعون", "",
                 "من يحجز مشروعًا ثم يفتح له طلب دمج (Pull Request) بالعربية يظهر حسابه هنا. يُحدَّث هذا القسم تلقائيًا كل يوم.", ""]
        head = "| المتطوع | المشروع | المساهمة |"
        last = ("تريد أن يظهر حسابك هنا؟ [احجز مشروعًا](../../issues/new?template=claim.yml) من "
                "[المشاريع المرشحة](CANDIDATES.md)، ثم افتح طلب الدمج في المشروع نفسه من الحساب ذاته.")
    else:
        lines = ["## Volunteers", "",
                 "Claim a project, open an Arabic pull request for it, and your account is listed here. "
                 "This section is updated automatically every day.", ""]
        head = "| Volunteer | Project | Contribution |"
        last = ("Want to be listed? [Claim a project](../../issues/new?template=claim.yml) from the "
                "[candidate projects](CANDIDATES.en.md), then open the pull request in that project "
                "from the same account.")
    if rows:
        lines += [head, "|---|---|---|", *rows, ""]
    return "\n".join(lines + [last])


def with_section(text, ar, entries=None, credits=None):
    """`text` (a README) with everything between the two markers replaced by the section."""
    if text.count(BEGIN) != 1 or text.count(END) != 1 or text.index(BEGIN) > text.index(END):
        raise ValueError("the README must hold the volunteers markers once, in order")
    entries = load(DATA) if entries is None else entries
    credits = load(CREDITS) if credits is None else credits
    before, rest = text.split(BEGIN)
    return f"{before}{BEGIN}\n{section(ar, entries, credits)}\n{END}{rest.split(END)[1]}"


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def render(entries=None):
    """Rewrite the section in both READMEs. Returns the names of the files that changed."""
    texts = [(name, (ROOT / name).read_text(encoding="utf-8"), ar) for name, ar in READMES]
    texts = [(name, old, with_section(old, ar, entries)) for name, old, ar in texts]
    for name, old, new in texts:
        if new != old:
            (ROOT / name).write_text(new, encoding="utf-8")
    return [name for name, old, new in texts if new != old]


# ---------- GitHub ----------

class SameHostOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith(API + "/"):
            raise urllib.error.HTTPError(newurl, code, "redirect away from api.github.com", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class GitHub:
    """The few GitHub REST calls we need. With dry_run, writes are printed and not sent."""

    def __init__(self, token=None, dry_run=False):
        self.token, self.dry_run = token, dry_run
        self.opener = urllib.request.build_opener(SameHostOnly)

    def _call(self, method, path, params=None, payload=None):
        url = API + urllib.parse.quote(path) + ("?" + urllib.parse.urlencode(params) if params else "")
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "taareeb-volunteers",
                   "X-GitHub-Api-Version": "2022-11-28"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        data = json.dumps(payload).encode() if payload is not None else None
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with self.opener.open(req, timeout=30) as res:
                return json.loads(res.read().decode("utf-8"))
        except (urllib.error.URLError, OSError, ValueError) as err:
            raise ApiError(f"{method} {path}: {err}") from None

    def get(self, path, **params):
        if path == "/search/issues":
            time.sleep(2.1)  # the search API allows 30 requests a minute
        return self._call("GET", path, params)

    def send(self, method, path, payload):
        if self.dry_run:
            print(f"  dry run, not sent: {method} {path}")
            return None
        return self._call(method, path, payload=payload)


def pr_state(pr):
    """'open', 'merged' or 'closed'. An answer that is not clearly a pull request is a failed lookup."""
    if not isinstance(pr, dict) or pr.get("state") not in ("open", "closed"):
        raise ApiError("unexpected pull request answer")
    if pr.get("merged") or pr.get("merged_at"):
        return "merged"
    return pr["state"]


def find_pr(gh, repo, login, claimed_at):
    """The entry fields of the Arabic PR `login` opened in `repo` (rule in the module docstring), or None."""
    found = gh.get("/search/issues", q=f"repo:{repo} is:pr author:{login}",
                   sort="created", order="desc", per_page=20)
    earliest = when(claimed_at) - datetime.timedelta(days=EARLY_DAYS)
    opened = 0
    for item in found.get("items") or []:
        number = item.get("number")
        if (type(number) is not int or not isinstance(item.get("pull_request"), dict)
                or when(item["created_at"]) < earliest
                or (item.get("state") != "open" and not (item.get("pull_request") or {}).get("merged_at"))):
            continue
        if opened == MAX_CANDIDATES:
            break
        opened += 1
        pr = gh.get(f"/repos/{repo}/pulls/{number}")
        state = pr_state(pr)
        base = valid_repo(((pr.get("base") or {}).get("repo") or {}).get("full_name"))
        if (state == "closed" or not base or base.lower() != repo.lower()
                or ((pr.get("user") or {}).get("login") or "").lower() != login.lower()
                or when(pr["created_at"]) < earliest
                or not looks_arabic(pr.get("title"), pr.get("body"), (pr.get("head") or {}).get("ref"))):
            continue
        return {"repo": base, "pr": number, "state": state}
    return None


def said(gh, home, issue, marker, owner):
    """True if the bot (or the owner) already posted a comment holding `marker` on the issue."""
    for page in range(1, 6):
        comments = gh.get(f"/repos/{home}/issues/{issue}/comments", per_page=100, page=page)
        if any(marker in (c.get("body") or "")
               and ((c.get("user") or {}).get("login") or "").lower() in (BOT, owner.lower())
               for c in comments):
            return True
        if len(comments) < 100:
            return False
    return True  # more than 500 comments: too many to be sure, stay silent


def nudge_text(repo):
    return (f"{NUDGE}\n"
            f"مرحبًا، مرّ {STALE_DAYS} يومًا على هذا الحجز ولم يُعثر بعد على طلب دمج بالعربية من هذا الحساب في `{repo}`. "
            "هل ما زال العمل على التعريب جاريًا؟ يكفي رد قصير هنا. وإن تغيّرت الخطة فيمكن إغلاق الحجز "
            "ليُتاح المشروع لمن يريد العمل عليه.\n\n"
            f"Hello, this claim is {STALE_DAYS} days old and we have not found an Arabic pull request from this "
            f"account in `{repo}` yet. Is the work still in progress? A short reply here is enough. If plans "
            "changed, the claim can be closed so that somebody else can take the project.")


def thanks_text(home, e):
    ref = f"`{e['repo']}#{e['pr']}`"  # in code marks: no cross-reference appears on the project's PR
    return (f"{THANKS}\n"
            f"تم دمج طلب الدمج {ref}. شكرًا على هذه المساهمة في تعريب المشروع! الحساب مذكور الآن في "
            f"[قسم المتطوعين](https://github.com/{home}#المتطوعون) بحالة «مدموج»، ولذلك يُغلق هذا الحجز.\n\n"
            f"{ref} was merged. Thank you for this contribution to Arabic support! The account is now listed "
            f"in the [volunteers section](https://github.com/{home}/blob/main/README.en.md#volunteers) as merged, so we "
            "are closing this claim.")


def sync(gh, home, entries, now, log=print):
    """One daily pass. Returns the new entries; comments and closes go through gh.send."""
    owner = home.split("/")[0]
    entries = check_entries(entries)

    # 1. Refresh the PRs already listed as open. A failed lookup keeps the entry as it is.
    kept = []
    for e in entries:
        if e["state"] == "open":
            try:
                state = pr_state(gh.get(f"/repos/{e['repo']}/pulls/{e['pr']}"))
            except FAILED as err:
                log(f"kept as is, lookup failed: {e['login']} {e['repo']}#{e['pr']} ({err})")
                state = "open"
            if state == "closed":
                log(f"removed, closed without merge: {e['login']} {e['repo']}#{e['pr']}")
                continue
            e["state"] = state
        kept.append(e)
    entries = kept
    by_issue = {e["issue"]: e for e in entries}

    # 2. Open claims: find a PR for the new ones, thank and close the merged ones, remind the stale ones.
    try:
        claims = []
        for page in range(1, 11):
            batch = gh.get(f"/repos/{home}/issues", state="open", sort="created", direction="asc",
                           per_page=100, page=page)
            claims += [i for i in batch if is_claim(i, owner)]
            if len(batch) < 100:
                break
    except FAILED as err:
        log(f"claims not read, nothing else done: {err}")
        return entries

    for issue in claims[:MAX_CLAIMS]:
        number, login = issue.get("number"), issue["user"]["login"]
        try:
            if type(number) is not int:
                raise ApiError("issue without a number")
            e = by_issue.get(number)
            if e is None:
                repo = claimed_repo(issue.get("title"), issue.get("body"))
                if not repo or repo.lower() == home.lower():
                    log(f"claim #{number}: no valid project link, skipped")
                    continue
                pr = find_pr(gh, repo, login, issue["created_at"])
                if pr is None:
                    age = (now - when(issue["created_at"])).days
                    if age >= STALE_DAYS and not said(gh, home, number, NUDGE, owner):
                        log(f"claim #{number}: no PR after {age} days, one reminder to {login}")
                        gh.send("POST", f"/repos/{home}/issues/{number}/comments", {"body": nudge_text(repo)})
                    else:
                        log(f"claim #{number}: no PR yet from {login} in {repo}")
                    continue
                e = {"issue": number, "login": login, **pr}
                entries.append(e)
                log(f"claim #{number}: listed {login} {e['repo']}#{e['pr']} ({e['state']})")
            if e["state"] == "merged":
                log(f"claim #{number}: {e['repo']}#{e['pr']} is merged, thank {login} and close the claim")
                if not said(gh, home, number, THANKS, owner):
                    gh.send("POST", f"/repos/{home}/issues/{number}/comments", {"body": thanks_text(home, e)})
                gh.send("PATCH", f"/repos/{home}/issues/{number}", {"state": "closed", "state_reason": "completed"})
        except FAILED as err:
            log(f"claim #{number}: left as is, lookup failed ({err})")
    return check_entries(entries)


def main(argv):
    dry = "--dry-run" in argv or os.environ.get("DRY_RUN", "").lower() == "true"
    command = [a for a in argv if not a.startswith("--")]
    if command == ["render"] and not dry:
        print("changed:", ", ".join(render()) or "nothing")
        return 0
    if command != ["sync"]:
        print(__doc__.split("\n\n")[1])
        return 2
    home = valid_repo(os.environ.get("GITHUB_REPOSITORY") or HOME)
    if not home:
        print("GITHUB_REPOSITORY is not an owner/name")
        return 2
    old = check_entries(load(DATA))
    gh = GitHub(os.environ.get("GITHUB_TOKEN") or None, dry_run=dry)
    new = sync(gh, home, old, datetime.datetime.now(datetime.timezone.utc))
    print(section(False, new, load(CREDITS)))
    if dry:
        print("\ndry run: no file written")
        return 0
    if new != old:
        DATA.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("changed:", ", ".join((["volunteers.json"] if new != old else []) + render(new)) or "nothing")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
