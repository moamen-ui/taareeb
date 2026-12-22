"""Tests for scripts/volunteers.py. No network: python3 -m unittest discover -s scripts"""
import contextlib
import datetime
import io
import unittest
import unittest.mock

import volunteers as v

HOME = "moamen-ui/taareeb"
NOW = datetime.datetime(2026, 12, 22, tzinfo=datetime.timezone.utc)
FEC = "thedaviddias/Front-End-Checklist"


class FakeGitHub:
    """Answers GETs from a dict keyed by path; a missing path is a failed request."""

    def __init__(self, answers):
        self.answers, self.sent = answers, []

    def get(self, path, **params):
        if path == "/search/issues":
            path = "search " + params["q"]
        if path not in self.answers:
            raise v.ApiError(f"no answer for {path}")
        return self.answers[path]

    def send(self, method, path, payload):
        self.sent.append((method, path, payload))


def claim(number, title, login="veyrion-dev", created="2026-12-21T13:20:32Z", body="", labels=()):
    return {"number": number, "title": title, "body": body, "created_at": created,
            "user": {"login": login}, "labels": [{"name": l} for l in labels]}


def pull(number, login="veyrion-dev", title="feat(i18n): add complete Arabic (ar) locale", state="open",
         merged=False, created="2026-12-21T13:25:45Z", ref="feat/x", repo=FEC, body=""):
    return {"number": number, "title": title, "body": body, "state": state, "merged": merged,
            "created_at": created, "user": {"login": login}, "head": {"ref": ref},
            "base": {"repo": {"full_name": repo}},
            "pull_request": {"merged_at": "2026-12-22T00:00:00Z" if merged else None}}


def world(claims, pulls=(), comments=None):
    """Answers for one repo state: open claims, the PRs of veyrion-dev in FEC, issue comments."""
    answers = {f"/repos/{HOME}/issues": claims,
               f"search repo:{FEC} is:pr author:veyrion-dev": {"items": list(pulls)}}
    for p in pulls:
        answers[f"/repos/{FEC}/pulls/{p['number']}"] = p
    for number, items in (comments or {}).items():
        answers[f"/repos/{HOME}/issues/{number}/comments"] = items
    return answers


ENTRY = {"issue": 2, "login": "veyrion-dev", "repo": FEC, "pr": 784, "state": "open"}
TITLE = f"حجز: {FEC} — إضافة العربية"


class Parsing(unittest.TestCase):
    def test_free_form_title(self):
        self.assertEqual(v.claimed_repo(TITLE, "any text https://github.com/evil/other"), FEC)
        self.assertEqual(v.claimed_repo("حجز: https://github.com/QuantumNous/new-api/tree/main", ""),
                         "QuantumNous/new-api")

    def test_form_field_wins(self):
        body = "### رابط المشروع / Project link\n\nhttps://github.com/agentscope-ai/QwenPaw.git\n\n### نوع العمل"
        self.assertEqual(v.claimed_repo("حجز: something else", body), "agentscope-ai/QwenPaw")

    def test_bad_input_is_rejected(self):
        for title in ("حجز: ", "حجز: ../../etc", "حجز: a/..", "حجز: $(id)/x", "حجز: -a/b", "حجز: a b/c",
                      "حجز: https://evil.example/a/b", "hello a/b"):
            self.assertIsNone(v.claimed_repo(title, ""), title)
        self.assertIsNone(v.claimed_repo("حجز: a/b", "### Project link\n\n<script>"))
        self.assertIsNone(v.valid_repo("a/b/c"))
        self.assertIsNone(v.valid_repo("a/b?x=1"))
        self.assertIsNone(v.valid_login("a b"))
        self.assertIsNone(v.valid_login("dependabot[bot]"))

    def test_who_claims(self):
        self.assertTrue(v.is_claim(claim(2, TITLE), "moamen-ui"))
        self.assertTrue(v.is_claim(claim(9, "my project", labels=["claim"]), "moamen-ui"))
        self.assertFalse(v.is_claim(claim(9, "[اقتراح] a/b"), "moamen-ui"))
        self.assertFalse(v.is_claim(claim(9, TITLE, login="Moamen-UI"), "moamen-ui"))
        self.assertFalse(v.is_claim({**claim(9, TITLE), "pull_request": {}}, "moamen-ui"))


