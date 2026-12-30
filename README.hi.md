<h1 align="center">Wedding Auto Exposure: Lightroom Classic में शादी की फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस एक साथ ठीक करें</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure: Lightroom Classic में शादी की फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस एक साथ ठीक करें" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

मुफ़्त प्लग-इन, जो शादी की आपकी एडिट की हुई फ़ोटो से **एक्सपोज़र और व्हाइट बैलेंस** सीखता है और उन्हें बाकी फ़ोटो पर लगाता है। RAW और DNG पर काम करता है, आपके PC पर चलता है और कुछ भी अपलोड नहीं करता।

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows_%E0%A4%95%E0%A5%87_%E0%A4%B2%E0%A4%BF%E0%A4%8F_%E0%A4%A1%E0%A4%BE%E0%A4%89%E0%A4%A8%E0%A4%B2%E0%A5%8B%E0%A4%A1_%E0%A4%95%E0%A4%B0%E0%A5%87%E0%A4%82_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows के लिए डाउनलोड करें (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%E0%A4%9F%E0%A4%BF%E0%A4%AA_%E0%A4%A6%E0%A5%87%E0%A4%95%E0%A4%B0_%E0%A4%B8%E0%A4%B9%E0%A4%AF%E0%A5%8B%E0%A4%97_%E0%A4%95%E0%A4%B0%E0%A5%87%E0%A4%82-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **इसी शादी से सीखता है**: 10 से 50 एडिट की हुई फ़ोटो काफ़ी हैं
- **निजी**: कुछ भी अपलोड नहीं होता, सीखने के लिए भी नहीं
- **मुफ़्त, अपने undo के साथ**: कमांड लाइन से XMP फ़ाइलों पर भी चलता है

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** पहले कुछ फ़ोटो पर आज़माएँ। हर बदलाव वापस लिया जा सकता है।

![डेमो: Wedding Auto Exposure](images/demo.gif)

## यह कैसे काम करता है

![1. Edit 2. Learn 3. Apply](images/steps.png)

## ज़रूरी चीज़ें और डिपेंडेंसी

| क्या | ज़रूरी? | जानकारी |
|---|---|---|
| Windows 10 या 11, 64-बिट | हाँ | Windows 11 पर जाँचा गया |
| Lightroom Classic | प्लग-इन के लिए | लेखक इसे संस्करण 12.3 पर इस्तेमाल करता है। Lightroom के क्लाउड संस्करण में यह नहीं चलता। |
| RAW (Bayer सेंसर) या DNG फ़ोटो | हाँ | कम से कम 10 फ़ोटो आपकी एडिट की हुई हों, 50 हों तो सबसे अच्छा |
| RAW के साथ रखी XMP फ़ाइलें | सिर्फ़ `wae.exe` के लिए | Lightroom में **Ctrl+S** दबाकर सेव करें |
| इंटरनेट | सिर्फ़ डाउनलोड के लिए | कुछ भी अपलोड नहीं होता |
| Python 3.12 या नया, `rawpy`, `numpy`, `ExifRead` | सिर्फ़ सोर्स से चलाने पर | `build.ps1` `requirements.txt` की लाइब्रेरी इंस्टॉल करता है, साथ में बिल्ड और टेस्ट के लिए PyInstaller और `lupa` भी |

ZIP में सब कुछ पहले से है, इसलिए Python इंस्टॉल नहीं करना पड़ता।

## इंस्टॉल करें

1. ZIP डाउनलोड करके ऐसे फ़ोल्डर में निकालें जिसे आप बाद में न हटाएँ, जैसे `Documents`।
2. Lightroom Classic में **File → Plug-in Manager → Add** खोलें और `WeddingAutoExposure.lrplugin` फ़ोल्डर चुनें।
3. मेनू अंग्रेज़ी में हैं। डायलॉग अंग्रेज़ी और रोमानियाई में उपलब्ध हैं।

## उपयोग

1. दिन के हर हिस्से से लगभग **50 फ़ोटो** एडिट करें: तैयारी, रस्में, आउटडोर, भोजन, डांस। कम से कम 10।
2. उन्हें चुनें और **Library → Plug-in Extras → Learn from this wedding** चलाएँ। यह बताता है कि अनदेखी फ़ोटो पर कितनी गलती होती है।
3. पूरी शादी चुनें और **Apply exposure and white balance** चलाएँ। आपकी एडिट की हुई फ़ोटो छोड़ दी जाती हैं।
4. नतीजा देखें, जो पसंद न आए उसे ठीक करें, फिर दोबारा Learn और Apply चलाएँ। नतीजा और करीब आएगा।
5. पसंद नहीं आया? **Undo on selected photos** पुराने मान लौटा देता है। पहले बदलाव से पहले हर फ़ोटो का स्नैपशॉट भी बनता है।

## प्लग-इन के बिना: कमांड लाइन और XMP

ZIP में `wae.exe` भी है। यह RAW के साथ रखी `.xmp` फ़ाइलों से आपकी एडिट पढ़ता है और नए मान वहीं लिखता है। RAW फ़ाइलें कभी नहीं बदलतीं।

1. Lightroom में एडिट की हुई फ़ोटो को रंग का लेबल दें, जैसे Red। पूरी शादी चुनें और XMP फ़ाइलें सहेजने के लिए **Ctrl+S** दबाएँ।
2. `WeddingAutoExposure.lrplugin\engine` फ़ोल्डर में PowerShell खोलें और चलाएँ:

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. Lightroom में फ़ोटो चुनें, फिर **Metadata → Read Metadata from Files**।

- `--label` आपके Lightroom के लेबल के शब्द से मेल खाना चाहिए। इसके बिना यह बदले हुए एक्सपोज़र या व्हाइट बैलेंस वाली हर फ़ोटो से सीखता है।
- DNG छोड़ दी जाती हैं, क्योंकि उनकी सेटिंग फ़ाइल के अंदर होती है। उनके लिए प्लग-इन इस्तेमाल करें।
- Apply से पहले XMP सहेजें। बिना XMP वाली फ़ोटो को केवल इन मानों वाली नई फ़ाइल मिलती है, और उसे पढ़ने से कैटलॉग की दूसरी सेटिंग बदल सकती हैं।

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) (अंग्रेज़ी में) AI एजेंट को बताती है कि `wae` को सुरक्षित तरीके से कैसे इस्तेमाल करना है। Codex इसे अपने-आप पढ़ता है और Claude Code इसे `CLAUDE.md` के ज़रिए पढ़ता है। किसी और टूल में पहले उससे `AGENTS.md` पढ़ने को कहें।

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

