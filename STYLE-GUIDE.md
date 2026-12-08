# Arabic UI style guide

Strict rules for translating software UIs into Arabic. Each rule: ✔ correct, ✘ wrong.
Terms come from [GLOSSARY.csv](GLOSSARY.csv) (`avoid` column = never use). Before you submit, run [RULES-CHECKLIST.md](RULES-CHECKLIST.md).
Order of authority: the project's existing Arabic glossary or framework catalog (for example Django `ar`) > GLOSSARY.csv > this guide's defaults.

## A. Language and tone

1. Modern Standard Arabic only. No dialect. ✔ `لماذا`, ✘ `ليه / عشان / ده / كده / دلوقتي / عايز / إزاي`.
2. Translate meaning in context, not words. Read the call site first. ✔ `Market data is delayed for` → `بيانات السوق متأخرة للرموز التالية`, ✘ `متأخرة بمقدار`.
3. One English sense = one Arabic term in the whole app. Two senses = two terms. ✔ Version `إصدار`, Instance `مثيل`. ✘ `نسخة` for both.
4. Address the user in masculine singular, never plural, never mixed. ✔ `أدخل بريدك الإلكتروني`, ✘ `أدخلوا بريدكم`.
5. Polite request = `يرجى` + verbal noun. ✔ `يرجى إدخال كلمة المرور`, ✘ `من فضلك أدخل` mixed with `يرجى` in one app.
6. Avoid gender agreement you cannot know: use `تم` + verbal noun or the impersonal passive. ✔ `تم حذف {name}`, `لم يُعثر على نتائج`, ✘ `حُذفت {name}`.
7. Diacritics: none, except tanween on accusative counts (`عنصرًا`), `جارٍ`, and to remove real ambiguity (`المراقِب`, `عُدِّل`). ✘ full tashkeel.
8. Spelling: correct hamza and ta marbuta. ✔ `جارٍ التحميل`، `إنشاء`، `مسؤول`, ✘ `جاري`، `انشاء`، `مسئول`.

## B. UI element patterns

| # | Element | Rule | ✔ | ✘ |
|---|---|---|---|---|
| 9 | Button, menu item, action tooltip | Verbal noun, no article | `حفظ`، `حذف`، `إنشاء حساب` | `احفظ`، `الحذف` |
| 10 | Instruction sentence, input placeholder | Masculine singular imperative | `أدخل اسم المشروع` | `إدخال اسم المشروع` (as a sentence) |
| 11 | Search placeholder | Noun + `...` | `بحث...` | `ابحث هنا يا صديقي` |
| 12 | Empty-state call to action | Imperative + possessive | `أنشئ مشروعك الأول` | `أنشئ أول مشروع لك` mixed with the other form |
| 13 | Page title, section, nav item | Definite noun (plural for collections) | `الإعدادات`، `المشاريع` | `إعدادات` (as page title) |
| 14 | Field label | Indefinite construct, no colon unless the source has one | `اسم المستخدم` | `الاسم الخاص بالمستخدم` |
| 15 | Column header | Noun, never a verb | `تاريخ الإنشاء`، `وقت البدء` | `أُنشئ`، `بدأ في` |
| 16 | Status label | Participle or noun; agree with the known noun | `مكتمل`، `لا يعمل`، `قيد الانتظار` | `اكتمل`، `معطّل` (for Down) |
| 17 | Stat label (Successful/Failed) | Status noun | `تم بنجاح` / `فشل` | `ناجح` / `فاشل` |
| 18 | Toggle | Name both states | `إظهار الشريط الجانبي أو إخفاؤه` | `تبديل الشريط الجانبي` |
| 19 | "New X" | Adjective after noun, gender agrees | `صفحة جديدة` | `جديد صفحة`، `صفحة جديد` |
| 20 | "X by {name}" | Passive participle + `بواسطة` | `عُدِّل بواسطة {name}` | `عدّلها {name}` |

Exception to 9: if the project's existing Arabic catalog or base framework already uses imperative buttons (Django `احفظ`), follow it everywhere.

## C. Confirmations, destructive actions, errors