class Matching(unittest.TestCase):
    def test_arabic_words_and_locales(self):
        for text in ("Add Arabic translation", "تعريب الواجهة", "دعم العربية", "taareeb", "add ar locale",
                     "locales/ar.json", "README.ar-EG.md", "i18n: ar_EG", "feat/ar-locale", "(ar)"):
            self.assertTrue(v.looks_arabic(text), text)
        for text in ("fix parser", "add RTL support", "array share", "bar-chart", "AR glasses", "start", None, ""):
            self.assertFalse(v.looks_arabic(text), text)

    def find(self, *pulls, login="veyrion-dev"):
        return v.find_pr(FakeGitHub(world([], pulls)), FEC, login, "2026-12-21T13:20:32Z")

    def test_finds_the_arabic_pr(self):
        self.assertEqual(self.find(pull(784)), {"repo": FEC, "pr": 784, "state": "open"})
        self.assertEqual(self.find(pull(7, title="x", ref="feat/arabic-locale"))["pr"], 7)
        self.assertEqual(self.find(pull(8, state="closed", merged=True))["state"], "merged")
        self.assertEqual(self.find(pull(9, created="2026-12-01T00:00:00Z"))["pr"], 9)  # shortly before the claim

    def test_skips_what_does_not_count(self):
        self.assertIsNone(self.find(pull(1, title="fix typo")))                    # not Arabic
        self.assertIsNone(self.find(pull(2, state="closed")))                      # closed, not merged
        self.assertIsNone(self.find(pull(3, created="2026-10-01T00:00:00Z")))      # long before the claim
        self.assertIsNone(self.find(pull(4, login="somebody-else")))               # another account
        self.assertIsNone(self.find(pull(5, repo="other/repo")))                   # another project
        self.assertEqual(self.find(pull(1, title="fix typo"), pull(784))["pr"], 784)

    def test_skips_an_issue_in_the_search_results(self):
        issue = {k: x for k, x in pull(9407).items() if k != "pull_request"}
        answers = world([], [issue, pull(784)])
        del answers[f"/repos/{FEC}/pulls/9407"]  # asking for it would fail the lookup
        self.assertEqual(v.find_pr(FakeGitHub(answers), FEC, "veyrion-dev", "2026-12-21T13:20:32Z")["pr"], 784)


class Rendering(unittest.TestCase):
    def test_rows(self):
        merged = {**ENTRY, "issue": 5, "login": "second", "repo": "a/b_c_d", "pr": 3, "state": "merged"}
        credits = [{"login": "third", "repo": "a/b", "ar": "راجع الترجمة", "en": "Reviewed the translation"}]
        ar, en = v.section(True, [ENTRY, merged], credits), v.section(False, [ENTRY, merged], credits)
        self.assertIn("## المتطوعون", ar)
        self.assertIn("## Volunteers", en)
        self.assertIn(f"[veyrion-dev](https://github.com/veyrion-dev) | [Front-End-Checklist](https://github.com/{FEC})"
                      f" | [#784](https://github.com/{FEC}/pull/784) · مفتوح |", ar)
        self.assertIn('<img src="https://github.com/veyrion-dev.png?size=64"', en)
        self.assertIn("· Open |", en)
        self.assertIn("[b\\_c\\_d](https://github.com/a/b_c_d) | [#3](https://github.com/a/b_c_d/pull/3) · Merged |", en)
        self.assertLess(en.index("second"), en.index("veyrion-dev"))  # merged first
        self.assertIn("| [b](https://github.com/a/b) | راجع الترجمة |", ar)
        self.assertIn("| Reviewed the translation |", en)

    def test_nobody_listed_means_no_table(self):
        self.assertNotIn("|", v.section(True, [], []))

    def test_replaces_only_between_markers_and_is_stable(self):
        text = f"top\n{v.BEGIN}\nold\n{v.END}\nbottom\n"
        once = v.with_section(text, False, [ENTRY], [])
        self.assertTrue(once.startswith(f"top\n{v.BEGIN}\n## Volunteers") and once.endswith(f"{v.END}\nbottom\n"))
        self.assertNotIn("old", once)
        self.assertEqual(v.with_section(once, False, [ENTRY], []), once)
        with self.assertRaises(ValueError):
            v.with_section("no markers", False, [], [])

    def test_bad_data_never_reaches_the_readme(self):
        for bad in ({**ENTRY, "login": "a](x) <b>"}, {**ENTRY, "repo": "a/b|c"}, {**ENTRY, "pr": "1"},
                    {**ENTRY, "state": "closed"}):
            with self.assertRaises(ValueError):
                v.section(True, [bad], [])
        for text in ("a | b", "<b>x</b>", "[x](http://e.example)", "two\nlines", "", "see https://e.example",
                     "**bold**"):
            with self.assertRaises(ValueError):
                v.section(True, [], [{"login": "a", "ar": text, "en": "ok"}])


