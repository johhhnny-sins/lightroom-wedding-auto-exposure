<div dir="rtl">

<h1 align="center">ضبط التعريض وتوازن اللون الأبيض لصور الزفاف دفعة واحدة في Lightroom Classic: إضافة Wedding Auto Exposure</h1>

<p align="center"><img src="images/banner.png" alt="ضبط التعريض وتوازن اللون الأبيض لصور الزفاف دفعة واحدة في Lightroom Classic: إضافة Wedding Auto Exposure" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

إضافة مجانية تتعلّم **التعريض وتوازن اللون الأبيض** من صور الزفاف التي عدّلتها، ثم تطبّقهما على بقية الصور. تعمل مع RAW وDNG على حاسوبك ولا ترفع أي شيء إلى الإنترنت.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/%D8%AA%D9%86%D8%B2%D9%8A%D9%84_%D9%84%D9%86%D8%B8%D8%A7%D9%85_Windows_%E2%80%8F%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="تنزيل لنظام Windows ‏(ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%D8%A7%D8%AA%D8%B1%D9%83_%D8%A5%D9%83%D8%B1%D8%A7%D9%85%D9%8A%D8%A9-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **تتعلم من هذا الزفاف**: تكفي من 10 إلى 50 صورة معدّلة
- **خصوصية تامة**: لا يُرفع شيء، ولا حتى للتعلم
- **مجانية مع تراجع خاص بها**: تعمل أيضًا من سطر الأوامر على ملفات XMP

> **إصدار أولي (0.1).** جرّبها أولًا على بضع صور. يمكن التراجع عن كل تغيير.

![عرض توضيحي: Wedding Auto Exposure](images/demo.gif)

## كيف تعمل

![1. Edit 2. Learn 3. Apply](images/steps.png)

## المتطلبات والاعتماديات

| المطلوب | ضروري؟ | التفاصيل |
|---|---|---|
| Windows 10 أو 11 بنظام 64 بت | نعم | اختُبرت على Windows 11 |
| Lightroom Classic | للإضافة | يستخدمها المطوّر على الإصدار 12.3. لا تعمل في نسخة Lightroom السحابية. |
| صور RAW (مستشعر Bayer) أو DNG | نعم | 10 صور على الأقل عدّلتها بنفسك، والأفضل 50 |
| ملفات XMP بجانب ملفات RAW | فقط مع `wae.exe` | احفظها من Lightroom بالضغط على **Ctrl+S** |
| اتصال بالإنترنت | للتنزيل فقط | لا يُرفع أي شيء |
| Python 3.12 أو أحدث و`rawpy` و`numpy` و`ExifRead` | عند التشغيل من المصدر فقط | يثبّت `build.ps1` المكتبات المذكورة في `requirements.txt`، إضافة إلى PyInstaller و`lupa` للبناء والاختبار |

يحتوي ملف ZIP على كل ما يلزم، فلا حاجة إلى تثبيت Python.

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

## من دون الإضافة: سطر الأوامر وXMP

يحتوي ملف ZIP أيضًا على `wae.exe`. يقرأ تعديلاتك من ملفات `.xmp` المجاورة لملفات RAW ويكتب القيم الجديدة فيها. لا تتغيّر ملفات RAW أبدًا.

1. في Lightroom ضع تصنيفًا لونيًا على الصور المعدّلة، مثل Red. حدّد صور الزفاف كلها واضغط **Ctrl+S** لحفظ ملفات XMP.
2. افتح PowerShell في المجلد `WeddingAutoExposure.lrplugin\engine` ثم شغّل:

   <div dir="ltr">

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

   </div>

3. في Lightroom حدّد الصور ثم اختر **Metadata → Read Metadata from Files**.

- يجب أن يطابق `--label` نص التصنيف في Lightroom لديك. من دونه يتعلّم من كل صورة تغيّر تعريضها أو توازن لونها.
- تُستثنى ملفات DNG لأن إعداداتها محفوظة داخل الملف. استخدم الإضافة لها.
- احفظ ملفات XMP قبل Apply. الصورة التي لا تملك ملف XMP تحصل على ملف جديد بهذه القيم فقط، وقد تستبدل قراءته إعدادات أخرى في الكتالوج.

