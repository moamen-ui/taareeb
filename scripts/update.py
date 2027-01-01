#!/usr/bin/env python3
"""Rebuild README.md, README.en.md, LIST.md and LIST.en.md from prs.json.

Live PR state comes from the GitHub CLI (`gh`). Run: python3 scripts/update.py
"""
import json, subprocess, pathlib
import volunteers

root = pathlib.Path(__file__).resolve().parent.parent
prs = json.loads((root / "prs.json").read_text())
REPO = "moamen-ui/taareeb"

def state(repo, n):
    out = subprocess.run(
        ["gh", "pr", "view", str(n), "--repo", repo, "--json", "state"],
        capture_output=True, text=True)
    if out.returncode:
        return "UNKNOWN"
    return json.loads(out.stdout)["state"]

_stars = {}
def stars(repo):
    if repo not in _stars:
        out = subprocess.run(["gh", "api", f"repos/{repo}", "-q", ".stargazers_count"],
                             capture_output=True, text=True)
        _stars[repo] = int(out.stdout.strip()) if out.returncode == 0 and out.stdout.strip().isdigit() else None
    return _stars[repo]

def kind(what):
    w = what.lower()
    if "readme" in w:
        return "docs"
    if any(k in w for k in ("rtl", "direction", "logical")):
        return "rtl"
    return "translation"

KIND_AR = {"translation": "ترجمة", "rtl": "دعم RTL", "docs": "توثيق", "general": "عام"}
KIND_EN = {"translation": "Translation", "rtl": "RTL", "docs": "Docs", "general": "General"}
ST_AR = {"MERGED": "مدموج", "OPEN": "مفتوح", "CLOSED": "مغلق", "UNKNOWN": "؟"}
ST_EN = {"MERGED": "Merged", "OPEN": "Open", "CLOSED": "Closed", "UNKNOWN": "?"}
ORDER = {"MERGED": 0, "OPEN": 1, "CLOSED": 2, "UNKNOWN": 3}

items = []
for p in prs:
    items.append({**p, "stars": stars(p["repo"]), "state": state(p["repo"], p["pr"]), "kind": p.get("kind") or kind(p["what"])})
# Closed-without-merge PRs are not listed.
items = [i for i in items if i["state"] != "CLOSED"]
items.sort(key=lambda x: (ORDER[x["state"]], -(x["stars"] or 0)))
total = len(items)
merged = sum(i["state"] == "MERGED" for i in items)
opened = sum(i["state"] == "OPEN" for i in items)
closed = sum(i["state"] == "CLOSED" for i in items)

def row(i, ar):
    name = i["repo"].split("/")[1]
    k = (KIND_AR if ar else KIND_EN)[i["kind"]]
    s = (ST_AR if ar else ST_EN)[i["state"]]
    st = f"{i['stars']:,}" if i["stars"] is not None else "?"
    return (f"| [{name}](https://github.com/{i['repo']}) | {st} | {k} | {i['what']} | "
            f"[#{i['pr']}](https://github.com/{i['repo']}/pull/{i['pr']}) | {s} |")

def table(ar, only=None):
    head = ("| المشروع | النجوم | النوع | التفاصيل | الـPR | الحالة |\n|---|---|---|---|---|---|\n" if ar else
            "| Project | Stars | Type | Details | PR | Status |\n|---|---|---|---|---|---|\n")
    rows = [row(i, ar) for i in items if only is None or i["state"] == only]
    return head + "\n".join(rows) + "\n"

LIST_AR = f"""# قائمةُ المساهمات

[English](LIST.en.md) · [الرئيسية](README.md)

الإجمالي: **{total}** طلبُ دمجٍ (PR): **{merged}** مدموج، و**{opened}** مفتوح.
تُحدَّث حالةُ كلِّ طلبٍ من GitHub مباشرةً بالأمر `python3 scripts/update.py`.

{table(True)}
تريد إضافةَ مشروعٍ إلى القائمة؟ راجعْ [دليل المشاركة](CONTRIBUTING.md).
"""

LIST_EN = f"""# All contributions

[العربية](LIST.md) · [Home](README.en.md)

Total: **{total}** pull requests: **{merged}** merged, **{opened}** open.
The state of each PR is read from GitHub by `python3 scripts/update.py`.

{table(False)}
Want to add a project to the list? See the [contributing guide](CONTRIBUTING.en.md).
"""

merged_ar = table(True, "MERGED")
merged_en = table(False, "MERGED")

