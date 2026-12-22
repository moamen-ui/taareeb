# مشاريع تنتظر من يعرّبها

[English](CANDIDATES.en.md) · [الرئيسية](README.md) · [القائمة الكاملة للمساهمات](LIST.md)

هذه مشاريع فحصناها بتاريخ **2026-12-19** (والثلاثة الأخيرة بتاريخ **2026-12-20**)، وهي بلا عربية بعد (ترجمة واجهة أو README)، ونشطة، ويقبل مشرفوها مساهمات من الخارج. لم نفتح فيها أي طلب دمج بعد.

## قبل أن تبدأ

1. افتح [issue هنا](../../issues/new?template=suggest-repo.yml) تقول فيه إنك ستعمل على مشروع معيّن، حتى لا يعمل اثنان على مشروع واحد.
2. اقرأ سياسة المشروع بنفسك: CONTRIBUTING، وAGENTS.md، وقالب الـPR، وأي شرط خاص بالذكاء الاصطناعي. الفحص الذي أجريناه آلي، وقد تتغير الأمور بعد التاريخ أعلاه.
3. استخدم [المُوجِّه الجاهز](PROMPT.md) و[دليل الأسلوب](STYLE-GUIDE.md).

| المشروع | النجوم | المطلوب | ملاحظة |
|---|---|---|---|
| [mermaid](https://github.com/mermaid-js/mermaid) | 91,596 | README / توثيق | MIT، نشط جدًا (آخر push 2026-12-20)؛ لا توجد عربية ولا منصة ترجمة ولا حظر للذكاء الاصطناعي ولا CLA؛ افتح issue أولًا (القالب يطلب `Resolves #`)، ثم أضف README.ar-EG.md بجانب README.md؛ من بين آخر 40 PR مغلقًا 7 فقط من خارج الفريق، فتحقق من معدل القبول قبل الفتح (فُحص 2026-12-20) |
| [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | 75,059 | ترجمة واجهة (`packages/i18n`) | MIT؛ حزمة i18next فيها `ar` مدرجة ودالة `isRTL` لكنها تحمّل en وfr وes فقط؛ افتح issue أولًا (القالب يشير إلى CONTRIBUTING غير موجود في المستودع)؛ استخدم الرمز `ar` كما يستخدمه المشروع؛ آخر push 2026-12-06 (فُحص 2026-12-20) **محجوز لـ @veyrion-dev ([issue #2](https://github.com/moamen-ui/taareeb/issues/2))، 2026-12-22: لا تبدأ فيه؛ يبقى في القائمة حتى يُنفَّذ.** |
| [new-api](https://github.com/quantumnous/new-api) | 53,411 | ترجمة واجهة | يجب أن يذكر وصف الـPR استخدام الذكاء الاصطناعي (نحن نفصح عنه دائمًا) **محجوز لـ @veyrion-dev ([issue #4](https://github.com/moamen-ui/taareeb/issues/4))، 2026-12-22: لا تبدأ فيه؛ يبقى في القائمة حتى يُنفَّذ.** |
| [QwenPaw](https://github.com/agentscope-ai/QwenPaw) | 38,561 | ترجمة واجهة الكونسول (i18next) وREADME_ar.md | Apache-2.0؛ الـCONTRIBUTING يطلب فتح issue جديدة أولًا؛ دُمجت ترجمة pt-BR من خارج الفريق (#4009)؛ الـREADME بلغات ja وru وvi وzh فقط؛ استخدم ar-EG (فُحص 2026-12-20) **محجوز لـ @veyrion-dev ([issue #3](https://github.com/moamen-ui/taareeb/issues/3))، 2026-12-22: لا تبدأ فيه؛ يبقى في القائمة حتى يُنفَّذ.** |
| [maxkb](https://github.com/1panel-dev/maxkb) | 23,303 | ترجمة واجهة |  |
| [trueforge](https://github.com/truefoundry/trueforge) | 7,345 | README / docs | MIT، نشط جدًا؛ لا توجد ملفات ترجمة، ومعظم الـPRs المدموجة تبدو من فريق الشركة نفسه: افتح issue قصيرة أولًا واقرأ CONTRIBUTING وAGENTS.md (فُحص 2026-12-19) |
| [erxes](https://github.com/erxes/erxes) | 4,117 | ترجمة واجهة | طلب عربي قديم أُغلق عام 2022: اقرأ سببه أولًا |
| [bbs-go](https://github.com/mlogclub/bbs-go) | 3,514 | ترجمة واجهة | افتح issue أولًا للتغييرات الكبيرة |
| [rusty-teams](https://github.com/danieldaeschle/rusty-teams) | 3,373 | ترجمة الواجهة (`crates/app-base/locales`، 15 لغة بلا عربية؛ نحو 2,760 سطرًا في `en.yml`) | MIT، نشط جدًا، دُمج 21 من آخر 28 PR خارجي؛ الذكاء الاصطناعي مرحّب به لكن يجب ذكر الموديل ومراجعتين مستقلتين؛ توجد مشكلة RTL مفتوحة #295؛ اقرأ قسم Translations في CONTRIBUTING (فُحص 2026-12-19) |
| [open-ontologies](https://github.com/fabio-rovai/open-ontologies) | 3,347 | README / docs | MIT، نشط جدًا (آخر push 2026-12-20)، دُمج 21 من 23 PR خارجي؛ يوجد README.ko.md وREADME.zh-CN.md ولا يوجد عربي؛ المحتوى تقني (أنطولوجيات وOWL وMCP): أبقِ الكود وأسماء الأدوات بالإنجليزية (فُحص 2026-12-21) |
| [core](https://github.com/module-federation/core) | 2,698 | توثيق (حوالي 180 صفحة، Rspress) | فتحنا [issue](https://github.com/module-federation/core/issues/5400) لاقتراح العربية: اسأل هناك أولًا. ترجمة ألمانية مفتوحة من غيرنا |
| [headereditor](https://github.com/firefoxbar/headereditor) | 1,349 | ترجمة واجهة |  |
| [safe-anything](https://github.com/erkamyaman/safe-anything) | 1,300 | README / docs | MIT، نشط جدًا، دُمج 39 من آخر 40 PR من خارج الفريق، ولا يوجد CLA؛ لا توجد ترجمات بعد وREADME يتغير كثيرًا فليكن الملف العربي صغيرًا؛ اقرأ CONTRIBUTING أولًا (فُحص 2026-12-19) |
| [voxtmini](https://github.com/hehehai/voxtmini) | 951 | ترجمة واجهة |  |
| [dub-studio](https://github.com/timoncool/dub-studio) | 347 | ترجمة واجهة |  |
| [commerce](https://github.com/craftcms/commerce) | 242 | ترجمة واجهة |  |
| [invoice-as-a-service](https://github.com/samber/invoice-as-a-service) | 217 | ترجمة واجهة |  |
| [i18next-gitbook](https://github.com/i18next/i18next-gitbook) | 170 | README / توثيق |  |
| [WebHand](https://github.com/MMF/WebHand) | 1 | ترجمة واجهة (لم نتأكد بعد من غياب العربية) | عمره 3 أيام ولا يحمل ترخيصًا (2026-12-18): اسأل صاحبه عن الترخيص قبل أي طلب |
