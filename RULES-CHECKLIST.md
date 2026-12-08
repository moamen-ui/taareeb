# Arabic translation checklist

Run this before you submit. Every box must be true. Rule numbers point to [STYLE-GUIDE.md](STYLE-GUIDE.md).

## Before translating
- [ ] Project's own Arabic glossary or framework catalog found and read (it wins over ours).
- [ ] Context pack built: call site, UI element, screen, neighbour strings, concatenated fragments.
- [ ] Locale code is ar-EG when the project lets you choose; the project's own naming wins if it already has one (67).
- [ ] Plural support known: ICU / i18next `_two _few _many` / gettext `nplurals=6` / none (then label-first).
- [ ] Project glossary started from [GLOSSARY.csv](GLOSSARY.csv); one term per sense (3).

## Automated (script)
- [ ] Same key set and order as the source; no empty values.
- [ ] Placeholders, tags, `&` accelerators and `\n` identical per key (29).
- [ ] No dialect words: `ده عشان كده دلوقتي عايز إزاي ليه` (1).
- [ ] No ASCII `,` `?` `;` touching Arabic letters (48).
- [ ] No Arabic letter glued to Latin or a placeholder: regex `[؀-ۿ][A-Za-z{%]` (30).
- [ ] No `ال` on Latin: regex `ال[A-Za-z]` or `الـ[A-Za-z]` (31).
- [ ] No `{n} + plural noun` outside plural keys; no `2 ` + plural (34, 39).
- [ ] Every Arabic plural message has all six forms (36).
- [ ] No `avoid` term from GLOSSARY.csv appears.
- [ ] No double spaces, leading or trailing spaces unless the source has them.

## Read-through (by screen, not alphabetically)
- [ ] Buttons and menu items are verbal nouns (9); sentences are masculine singular imperative (10).
- [ ] Column headers are nouns, not verbs (15); status labels are participles (16).
- [ ] Exactly two = dual (`ملفان`، `ملفين` after preposition) (39).
- [ ] 11-99 = singular accusative with tanween (`عنصرًا`) (40).
- [ ] Gender agrees with the noun (`صفحة جديدة`، `الشهادة تنتهي صلاحيتها`) (19).
- [ ] Definite vs indefinite consistent per element type (13, 14).
- [ ] Destructive dialogs: question title, plain consequence, action-named buttons (21-23).
- [ ] Delete vs Remove vs Discard correct (24); absolutes kept (`أبدًا`) (22).
- [ ] Security and permission strings checked for inverted meaning (28).
- [ ] No forbidden literal translation (section K).
- [ ] Western digits only, not mixed (52); no physical left/right words (58).
- [ ] Strings ending in Latin + punctuation rewritten (59).
- [ ] Dates use the locale library, no English month names in Arabic text (63).

## Running UI (when possible)
- [ ] Look at the Arabic UI: truncation, overflow, wrong word order from concatenation (33, 57).
- [ ] Counts checked with 0, 1, 2, 3, 11, 100.
- [ ] URLs, paths, code, numbers with units render LTR (60).

## Review and report
- [ ] Independent second reviewer (other model or person) read the whole file; real findings fixed.
- [ ] Code-side gaps (two-form plural switches, hard-coded English, fragment order) reported, not hidden (42).
- [ ] New project terms added back to GLOSSARY.csv with a 3-6 word reason.