README_AR = """# تعريب

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/taareeb-lockup-white.svg">
  <img src="assets/taareeb-lockup.svg" alt="شعار تعريب" width="380">
</picture></p>

[English](README.en.md)

مشروع مفتوح لتعريب البرمجيات مفتوحة المصدر: ترجمة الواجهات، ودعم الكتابة من اليمين إلى اليسار (RTL)، واختيار خطوط عربية مناسبة، وتوثيق المشاريع بالعربية.

## الفكرة

كثيرٌ من البرامج التي يستخدمها الناس كل يوم لا تتوفر بالعربية، أو تتوفر بلا دعمٍ صحيح لاتجاه الكتابة. نريد أن تصبح هذه البرامج متاحة لقارئ العربية بصورة لائقة.

## الهدف

تعريب المشاريع المشهورة والكبيرة، وأي مشروع يُرجى أن ينفع الناس عمومًا، وتقديم ذلك إلى المشاريع الأصلية بطلبات دمج (Pull Requests) مكتملة وسهلة المراجعة.

القائمة الكاملة للمشاريع والإحصائيات في صفحة واحدة: [القائمة](LIST.md).

مشاريع تنتظر من يعرّبها: [المشاريع المرشحة](CANDIDATES.md). احجز المشروع هنا قبل أن تبدأ.

## مواقع توثيق بالعربية

ترجمات غير رسمية، بتصميم المواقع الأصلية واتجاه من اليمين إلى اليسار، أُنجزت بمساعدة أدوات الذكاء الاصطناعي:

- **React:** [الموقع](https://moamen-ui.github.io/react-ar/) · [المستودع](https://github.com/moamen-ui/react-ar)
- **Angular:** [الموقع](https://moamen-ui.github.io/angular-ar/) · [المستودع](https://github.com/moamen-ui/angular-ar) (مُدرج في «ترجمات المجتمع» على [angular.dev](https://angular.dev/))
- **Next.js:** [الموقع](https://moamen-ui.github.io/nextjs-ar/) · [المستودع](https://github.com/moamen-ui/nextjs-ar) (بتصميم خاص بنا)
- **NgRx:** [الموقع](https://moamen-ui.github.io/ngrx-ar/) · [المستودع](https://github.com/moamen-ui/ngrx-ar)
- **Vite:** [الموقع](https://moamen-ui.github.io/vite-ar/) · [المستودع](https://github.com/moamen-ui/vite-ar)
- **Svelte:** [الموقع](https://moamen-ui.github.io/svelte-ar/) · [المستودع](https://github.com/moamen-ui/svelte-ar)
- **TypeScript:** [الموقع](https://moamen-ui.github.io/ts-docs-ar/) · [المستودع](https://github.com/moamen-ui/ts-docs-ar) (بتصميم خاص بنا)

## كيف تشارك

- جرّب [المُوجِّه الجاهز (Prompt)](PROMPT.md): يجعل مساعد الذكاء الاصطناعي لديك يقرأ سياسة المشروع أولًا، ويقرّر هل تُقبل المساهمة، ثم يُعِدّ طلب الدمج بالطريقة التي نعمل بها.
- اقرأ [دليل المشاركة](CONTRIBUTING.md) لفهم القواعد والمنهج، و[دليل الأسلوب](STYLE-GUIDE.md) و[قاموس المصطلحات](GLOSSARY.csv).
- لديك مشروع يحتاج إلى تعريب؟ [اقترحه هنا](../../issues/new?template=suggest-repo.yml).

## منهج العمل (باختصار)

1. **نقرأ سياسة المشروع قبل أي شيء**: ملفات المساهمة، وسياسة الذكاء الاصطناعي، واتفاقيات الترخيص (CLA/DCO). فإن كان المشروع يمنع طلبات الدمج المكتوبة بمساعدة الذكاء الاصطناعي احترمنا ذلك ولم نفتح طلبًا.
2. **القيمة قبل العدد**: مشاريع حقيقية لها مستخدمون. ولا نعمل على مشاريع الموسيقى والأفلام والبث المرئي.
3. **نُفصح عن استخدام الذكاء الاصطناعي بصراحة** في كل طلب، ولا ندّعي مراجعة أو تجربة لم تحدث.
4. **دعم RTL بخصائص CSS المنطقية** (`margin-inline-start` بدل `margin-left`) لا بملف أنماط منفصل.
5. **لقطات شاشة** لاختباراتنا في كل طلب يمسّ الواجهة، فاتجاه الكتابة لا بدّ أن يُرى.
6. **خط عربي مجاني** (Noto Sans Arabic، برخصة SIL OFL) في إيداع (commit) منفصل يستطيع المشرف حذفه بسهولة.
7. **خط ثمانية** من [شركة ثمانية](https://font.thmanyah.com/) هو خطنا المفضّل حين يُسمح باستخدام خطوط خارجية، مع الالتزام [بترخيصه](https://font.thmanyah.com/licenses).

<!-- volunteers:begin -->
<!-- volunteers:end -->

## ادعم المبادرة

إن أعجبتك المبادرة فاضغط **Star** أعلى هذه الصفحة. هذا أبسط دعم، ويساعد غيرك على الوصول إلى المشروع.

<p align="center"><img src="assets/star.gif" alt="اضغط Star أعلى الصفحة" width="480"></p>

## تنبيه

تُعَدّ الترجمات بمساعدة أدوات الذكاء الاصطناعي وتُراجَع مراجعة مستقلة، لكن مراجعة متحدّث أصلي مفيدة دائمًا. إن وجدت مصطلحًا خاطئًا فافتح issue أو PR.
"""

