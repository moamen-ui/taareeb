# Ready-made AI prompt

Copy the text in the box, give it to your coding assistant (Claude Code, Codex, ...), and edit the first line with your project. The assistant reads the project's policy first and may decide not to open a PR.

```text
Project to localize: <https://github.com/owner/name>
Goal: add Arabic (ar) translation and/or right-to-left (RTL) support, the way the "taareeb" project does it (https://github.com/moamen-ui/taareeb, see CONTRIBUTING.md).

STEP 0 - Policy gate (do this before writing any code). First, our rule: do not work on music, movie or streaming projects; tell me and stop if the project is one. Then read, in this order:
  CONTRIBUTING.md, AGENTS.md, CLAUDE.md, .github/pull_request_template.md, CODE_OF_CONDUCT.md, README sections about contributing or translations, and any AI or "generated content" policy; check for a CLA or DCO requirement; search open and closed issues and PRs for "arabic", "ar", "rtl", "i18n", "translation".
  Then write me a short report: does the project accept AI-assisted contributions? Does it want an issue first? Is there an existing Arabic effort? Which format must the PR follow (title, commit style, disclosure wording, branch target)?
  STOP and tell me if: AI-assisted PRs are forbidden, the policy asks for "own words" or human-written text, a CLA must be signed (I sign it myself, never you), or someone already works on Arabic. Do not open anything in those cases. If an issue must come first, draft the issue text for me instead of the PR.

STEP 1 - Find the i18n system. Locate how locales are registered (files, loader, language list, plural rules, date and number locales). Copy the pattern of the most recent language that was added (find its PR with git log or GitHub) so the diff is minimal and familiar to the maintainers.
  Locale code: if the project lets you choose, name the new locale ar-EG (ar_EG, ar-EG.json), not ar-SA (STYLE-GUIDE.md rule 67). If an Arabic locale already exists or the project fixes the naming (plain ar, for example), follow the project.

STEP 2 - Translation (if the project has locale files).
  - Same keys as the English source, placeholders ({{x}}, %s, {0}, tags) unchanged and in a sensible position.
  - Build a context pack BEFORE translating. For every key (or small group of keys) collect: the call site (file and line), the UI element (button, title, tooltip, error, menu, aria-label), the screen or component it appears on, the neighbouring keys of the same screen (the strings shown right before and after it), and any key that is concatenated with others into one sentence (fragments, count + noun, "{x} of {y}"). Group keys by screen or namespace, not alphabetically, so related strings are translated together.
  - Read the surrounding code, not only the matching line: how the value is rendered, whether it is a label, a sentence fragment or a full sentence, whether it is truncated, and which strings appear next to it on screen. When two keys share an English word, check each place separately.
  - Start with a small glossary for the project (reuse GLOSSARY.csv only where the context matches) and apply it everywhere. Follow STYLE-GUIDE.md (never use a term from the GLOSSARY.csv "avoid" column) and run RULES-CHECKLIST.md before finishing.
  - If the app can be run, look at the Arabic UI before you finish and fix strings that read badly in place.
  - Keep brand names and code in Latin letters.
  - Arabic has six plural forms (zero, one, two, few, many, other). Use the project's plural mechanism or CLDR; never put a singular noun after a variable count outside plural keys.
  - Use modern standard Arabic that sounds natural, a small consistent glossary, Arabic punctuation where it fits.
  - Validate with a script: key parity with English, placeholder parity, no empty values.
  - Have a different model (or a person) review the whole file independently, then fix real findings.

STEP 3 - RTL (only if the UI has no RTL support yet, or if I asked for it).
  - Prefer CSS logical properties over a separate RTL stylesheet: margin-inline-start, padding-inline-end, inset-inline-*, text-align: start; Tailwind ms- me- ps- pe- start- end-.
  - Set dir and lang on <html> from the active locale. Test switching language at runtime without a page reload.
  - Component libraries (Radix, Base UI, antd, MUI...) need their direction provider.
  - Keep always-LTR content LTR (URLs, passwords, code, numbers) with dir="ltr".
  - Prove it: run the app, take before/after screenshots in Arabic, plus an English control that is pixel-identical to the original.

STEP 4 - Font (optional, separate commit).
  Suggest Noto Sans Arabic (free, SIL OFL) in its OWN commit, with unicode-range for Arabic only, font-display: swap, and system Arabic fonts as fallback. Put this sentence in the PR body: "Font: I suggest Noto Sans Arabic (free, SIL OFL) because Arabic looks much better with it. It is a separate commit and loads only for Arabic text (unicode-range). If you prefer not to bundle a font, drop that commit: the CSS already falls back to the system Arabic fonts."

STEP 5 - Checks and PR.
  Run the project's own lint, type-check and tests for what you touched. Follow its commit and PR style exactly (DCO sign-off with my real name if required). Push to my fork only. Open the PR only after I say yes.
  PR body: short, plain English: what changed, what is not included, how it was checked. Honesty rules:
   - Say that an AI tool helped. Use the project's required wording if it has one.
   - Never claim that I reviewed or tested something unless I told you I did. List what was run and what was NOT run.
   - Invite a native-speaker review.
   - No tool signature or "Co-Authored-By" lines in commits or the PR unless the project requires them.

STEP 6 - After the PR.
  Answer maintainer comments quickly, fix every review finding (also from review bots), thank them after the merge, accept a "no" politely. Then tell me the PR link so I can add it to the taareeb list.
```

If you open a PR, add it to the list with a PR here or an issue.