## الاستخدام مع Claude Code أو Codex أو أي أداة ذكاء اصطناعي أخرى في الطرفية

يشرح ملف [`AGENTS.md`](AGENTS.md) (بالإنجليزية) للوكيل كيف يستخدم `wae` بأمان. يقرؤه Codex تلقائيًا، ويقرؤه Claude Code من خلال `CLAUDE.md`. أما مع الأدوات الأخرى فاطلب منها قراءة `AGENTS.md` أولًا.

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

</div>

شغّل أداتك داخل هذا المجلد، ثم الصق ما يلي:

> اقرأ AGENTS.md. صور الزفاف موجودة في D:\Weddings\June 14، والصور التي عدّلتها تحمل التصنيف Red. تعلّم منها، واعرض عليّ أولًا نتيجة تشغيل تجريبي، واسألني قبل أن تكتب أي شيء.

## النتائج

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

بعد التعلّم من 50 صورة انخفض متوسط خطأ التعريض من **0.65 EV إلى 0.29 EV**، وكانت 64% من الصور ضمن 0.3 EV من التعديل النهائي.

يُتعلَّم توازن اللون الأبيض من الزفاف نفسه فقط، لأن القاعدة العامة لم تفد. بعد 50 صورة انخفض متوسط الخطأ بنسبة 28% مقارنةً بـ As Shot. وتبقى الصور الملتقطة في إضاءة لم تصحّحها على As Shot.

## مصمّمة لحفلات الزفاف والمعمودية

مراسم أرثوذكسية وكاثوليكية، كنائس مظلمة، ضوء النوافذ، تصوير خارجي، عشاء ورقص، من دون فلاش أو بفلاش واحد أو أكثر. أرها بضع صور من كل إضاءة فتتبعها.

| الإضاءة | الصور | دون تعديل | بعد 50 صورة |
|---|--:|--:|--:|
| مع فلاش | 960 | 0.77 | **0.27** |
| من دون فلاش | 699 | 0.50 | **0.30** |
| معمودية × 2 | 340 | 0.95 | **0.29** |

متوسط خطأ التعريض بوحدة EV. تسجّل الكاميرا أن الفلاش عمل فقط، ولا تسجّل العدد.

## مقارنة مع Aftershoot

جرّبت Aftershoot وإصدارًا سابقًا من هذه الإضافة في عدة حفلات زفاف. في التعريض وتوازن اللون الأبيض **وجدت أداتي أكثر موثوقية**، لأنها تتعلّم إضاءة الزفاف الذي تعدّله. هذه تجربتي كمصوّر، وليست اختبارًا مستقلًا.

|  | هذه الإضافة | Aftershoot Edit |
|---|---|---|
| **السعر** | مجانية، والكود متاح | من 30 دولارًا شهريًا |
| **الصور اللازمة لتعلّم أسلوبك** | 10 من الزفاف الحالي، والأفضل 50 | من 2,500 إلى 5,000 لملف Professional، ولا شيء لملف Instant |
| **ما الذي تضبطه** | التعريض والحرارة والصبغة | تعديل كامل مع القص والتقويم والأقنعة |
| **الفرز والتنميق** | لا | نعم، في خطط أخرى |
| **يعمل مع** | Lightroom Classic أو ملفات XMP | Lightroom وCapture One وغيرهما |
| **النظام** | Windows، ولم يُختبر Mac | Windows وMac |
| **تبقى الصور على حاسوبك** | نعم | نعم عند التحرير؛ ويُنشأ ملف Professional عبر الإنترنت |