उसी फ़ोल्डर में अपना टूल शुरू करें और यह पेस्ट करें:

> AGENTS.md पढ़ो। शादी की फ़ोटो D:\Weddings\June 14 में हैं और मेरी एडिट की हुई फ़ोटो पर Red लेबल है। उनसे सीखो, पहले मुझे ड्राई रन दिखाओ, और कुछ भी लिखने से पहले मुझसे पूछो।

## नतीजे

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

50 फ़ोटो से सीखने पर औसत एक्सपोज़र त्रुटि **0.65 EV से घटकर 0.29 EV** हुई, और 64% फ़ोटो अंतिम एडिट से 0.3 EV के भीतर रहीं।

व्हाइट बैलेंस केवल उसी शादी से सीखा जाता है, क्योंकि सामान्य नियम से मदद नहीं मिली। 50 फ़ोटो से औसत त्रुटि As Shot की तुलना में 28% घटी। जिस रोशनी को आपने कभी ठीक नहीं किया, उसकी फ़ोटो As Shot रहती हैं।

## शादियों और बपतिस्मा के लिए बना

ऑर्थोडॉक्स और कैथोलिक समारोह, अँधेरे चर्च, खिड़की की रोशनी, आउटडोर, भोजन और डांस फ़्लोर। बिना स्पीडलाइट, एक या कई के साथ। हर रोशनी की कुछ फ़ोटो दिखाएँ और यह उन्हीं के अनुसार चलता है।

