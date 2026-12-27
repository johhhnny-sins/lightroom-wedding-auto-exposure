<div dir="rtl">

<h1 align="center">Wedding Auto Exposure لبرنامج Lightroom Classic</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure لبرنامج Lightroom Classic" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

إضافة مجانية تتعلّم **التعريض وتوازن اللون الأبيض** من صور الزفاف التي عدّلتها، ثم تطبّقهما على بقية الصور. تعمل مع RAW وDNG على حاسوبك ولا ترفع أي شيء إلى الإنترنت.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/%D8%AA%D9%86%D8%B2%D9%8A%D9%84_%D9%84%D9%86%D8%B8%D8%A7%D9%85_Windows_%E2%80%8F%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="تنزيل لنظام Windows ‏(ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/%D8%A7%D8%AF%D8%B9%D9%85%D9%86%D9%8A_%D8%A8%D9%81%D9%86%D8%AC%D8%A7%D9%86_%D9%82%D9%87%D9%88%D8%A9-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="ادعمني بفنجان قهوة" height="46"></a>
</p>

> [!NOTE]
> **إصدار أولي (0.1).** جرّبها أولًا على بضع صور. يمكن التراجع عن كل تغيير.

## كيف تعمل

![1. Edit 2. Learn 3. Apply](images/steps.svg)

## التثبيت

1. نزّل ملف ZIP وفك ضغطه في مجلد لن تنقله لاحقًا، مثل `Documents`.
2. في Lightroom Classic افتح **File → Plug-in Manager → Add** ثم اختر المجلد `WeddingAutoExposure.lrplugin`.
3. القوائم بالإنجليزية، والنوافذ متاحة بالإنجليزية والرومانية.

## الاستخدام

1. عدّل نحو **50 صورة** من كل أوقات اليوم: التحضيرات والمراسم والتصوير الخارجي والعشاء والرقص. الحد الأدنى 10.
2. حدّدها ثم اختر **Library → Plug-in Extras → Learn from this wedding**. ستعرض لك مقدار الخطأ في صور لم ترها.
3. حدّد صور الزفاف كلها ثم اختر **Apply exposure and white balance**. تُستثنى الصور التي عدّلتها بنفسك.
4. راجع النتيجة وصحّح ما لا يعجبك، ثم كرّر Learn وApply لتقترب النتيجة أكثر.
5. لم تعجبك النتيجة؟ يعيد **Undo on selected photos** القيم السابقة. وتُحفظ أيضًا لقطة لكل صورة قبل أول تغيير.

## النتائج

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

بعد التعلّم من 50 صورة انخفض متوسط خطأ التعريض من **0.65 EV إلى 0.29 EV**، وكانت 64% من الصور ضمن 0.3 EV من التعديل النهائي.

يُتعلَّم توازن اللون الأبيض من الزفاف نفسه فقط، لأن القاعدة العامة لم تفد. بعد 50 صورة انخفض متوسط الخطأ بنسبة 28% مقارنةً بـ As Shot. وتبقى الصور الملتقطة في إضاءة لم تصحّحها على As Shot.

## ما الذي تم اختباره

| | |
|---|---|
| التوقّع | 1,659 صورة معدّلة من 8 حفلات زفاف لمصوّر واحد وبكاميرات Nikon. قد تختلف النتيجة حسب أسلوبك وكاميرتك. |
| المحرّك على Windows | تشغيل Learn وApply على ملفات DNG حقيقية، نحو 0.3 ثانية لكل صورة في المرة الأولى |
| القوائم والنوافذ وUndo | اختبارات آلية باستخدام Lightroom مُحاكى. **لم تُشغَّل بعد في Lightroom Classic الحقيقي.** |
| Mac | لم يُختبر. يحتاج إلى Python والتثبيت من المصدر. |

## معلومات مفيدة

- تغيّر Exposure وTemperature وTint فقط، ويبقى باقي تعديلك كما هو.
- لا تغني عن عينك: راجع صور الظلال والصور الفنية.
- تُستثنى ملفات JPEG وملفات RAW من المستشعرات غير Bayer، مثل Fujifilm X-Trans.
- يُحفظ ما تعلّمته في `%APPDATA%\WeddingAutoExposure`، ولا يحذفه تحديث الإضافة.
- ملف `engine.exe` غير موقّع، لذلك قد يعرض Windows تحذيرًا. يمكنك قراءة الكود هنا أو بناؤه بنفسك.

## التثبيت من المصدر

يحتاج إلى Python 3.12 أو أحدث.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## المساهمة

أخبرني في [issue](../../issues) بنوع كاميرتك وإصدار Lightroom وقيمتي EV الظاهرتين بعد Learn. يُرجى عدم نشر صور العملاء.

## الترخيص

[MIT](LICENSE). بعض الأفكار مأخوذة من [Calotype](https://github.com/tobiashaas/Calotype)؛ راجع [NOTICE](NOTICE). مشروع مستقل لا علاقة له بشركة Adobe.

</div>