اختر Aftershoot إذا أردت الفرز أو التنميق أو تعديلًا كاملًا في تطبيق واحد. معلومات Aftershoot من صفحتي [الأسعار](https://aftershoot.com/pricing/) و[المساعدة](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile) الرسميتين بتاريخ 27 ديسمبر 2026.

## تكلفة 1,000 صورة

| الأداة | السعر |
|---|---|
| **هذه الإضافة** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | 50$؛ أول 1,000 تعديل مجانية |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | ابتداءً من 30$ شهريًا |

جرى التحقق في 30 ديسمبر 2026. سعر Imagen حسب الاستخدام: 0.05$ لكل صورة، ويُضاف الحد الأدنى الشهري البالغ 7$ إلى رصيدك. تجري Imagen وAftershoot تحريرًا كاملًا، بينما تضبط هذه الإضافة التعريض وتوازن الأبيض فقط.

## ما الذي تم اختباره

| | |
|---|---|
| التوقّع | 1,659 صورة معدّلة من 8 حفلات زفاف لمصوّر واحد وبكاميرات Nikon. قد تختلف النتيجة حسب أسلوبك وكاميرتك. |
| المحرّك على Windows | تشغيل Learn وApply على ملفات DNG حقيقية، نحو 0.3 ثانية لكل صورة في المرة الأولى |
| القوائم والنوافذ وUndo | اختبارات آلية باستخدام Lightroom مُحاكى. كما اختبر المطوّر Learn وApply وUndo في Lightroom Classic الحقيقي. |
| سطر الأوامر | تشغيل Learn وApply وUndo على 62 ملف NEF حقيقيًا مع XMP. **لم تُختبر بعد قراءة النتيجة في Lightroom.** |
| Mac | لم يُختبر. يحتاج إلى Python والتثبيت من المصدر. |

## معلومات مفيدة

- تغيّر Exposure وTemperature وTint فقط، ويبقى باقي تعديلك كما هو.
- لا تغني عن عينك: راجع صور الظلال والصور الفنية.
- تُستثنى ملفات JPEG وملفات RAW من المستشعرات غير Bayer، مثل Fujifilm X-Trans.
- يُحفظ ما تعلّمته في `%APPDATA%\WeddingAutoExposure`، ولا يحذفه تحديث الإضافة.
- ملف `engine.exe` غير موقّع، لذلك قد يعرض Windows تحذيرًا. يمكنك قراءة الكود هنا أو بناؤه بنفسك.

## الأسئلة الشائعة

**هل تُرفع صوري إلى الإنترنت؟** لا. كل شيء يعمل على حاسوبك.

**هل تتغيّر ملفات RAW؟** لا. تغيّر الإضافة الإعدادات داخل كتالوج Lightroom فقط، ولا يكتب `wae.exe` سوى ملفات `.xmp`.

**ما الفرق بينها وبين زر Auto في Lightroom؟** لا يعرف زر Auto كيف عدّلت صور هذا الزفاف، أما هذه الإضافة فتتعلّم من الصور التي صحّحتها.

**هل تعمل مع نسخة Lightroom السحابية أو على الهاتف؟** لا، تعمل مع Lightroom Classic فقط.

**تظهر الرسالة “Only 4 edited photos found, at least 10 are needed”.** حدّد صورك المعدّلة في Lightroom واضغط **Ctrl+S**، ثم شغّل `learn` من جديد. وإذا استخدمت `--label` فتأكد من أنه يطابق نص التصنيف لديك.

**هل يمكنني التراجع؟** نعم، عبر **Undo on selected photos** أو `wae.exe undo`.

## التثبيت من المصدر

يحتاج إلى Python 3.12 أو أحدث.

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

</div>

→ `build\zip\WeddingAutoExposure.lrplugin`

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

أخبرني في [issue](../../issues) بنوع كاميرتك وإصدار Lightroom وقيمتي EV الظاهرتين بعد Learn. يُرجى عدم نشر صور العملاء.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

[PolyForm Noncommercial 1.0.0](LICENSE). مجاني، حتى لأعمالك المدفوعة في التصوير الفوتوغرافي والفيديو. لبيعه أو تقديمه كخدمة أو دمجه في منتج تجاري، اسأل أولًا عبر [issue](../../issues). بعض الأفكار مأخوذة من [Calotype](https://github.com/tobiashaas/Calotype)؛ راجع [NOTICE](NOTICE). مشروع مستقل لا علاقة له بشركة Adobe.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