21. Confirmation title = question with the action and object. ✔ `هل تريد حذف {name}؟`, ✘ `هل أنت متأكد؟` alone.
22. Body states the consequence plainly; never soften. ✔ `لا يمكن التراجع عن هذا الإجراء.`, ✘ `قد لا يمكن استعادة بعض البيانات`. Keep absolutes: `never` → `أبدًا` (✔ `لا يُثبَّت أي شيء أبدًا`, ✘ `لا يُثبَّت تلقائيًا`).
23. Dialog buttons name the action, not yes/no. ✔ `حذف` / `إلغاء`, ✘ `نعم` / `لا`.
24. Delete = `حذف` (data destroyed); Remove = `إزالة` (taken out, data kept); Discard of saved data = `حذف`, never `تجاهل`. ✘ `تجاهل التسجيل` when the recording is deleted.
25. Failure = `تعذّر` + verbal noun. ✔ `تعذّر حفظ الملف.`, ✘ `فشل في حفظ الملف`, `لم نتمكن`.
26. Generic error: `حدث خطأ ما. يرجى المحاولة مرة أخرى.` Do not blame the user. ✔ `كلمة المرور غير صحيحة.`, ✘ `لقد أدخلت كلمة مرور خاطئة!`.
27. Success: `تم` + verbal noun. ✔ `تم حفظ التغييرات.`, ✘ `نجاح!`، `حُفظت بنجاح`.
28. Security wording: check the meaning twice (Unmask, Revoke, Grant, Impersonate are inversion risks). ✔ Impersonate `الدخول بصفة المستخدم`, ✘ `انتحال هوية المستخدم`.

## D. Placeholders, markup, fragments

29. Keep every placeholder, tag and key byte-identical: `{name}`, `{{count}}`, `%s`, `%1$s`, `:attr`, `$1`, `<b>`, `&` accelerators, `\n`. Move them to the natural Arabic position. ✔ `{done} of {total}` → `{done} من {total}`; ✘ translating `{name}` or dropping `%s`.
30. Never glue an Arabic letter to a placeholder or Latin word. Use a space after `و`, `لـ`/`بـ` with tatweel, or rephrase. ✔ `JavaScript و Python`، `لـ {name}`, ✘ `وPython`، `ل{name}`.
31. Never put `ال` on a Latin word. ✔ `نسخ ID`، `واجهة API`, ✘ `نسخ الID`، `الـAPI`.
32. Placeholder that holds a format name is not a file. ✔ `تنزيل الملف بتنسيق {format}`, ✘ `تنزيل {format} المصدَّرة`.
33. Concatenated fragments (`"Go back to" + x + "folder"`): translate so the joined result reads in Arabic; if impossible, report it as a code issue, do not force word order.
34. Plain-text count without plural support: label first. ✔ `عدد الملفات: {n}`، `المحدد: {n}`, ✘ `{n} ملفات`.

## E. Plurals (six CLDR forms)

35. Categories, decided by the last two digits for integers: zero 0 · one 1 · two 2 · few 3-10 (also 103, 1005) · many 11-99 (also 111) · other 100-102, 200, decimals.
36. Ready ICU templates (copy, change the noun):

| Noun | ICU message (zero text is free wording: fit it to the sentence) |
|---|---|
| عنصر (m.) | `{count, plural, zero {لا توجد عناصر} one {عنصر واحد} two {عنصران} few {# عناصر} many {# عنصرًا} other {# عنصر}}` |
| ملف (m.) | `{count, plural, zero {لا توجد ملفات} one {ملف واحد} two {ملفان} few {# ملفات} many {# ملفًا} other {# ملف}}` |
| صفحة (f.) | `{count, plural, zero {لا توجد صفحات} one {صفحة واحدة} two {صفحتان} few {# صفحات} many {# صفحةً} other {# صفحة}}` |
| دقيقة (f.) | `{count, plural, zero {أقل من دقيقة} one {دقيقة واحدة} two {دقيقتان} few {# دقائق} many {# دقيقةً} other {# دقيقة}}` |
| حساب (m.) | `{count, plural, zero {لا توجد حسابات} one {حساب واحد} two {حسابان} few {# حسابات} many {# حسابًا} other {# حساب}}` |

