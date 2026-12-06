# Contributing

[العربية](CONTRIBUTING.md) · [Home](README.en.md)

## Idea
We help open source projects with real users become available in Arabic: translation, RTL, fonts and docs. Every contribution is a normal pull request to the upstream project, which is the real impact. This repository is a log and a place to coordinate.

## Before opening any PR
1. **Read the project's policy**: `CONTRIBUTING.md`, `AGENTS.md`/`CLAUDE.md`, the PR template, any AI policy, and any CLA or DCO.
2. **If the project forbids AI-assisted PRs, do not open one.** You may politely ask the maintainers if translations with human review are welcome.
3. **Search for an open issue or PR** for the same language to avoid duplicate work.
4. **Large projects or ones that ask for discussion first**: open an issue before the PR.
5. Prefer projects with users, activity and responsive maintainers.
6. **Our rule:** we do not work on music, movie or streaming projects.

## Translations
- Same keys as the English file; placeholders (`{{name}}`, `%s`, `{0}`) unchanged.
- Arabic has six plural forms (zero, one, two, few, many, other). Use the CLDR rule when the framework supports it.
- Read each string at its call site and in its screen (neighbouring strings, concatenated fragments); context changes meaning. See [STYLE-GUIDE.md](STYLE-GUIDE.md) and [GLOSSARY.csv](GLOSSARY.csv), and run [RULES-CHECKLIST.md](RULES-CHECKLIST.md) before submitting.
- Keep a small glossary in the file, and keep brand names and code in Latin letters.
- Have an independent reviewer (a person or another model) check it and fix what they find.

## RTL
- Use **CSS logical properties** (`margin-inline-start`, `padding-inline-end`, `inset-inline-*`, `text-align: start`; Tailwind `ms- me- ps- pe- start- end-`). Avoid a separate RTL stylesheet.
- Set `dir` and `lang` on `<html>` from the user's language and **test runtime language switching without a reload**.
- Component libraries (Radix, Base UI, antd...) usually need a `DirectionProvider` or `ConfigProvider`.
- Fields that are always LTR (URLs, passwords, code, numbers) keep `dir="ltr"`.
- Check by eye: before/after screenshots.

## Font
Suggest **Noto Sans Arabic** (free, SIL OFL) in a **separate commit** so maintainers can drop it, with an Arabic-only `unicode-range`, `font-display: swap` and a system-font fallback. Use the sentence quoted above in the PR.

## Honesty (the most important rule)
- State in the PR that an AI tool helped.
- **Never claim a review or test that did not happen.** Say what was run and what was not.
- If the project requires a specific disclosure format, use it, or explain why it does not fit.
- Follow the project's commit and PR style and its DCO (`git commit -s`) when required. Never sign a CLA on someone else's behalf.

## Test screenshots
On every UI PR: before/after (Arabic RTL, plus an English LTR control that proves nothing broke). Review the images yourself before linking, and name files after what they show.

## After opening the PR
Answer maintainers quickly, fix feedback, thank them on merge, accept a "no" gracefully, then add the PR to the list (`prs.json` + `python3 scripts/update.py`).