| रोशनी | फ़ोटो | बिना एडिट | 50 फ़ोटो के बाद |
|---|--:|--:|--:|
| स्पीडलाइट के साथ | 960 | 0.77 | **0.27** |
| स्पीडलाइट के बिना | 699 | 0.50 | **0.30** |
| बपतिस्मा × 2 | 340 | 0.95 | **0.29** |

औसत एक्सपोज़र त्रुटि, EV में। कैमरा केवल यह दर्ज करता है कि फ़्लैश चला, यह नहीं कि कितने।

## Aftershoot से तुलना

मैंने Aftershoot और इस प्लग-इन के एक पुराने संस्करण को कई शादियों पर आज़माया। एक्सपोज़र और व्हाइट बैलेंस में **मुझे अपना टूल ज़्यादा भरोसेमंद लगा**, क्योंकि यह उसी शादी की रोशनी सीखता है जिसे आप एडिट कर रहे हैं। यह फ़ोटोग्राफ़र के रूप में मेरा अनुभव है, स्वतंत्र परीक्षण नहीं।

|  | यह प्लग-इन | Aftershoot Edit |
|---|---|---|
| **कीमत** | मुफ़्त, कोड सहित | $30 प्रति माह से |
| **शैली सीखने के लिए फ़ोटो** | मौजूदा शादी की 10, बेहतर हो तो 50 | Professional प्रोफ़ाइल के लिए 2,500 से 5,000; Instant के लिए एक भी नहीं |
| **क्या बदलता है** | एक्सपोज़र, तापमान, टिंट | पूरी एडिट, साथ में क्रॉप, सीधा करना और मास्क |
| **चयन और रीटचिंग** | नहीं | हाँ, दूसरे प्लान में |
| **किसके साथ चलता है** | Lightroom Classic या XMP फ़ाइलें | Lightroom, Capture One और अन्य |
| **सिस्टम** | Windows; Mac पर जाँचा नहीं गया | Windows और Mac |
| **फ़ोटो आपके कंप्यूटर पर रहती हैं** | हाँ | एडिटिंग के समय हाँ; Professional प्रोफ़ाइल ऑनलाइन बनती है |

