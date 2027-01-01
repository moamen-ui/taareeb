# تعريب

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
## المتطوعون

من يحجز مشروعًا ثم يفتح له طلب دمج (Pull Request) بالعربية يظهر حسابه هنا. يُحدَّث هذا القسم تلقائيًا كل يوم.

| المتطوع | المشروع | المساهمة |
|---|---|---|
| <img src="https://github.com/veyrion-dev.png?size=64" width="32" height="32" alt=""> [veyrion-dev](https://github.com/veyrion-dev) | [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | [#784](https://github.com/thedaviddias/Front-End-Checklist/pull/784) · مفتوح |
| <img src="https://github.com/Ruqaya001.png?size=64" width="32" height="32" alt=""> [Ruqaya001](https://github.com/Ruqaya001) | [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | [#784](https://github.com/thedaviddias/Front-End-Checklist/pull/784) · مراجعة النص العربي |

تريد أن يظهر حسابك هنا؟ [احجز مشروعًا](../../issues/new?template=claim.yml) من [المشاريع المرشحة](CANDIDATES.md)، ثم افتح طلب الدمج في المشروع نفسه من الحساب ذاته.
<!-- volunteers:end -->

## ادعم المبادرة

إن أعجبتك المبادرة فاضغط **Star** أعلى هذه الصفحة. هذا أبسط دعم، ويساعد غيرك على الوصول إلى المشروع.

<p align="center"><img src="assets/star.gif" alt="اضغط Star أعلى الصفحة" width="480"></p>

## تنبيه

تُعَدّ الترجمات بمساعدة أدوات الذكاء الاصطناعي وتُراجَع مراجعة مستقلة، لكن مراجعة متحدّث أصلي مفيدة دائمًا. إن وجدت مصطلحًا خاطئًا فافتح issue أو PR.