37. i18next keys: `_zero _one _two _few _many _other` (same texts, `{{count}}` for `#`). gettext header: `nplurals=6; plural=(n==0 ? 0 : n==1 ? 1 : n==2 ? 2 : n%100>=3 && n%100<=10 ? 3 : n%100>=11 ? 4 : 5);`
38. `one` and `two` drop the digit (✔ `عنصران`, ✘ `2 عنصران`). If a project checker demands the placeholder in every branch, write those branches label-first: `عدد العناصر: {{count}}`.
39. Dual for exactly two, never the plural. ✔ `مشروعان`، `+2 وسمان`, ✘ `2 مشاريع`. After a preposition, verb object or verbal noun use `ـين`: ✔ `تم حذف ملفين`، `خلال دقيقتين`.
40. Many (11-99) = singular accusative with tanween. ✔ `15 عنصرًا`، `25 حرفًا`، `30 صفحةً`, ✘ `15 عناصر`، `15 عنصر`.
41. Framework has no plurals and you cannot add the rule: label first (rule 34), units in parentheses (`المهلة (بالثواني): {n}`), or symbol units (`{n} MB`، `{n} د`). Never a fixed noun after a variable number. Report the gap.
42. Two-form switches in code (`n === 1 ? Day : Days`) cannot be fixed in strings: report and suggest ICU or `Intl` (`Intl.NumberFormat('ar',{style:'unit',unit:'day',unitDisplay:'long'})`).

Number-noun agreement (digits):

| Count | Noun form | Example (m. / f.) |
|---|---|---|
| 1 | singular + `واحد/واحدة` after it | `ملف واحد` / `صفحة واحدة` |
| 2 | dual | `ملفان (ملفين)` / `صفحتان (صفحتين)` |
| 3-10 | plural, genitive | `5 ملفات` / `5 صفحات` |
| 11-99 | singular, accusative + tanween | `11 ملفًا` / `11 صفحةً` |
| 100, 1000, 1000000 | singular, genitive | `100 ملف` / `100 صفحة` |
| fixed number in source (365) | apply the table yourself | `آخر 365 يومًا` |

## F. Latin text, names, code

43. Keep in Latin: brands, product names, protocols, file formats, code, commands, keys, env vars, units (API, JSON, DNS, Docker, `npm run dev`, `Ctrl+S`, MB). Keep their exact casing. ✘ `جيسون`، `دوكر`.
44. Translate generic English words even if capitalised in the source. ✔ `Settings` → `الإعدادات`, ✘ leaving `Settings`.
45. A product term the project keeps in English everywhere (fiddle, Intake, Sticky) stays Latin, without article.
46. Gloss technical terms in docs and READMEs: on the first use in each page (or large section) write the Arabic term, then the Latin term in parentheses; later uses are Arabic only. ✔ `الدالة (function)`، `النص البرمجي (script)`، `المستودع (repository)`. In UI strings (buttons, menus, short messages) do not gloss, except when the term is ambiguous, the project keeps the English term everywhere, or the maintainer asks. Brand and product names (Windows, Linux, macOS, Docker) stay Latin, with no gloss.
47. Transliterate only established loanwords listed in the glossary (`إيبك`، `البروكسي` when needed). Otherwise translate.

## G. Punctuation, digits, typography

| # | Rule | ✔ | ✘ |
|---|---|---|---|
| 48 | Arabic comma, semicolon, question mark | `،` `؛` `؟` | `,` `;` `?` inside Arabic text |
| 49 | Full stop is `.`; no space before punctuation, one after | `تم الحفظ.` | `تم الحفظ .` / `۔` |
| 50 | Ellipsis: copy the source form (`...` or `…`) | `جارٍ التحميل...` | `۔..` |
| 51 | Quotes in prose: `«»`; keep source quotes around code/keys | `اضغط «حفظ»` | mixed `"..."` and `«...»` |
| 52 | Digits: Western 0-9 unless the project already uses ٠-٩; never mix in one string | `5 ملفات` | `٥ files`, `5 و٦` |
| 53 | Percent with Western digits: `%` after number | `50%` | `٪50` |
| 54 | Exclamation marks: only where the source has one | `تم الحفظ.` | `تم الحفظ!!` |
| 55 | Arrows in text point in reading direction | `التالي ←` | `التالي →` |
| 56 | No tatweel for decoration; only `لـ`/`بـ` before Latin or placeholders | `لـ {name}` | `الإعـــدادات` |

## H. Length and layout