class Sync(unittest.TestCase):
    def run_sync(self, answers, entries=()):
        gh, log = FakeGitHub(answers), []
        return v.sync(gh, HOME, list(entries), NOW, log.append), gh.sent, log

    def test_new_claim_with_open_pr_is_listed_quietly(self):
        claims = [claim(2, TITLE), claim(3, "حجز: agentscope-ai/QwenPaw — x"),
                  claim(7, TITLE, login="moamen-ui")]
        answers = world(claims, [pull(784)])
        answers["search repo:agentscope-ai/QwenPaw is:pr author:veyrion-dev"] = {"items": []}
        entries, sent, _ = self.run_sync(answers)
        self.assertEqual(entries, [ENTRY])
        self.assertEqual(sent, [])

    def test_merged_pr_thanks_once_and_closes(self):
        merged = pull(784, state="closed", merged=True)
        entries, sent, _ = self.run_sync(world([claim(2, TITLE)], [merged], {2: []}), [ENTRY])
        self.assertEqual(entries, [{**ENTRY, "state": "merged"}])
        self.assertEqual([(m, p) for m, p, _ in sent],
                         [("POST", f"/repos/{HOME}/issues/2/comments"), ("PATCH", f"/repos/{HOME}/issues/2")])
        self.assertIn(v.THANKS, sent[0][2]["body"])
        self.assertIn(f"`{FEC}#784`", sent[0][2]["body"])
        self.assertEqual(sent[1][2]["state"], "closed")
        thanked = {2: [{"body": sent[0][2]["body"], "user": {"login": v.BOT}}]}
        _, sent, _ = self.run_sync(world([claim(2, TITLE)], [merged], thanked), entries)
        self.assertEqual([m for m, _, _ in sent], ["PATCH"])  # closing is retried, the thank-you is not repeated

    def test_new_claim_already_merged_is_listed_thanked_and_closed(self):
        merged = pull(784, state="closed", merged=True)
        entries, sent, _ = self.run_sync(world([claim(2, TITLE)], [merged], {2: []}))
        self.assertEqual(entries, [{**ENTRY, "state": "merged"}])
        self.assertEqual([m for m, _, _ in sent], ["POST", "PATCH"])

    def test_pr_closed_without_merge_is_removed(self):
        entries, sent, _ = self.run_sync(world([claim(2, TITLE)], [pull(784, state="closed")]), [ENTRY])
        self.assertEqual((entries, sent), ([], []))

    def test_stale_claim_gets_one_reminder_and_stays_open(self):
        old = claim(2, TITLE, created="2026-12-01T00:00:00Z")
        entries, sent, _ = self.run_sync(world([old], [], {2: []}))
        self.assertEqual(entries, [])
        self.assertEqual([(m, p) for m, p, _ in sent], [("POST", f"/repos/{HOME}/issues/2/comments")])
        self.assertIn(v.NUDGE, sent[0][2]["body"])
        reminded = {2: [{"body": sent[0][2]["body"], "user": {"login": v.BOT}}]}
        self.assertEqual(self.run_sync(world([old], [], reminded))[1], [])
        forged = {2: [{"body": v.NUDGE, "user": {"login": "veyrion-dev"}}]}
        self.assertEqual(len(self.run_sync(world([old], [], forged))[1]), 1)  # only the bot's marker counts
        fresh = claim(2, TITLE, created="2026-12-10T00:00:00Z")
        self.assertEqual(self.run_sync(world([fresh], [], {2: []}))[1], [])

    def test_failures_change_nothing(self):
        merged_entry = {**ENTRY, "issue": 5, "state": "merged"}
        old = claim(2, TITLE, created="2026-12-01T00:00:00Z")
        cases = {
            "everything fails": {},
            "PR lookup fails": {f"/repos/{HOME}/issues": [claim(2, TITLE)]},
            "claims list fails": {f"/repos/{FEC}/pulls/784": pull(784)},
            "PR answer without a state": {f"/repos/{FEC}/pulls/784": {"message": "odd"}},
            "answers of the wrong shape": {f"/repos/{FEC}/pulls/784": [], f"/repos/{HOME}/issues": {"x": 1}},
        }
        for name, answers in cases.items():
            entries, sent, _ = self.run_sync(answers, [ENTRY, merged_entry])
            self.assertEqual((entries, sent), ([ENTRY, merged_entry], []), name)
        # search fails for a stale claim: no reminder
        self.assertEqual(self.run_sync({f"/repos/{HOME}/issues": [old]}), ([], [], unittest.mock.ANY))
        # a search answer of the wrong shape: nobody listed, no reminder
        odd = world([old], [])
        odd[f"search repo:{FEC} is:pr author:veyrion-dev"] = {"items": [{"number": 1}]}
        self.assertEqual(self.run_sync(odd)[:2], ([], []))
        # search works but the comments cannot be read: no reminder, and no thank-you or close either
        self.assertEqual(self.run_sync(world([old], []))[1], [])
        merged = pull(784, state="closed", merged=True)
        entries, sent, _ = self.run_sync(world([claim(2, TITLE)], [merged]), [ENTRY])
        self.assertEqual((entries, sent), ([{**ENTRY, "state": "merged"}], []))

    def test_dry_run_sends_nothing(self):
        gh = v.GitHub(dry_run=True)
        gh._call = lambda *a, **k: self.fail("a write was sent in a dry run")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertIsNone(gh.send("POST", "/repos/a/b/issues/1/comments", {"body": "x"}))
        self.assertIn("not sent: POST /repos/a/b/issues/1/comments", out.getvalue())


if __name__ == "__main__":
    unittest.main()