README_EN = """# Taareeb (تعريب)

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/taareeb-lockup-white.svg">
  <img src="assets/taareeb-lockup.svg" alt="Taareeb logo" width="380">
</picture></p>

[العربية](README.md)

An open project to bring open source software to Arabic: UI translations, right-to-left (RTL) support, suitable Arabic fonts, and Arabic docs.

## The idea

Many programs people use every day have no Arabic, or have Arabic without correct text direction. We want these programs to be properly usable for Arabic readers.

## The goal

Localize the popular and large projects, and any project likely to be useful to people in general, and submit the work to the upstream projects as complete pull requests that are easy to review.

The full list of projects and the statistics are on one page: [the list](LIST.en.md).

Projects waiting for Arabic: [candidate projects](CANDIDATES.en.md). Claim one here before you start.

## Documentation sites in Arabic

Unofficial translations in the original sites' design, right to left, prepared with AI tools:

- **React:** [site](https://moamen-ui.github.io/react-ar/) · [repository](https://github.com/moamen-ui/react-ar)
- **Angular:** [site](https://moamen-ui.github.io/angular-ar/) · [repository](https://github.com/moamen-ui/angular-ar) (listed under “Community translations” on [angular.dev](https://angular.dev/))
- **Next.js:** [site](https://moamen-ui.github.io/nextjs-ar/) · [repository](https://github.com/moamen-ui/nextjs-ar) (our own design)
- **NgRx:** [site](https://moamen-ui.github.io/ngrx-ar/) · [repository](https://github.com/moamen-ui/ngrx-ar)
- **Vite:** [site](https://moamen-ui.github.io/vite-ar/) · [repository](https://github.com/moamen-ui/vite-ar)
- **Svelte:** [site](https://moamen-ui.github.io/svelte-ar/) · [repository](https://github.com/moamen-ui/svelte-ar)
- **TypeScript:** [site](https://moamen-ui.github.io/ts-docs-ar/) · [repository](https://github.com/moamen-ui/ts-docs-ar) (our own design)

## How to take part

- Try the [ready-made prompt](PROMPT.md): it makes your AI assistant read the project's policy first, decide whether a contribution is welcome, and then prepare the PR the way we do.
- Read the [contributing guide](CONTRIBUTING.en.md) for the rules and the method, plus the [style guide](STYLE-GUIDE.md) and the [glossary](GLOSSARY.csv).
- Have a project that needs Arabic? [Open a suggestion](../../issues/new?template=suggest-repo.yml).

## How we work (short)

1. **Read the project's policy first**: contribution files, AI policy, CLA/DCO. If a project forbids AI-assisted PRs, we respect that and do not open one.
2. **Value over count**: real projects with real users. We do not work on music, movie or streaming projects.
3. **Disclose AI use honestly** in every PR. Never claim a review or test that did not happen.
4. **RTL with CSS logical properties** (`margin-inline-start`, not `margin-left`), not a separate RTL stylesheet.
5. **Screenshots** of our testing on every UI PR. RTL has to be seen.
6. **A free Arabic font** (Noto Sans Arabic, SIL OFL) in its own commit that maintainers can drop.
7. **The Thmanyah typeface** by [Thmanyah](https://font.thmanyah.com/) is our preferred font where external fonts are allowed, used under [its license](https://font.thmanyah.com/licenses).

<!-- volunteers:begin -->
<!-- volunteers:end -->

## Support the project

If you like the project, press **Star** at the top of this page. It is the simplest way to help, and it helps others find the project.

<p align="center"><img src="assets/star.gif" alt="Press Star at the top of the page" width="480"></p>

## Note

Translations are prepared with AI tools and checked by independent reviews, but a native speaker's review always helps. If you see a wrong term, open an issue or a PR.
"""

(root / "LIST.md").write_text(LIST_AR)
(root / "LIST.en.md").write_text(LIST_EN)
# The volunteers section between the two markers comes from scripts/volunteers.py (offline, from its data files).
(root / "README.md").write_text(volunteers.with_section(README_AR, True))
(root / "README.en.md").write_text(volunteers.with_section(README_EN, False))
print(f"{total} PRs, {merged} merged, {opened} open")