57. Keep labels as short as the English. Shorten by dropping the article or a filler word, never by abbreviating with dots. ✔ `حذف` for `Delete item` in a narrow button, ✘ `ح. العنصر`.
58. Never use physical directions in text. ✔ `بعد الوصف`، `في بداية السطر`, ✘ `على يمين الوصف`.

## I. Bidi (mixed Arabic and Latin)

59. Do not end a string with a Latin word or number followed by punctuation if you can avoid it; move the Latin inside. ✔ `تم رفع الملف file.png بنجاح.`, ✘ `تم رفع file.png.` (the dot jumps).
60. URLs, emails, paths, passwords, code, phone numbers and number+unit stay LTR islands (`dir="ltr"` or `<bdi>` in markup). Do not translate or reorder inside them.
61. Parenthesised Latin is fine mid-sentence; never put Arabic inside a Latin parenthesis group. ✔ `معرّف الكيان (Entity ID)`.
62. Do not add Unicode control marks (U+200F, U+2066-2069) unless the project already uses them.

## J. Date and time

63. Format dates and numbers with the project's locale library (`Intl`, `dayjs/locale/ar`, `date-fns/locale/ar`), never hard-coded English month names inside Arabic text. ✘ `في December 2026`.
64. Gregorian months: `يناير، فبراير، مارس، أبريل، مايو، يونيو، يوليو، أغسطس، سبتمبر، أكتوبر، نوفمبر، ديسمبر`. Days: `الأحد ... السبت`; short form drops `ال` consistently (`أحد، إثنين، ثلاثاء`).
65. AM/PM = `ص` / `م`. Keep the source clock format (12h/24h). Relative time via the library: ✔ `منذ 5 دقائق`.
66. Compact duration units: `ث` `د` `س` `ي` (`{n} د`); never a fixed word after a variable number (`3 يوم`).
67. Locale code: when the project lets you choose a regional code, use `ar-EG` (`ar_EG`, `ar-EG.json`), not `ar-SA`. If the project already has an Arabic locale (`ar`, `ar-SA`, ...) or a fixed naming scheme, follow it and do not add a second one. The text stays modern standard Arabic whatever the code.

## K. Forbidden literal translations

| English | ✘ Never | ✔ Use |
|---|---|---|
| Download / Upload | تحميل | تنزيل / رفع |
| Visualize data | تصوير البيانات | تمثيل البيانات بيانيًا |
| Client secret | السر السري | سر العميل |
| Checkbox | مفتاح اختيار | مربع اختيار |
| Version (with Instance in app) | نسخة | إصدار |
| Extra small | أصغر من الصغير | صغير جدًا |
| Opacity | الشفافية | العتامة |
| Rollback | الرجوع إلى الإصدار السابق | التراجع |
| Impersonate | انتحال الهوية | الدخول بصفة |
| Redeem (coupon) | تفعيل | استخدام |
| Interpretation (of a run) | تفسير | تنفيذ |
| Register (button) | تسجيل | إنشاء حساب |
| Global (proxy mode) | عام | شامل |
| Down (service) | معطّل | لا يعمل |
| Parent item | الأب / الأم | الأصل |
| Liabilities | الخصوم | الالتزامات |
| Split ratio | نسبة التجزئة | نسبة تقسيم السهم |
| Schema diagram | مخطط المخطط | مخطط البنية |
| Visibility | الرؤية | مستوى الظهور |
| Fatal | قاتل | فادح |
| Copy as Markdown | نسخ كـ Markdown | نسخ بتنسيق Markdown |
| Make a choice | اتخاذ اختيار | اتخاذ قرار |
| Request body | الجسم | محتوى الطلب |
| Tab (browser) | لسان | علامة تبويب |
| Breadcrumb | فتات الخبز | مسار التنقل |
| Drag and drop | اسحب وأسقط | اسحب وأفلت |
| Kill process | قتل العملية | إنهاء العملية |
| Cookies | الكعك | ملفات تعريف الارتباط |
| Dead link | رابط ميت | رابط معطّل |
| Out of the box | خارج الصندوق | جاهز للاستخدام |
| Toggle X | تبديل X | إظهار X أو إخفاؤه |
| Hover | مرّر (= scroll) | حرّك المؤشر فوق |
| Prompt (AI) | مطالبة | الموجّه |
| Workflow | تدفق العمل | سير العمل |