अगर आपको एक ही ऐप में चयन, रीटचिंग या पूरी एडिट चाहिए तो Aftershoot चुनें। उसकी जानकारी उसके [कीमत](https://aftershoot.com/pricing/) और [सहायता](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile) पेज से है, 27 दिसंबर 2026 को देखी गई।

## 1,000 फ़ोटो का ख़र्च

| टूल | कीमत |
|---|---|
| **यह प्लग-इन** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | $50; पहली 1,000 एडिट मुफ़्त |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | $30 प्रति माह से |

30 दिसंबर 2026 को जाँचा गया। Imagen: इस्तेमाल के हिसाब से, $0.05 प्रति फ़ोटो। हर महीने की न्यूनतम $7 राशि आपके क्रेडिट में जुड़ती है। Imagen और Aftershoot पूरी एडिटिंग करते हैं; यह प्लग-इन सिर्फ़ एक्सपोज़र और व्हाइट बैलेंस सेट करता है।

## क्या जाँचा गया है

| | |
|---|---|
| अनुमान | 8 शादियों की 1,659 एडिट की हुई फ़ोटो, एक फ़ोटोग्राफ़र, Nikon कैमरे। आपकी शैली और कैमरे से नतीजा अलग हो सकता है। |
| Windows इंजन | असली DNG फ़ाइलों पर Learn और Apply, पहली बार लगभग 0.3 सेकंड प्रति फ़ोटो |
| मेनू, डायलॉग, Undo | नकली Lightroom के साथ स्वचालित परीक्षण। लेखक ने Learn, Apply और Undo को असली Lightroom Classic में भी जाँचा है। |
| कमांड लाइन | XMP वाली 62 असली NEF फ़ाइलों पर Learn, Apply और Undo। **नतीजे को Lightroom में वापस पढ़ना अभी जाँचा नहीं गया।** |
| Mac | जाँचा नहीं गया। Python और सोर्स से इंस्टॉल करना ज़रूरी है। |

## ध्यान रखें

- यह केवल Exposure, Temperature और Tint बदलता है। बाकी एडिट वैसी ही रहती है।
- यह आपकी नज़र की जगह नहीं लेता: सिल्हूट और कलात्मक फ़ोटो खुद जाँचें।
- JPEG और गैर-Bayer सेंसर की RAW फ़ाइलें, जैसे Fujifilm X-Trans, छोड़ दी जाती हैं।
- सीखी हुई जानकारी `%APPDATA%\WeddingAutoExposure` में रहती है। प्लग-इन अपडेट करने से यह नहीं मिटती।
- `engine.exe` पर डिजिटल हस्ताक्षर नहीं है, इसलिए Windows चेतावनी दिखा सकता है। आप यहाँ कोड पढ़ सकते हैं या खुद बना सकते हैं।

## अक्सर पूछे जाने वाले सवाल

**क्या यह मेरी फ़ोटो अपलोड करता है?** नहीं। सारा काम आपके PC पर होता है।

**क्या यह मेरी RAW फ़ाइलें बदलता है?** नहीं। प्लग-इन सिर्फ़ Lightroom कैटलॉग की सेटिंग बदलता है और `wae.exe` सिर्फ़ `.xmp` फ़ाइलें लिखता है।

**यह Lightroom के Auto बटन से अलग कैसे है?** Auto को नहीं पता कि आपने इस शादी को कैसे एडिट किया है। यह प्लग-इन आपकी ठीक की हुई फ़ोटो से सीखता है।

**क्या यह Lightroom के क्लाउड संस्करण या मोबाइल पर चलता है?** नहीं, सिर्फ़ Lightroom Classic में।

**“Only 4 edited photos found, at least 10 are needed” दिखता है।** Lightroom में अपनी एडिट की हुई फ़ोटो चुनें, **Ctrl+S** दबाएँ और `learn` दोबारा चलाएँ। अगर `--label` लगाया है, तो देख लें कि वह आपके लेबल के शब्द से मेल खाता है।

**क्या पुरानी सेटिंग वापस आ सकती है?** हाँ, **Undo on selected photos** या `wae.exe undo` से।

## सोर्स से इंस्टॉल करें

Python 3.12 या नया चाहिए।

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.hi.md): वे RAW फ़ोटो ढूँढता है जिन्हें आपने कभी एक्सपोर्ट नहीं किया और उन्हें अलग रखता है
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.hi.md): डिलीवर की गई JPG फ़ोटो को लगभग एक तिहाई आकार का बनाता है, वापस लाने की सुविधा के साथ
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.hi.md): Android फ़ोन की फ़ोटो USB से PC पर कॉपी करता है और जाँचता है
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.hi.md): विदेशी रेडियो को आपके PC पर टेक्स्ट में बदलता है, Claude के लिए MCP सर्वर के साथ
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.hi.md): WordPress के पेज और पोस्ट का इतिहास Git में रखता है

## योगदान

[issue](../../issues) में अपना कैमरा, Lightroom का संस्करण और Learn के बाद दिखने वाले दोनों EV मान बताएँ। कृपया ग्राहकों की फ़ोटो पोस्ट न करें।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। मुफ़्त, आपके अपने सशुल्क फ़ोटो और वीडियो काम के लिए भी। इसे बेचने, सेवा के रूप में देने या किसी व्यावसायिक उत्पाद में शामिल करने से पहले [issue](../../issues) में पूछें।  कुछ विचार [Calotype](https://github.com/tobiashaas/Calotype) से लिए गए हैं; देखें [NOTICE](NOTICE)। स्वतंत्र प्रोजेक्ट, Adobe से कोई संबंध नहीं।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
