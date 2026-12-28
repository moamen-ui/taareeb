# Projects waiting for Arabic

[العربية](CANDIDATES.md) · [Home](README.en.md) · [Full list of contributions](LIST.en.md)

We checked these projects between **2026-12-19** and **2026-12-27** (rows added later carry their own date). They have no Arabic yet (UI translation or README), they are active, and their maintainers merge outside contributions. We have not opened a pull request in any of them.

## Before you start

1. **Claim the project here first, before you open any issue or PR in the project itself.** Check the [open claims](../../issues). If nobody has taken it, claim it with the [claim form](../../issues/new?template=claim.yml), so two people do not work on the same one. Once you open the pull request from the same account, the account is listed automatically in the [volunteers section](README.en.md#volunteers).
2. Read the project's policy yourself: CONTRIBUTING, AGENTS.md, the PR template and any AI rule. Our check was automated and things may have changed since the date above.
3. Use the [ready-made prompt](PROMPT.md) and the [style guide](STYLE-GUIDE.md).

| Project | Stars | Needed | Note |
|---|---|---|---|
| [mermaid](https://github.com/mermaid-js/mermaid) | 91,596 | README / docs | MIT, very active (last push 2026-12-20); no Arabic, no translation platform, no AI ban, no CLA; open an issue first (the PR template asks for `Resolves #`), then add README.ar-EG.md next to README.md; only 7 outsider PRs among the last 40 closed, so check the merge rate before opening (checked 2026-12-20) |
| [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | 75,059 | UI translation (`packages/i18n`) | MIT; the i18next package already lists `ar` and has an `isRTL` helper, but loads only en, fr and es; open an issue first (the PR template links a CONTRIBUTING.md that is not in the repo); use the project's `ar` code; last push 2026-12-06 (checked 2026-12-20) **Claimed by @veyrion-dev ([issue #2](https://github.com/moamen-ui/taareeb/issues/2)), 2026-12-22: do not start; keep until done.** |
| [new-api](https://github.com/quantumnous/new-api) | 53,411 | UI translation | the PR body must state AI use (we disclose it anyway) **Claimed by @veyrion-dev ([issue #4](https://github.com/moamen-ui/taareeb/issues/4)), 2026-12-22: do not start; keep until done.** |
| [QwenPaw](https://github.com/agentscope-ai/QwenPaw) | 38,561 | UI translation (console, i18next) and README_ar.md | Apache-2.0; CONTRIBUTING asks for a new issue first; an outsider's pt-BR locale was merged (#4009); READMEs exist in ja, ru, vi, zh only; use ar-EG (checked 2026-12-20) **Claimed by @veyrion-dev ([issue #3](https://github.com/moamen-ui/taareeb/issues/3)), 2026-12-22: do not start; keep until done.** |
| [dbx](https://github.com/t8y2/dbx) | 34,675 | UI translation (`apps/desktop/src/i18n/locales`) | Apache-2.0, very active; 51 of the last 59 merged PRs came from outsiders, and CONTRIBUTING welcomes translations; no translation PR among the latest merged ones, and the UI size was not counted (checked 2026-12-27) |
| [WinRust](https://github.com/HuhDept/WinRust) | 16,916 | README | Apache-2.0, very active; outsider work is merged often; the UI already has Arabic (#2916), the README exists in 11 other languages but not in Arabic; it is long (527 lines) and changes often; `README*.md` files are changed together; the project publishes a formal refusal of any Anthropic training use of its material: read it and choose your tools before you start (checked 2026-12-27) |
| [doccano](https://github.com/doccano/doccano) | 10,835 | UI translation (`frontend/i18n`) | MIT; CONTRIBUTING asks to discuss any change in an issue first; 8 outsider PRs merged since 2026-10-28; old RTL requests are closed (#769, #1509): read them first (checked 2026-12-27) |
| [trueforge](https://github.com/truefoundry/trueforge) | 7,345 | README / docs | MIT, very active; no translation files in the repo and most merged PRs look like the company's own team: open a short issue first and read CONTRIBUTING and AGENTS.md (checked 2026-12-19) |
| [openreel-video](https://github.com/Augani/openreel-video) | 6,886 | UI translation (`packages/i18n`) | MIT, very active; CONTRIBUTING has a translation section and a coverage check; each key is the English text itself; Vietnamese fixes from a native speaker went in (#156); the UI size was not counted (checked 2026-12-27) |
| [erxes](https://github.com/erxes/erxes) | 4,117 | UI translation | an old Arabic request was closed in 2022: read it first |
| [bambuddy](https://github.com/maziggy/bambuddy) | 3,631 | UI translation (`frontend/src/i18n/locales`) | AGPL-3.0, very active; outsider translation fixes are merged regularly (#4115, #4016); agree with the maintainer first, as CONTRIBUTING asks; every key must be translated, and `npm run check:i18n` checks it (checked 2026-12-27) |
| [core](https://github.com/module-federation/core) | 2,698 | Docs (about 180 pages, Rspress) | We opened a [proposal issue](https://github.com/module-federation/core/issues/5400): ask there first. A German translation is open from someone else |
| [gitea-mirror](https://github.com/RayLabsHQ/gitea-mirror) | 1,617 | UI translation (`src/i18n/messages`) | AGPL-3.0, very active; 1,806 strings; follow `docs/TRANSLATIONS.md`, and open an issue first for large work; AGENTS.md bans AI session links and attribution (checked 2026-12-27) |
| [ztnet](https://github.com/sinamics/ztnet) | 1,314 | UI translation (`src/locales`) | GPL-3.0, very active; one file with 1,009 strings; write a short PR description yourself, the project does not want generated summaries (checked 2026-12-27) |
| [safe-anything](https://github.com/erkamyaman/safe-anything) | 1,300 | README / docs | MIT, very active, outsiders merged 39 of the last 40 PRs, no CLA found; no translations yet and its README changes often, so keep the Arabic README small; read CONTRIBUTING first (checked 2026-12-19) |
| [dub-studio](https://github.com/timoncool/dub-studio) | 347 | UI translation |  |
| [commerce](https://github.com/craftcms/commerce) | 242 | UI translation |  |
| [invoice-as-a-service](https://github.com/samber/invoice-as-a-service) | 217 | UI translation |  |
| [i18next-gitbook](https://github.com/i18next/i18next-gitbook) | 170 | README / docs |  |
| [WebHand](https://github.com/MMF/WebHand) | 1 | UI translation (not yet confirmed to lack Arabic) | 3 days old and no license (2026-12-18): ask the owner about a license before any PR |
| [PI-Desktop](https://github.com/vastsa/PI-Desktop) | 8,778 | UI translation (31 files in locales folders) | LGPL-3.0, very active (last push 2026-12-28); no Arabic; 9 of the last 20 merged PRs came from outside the core team; CONTRIBUTING accepts human and AI contributions and bans neither; check the format before opening a PR |
