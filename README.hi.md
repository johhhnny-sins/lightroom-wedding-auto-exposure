<h1 align="center">Lightroom Classic के लिए Wedding Auto Exposure</h1>

<p align="center"><img src="images/banner.svg" alt="Lightroom Classic के लिए Wedding Auto Exposure" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

मुफ़्त प्लग-इन, जो शादी की आपकी एडिट की हुई फ़ोटो से **एक्सपोज़र और व्हाइट बैलेंस** सीखता है और उन्हें बाकी फ़ोटो पर लगाता है। RAW और DNG पर काम करता है, आपके PC पर चलता है और कुछ भी अपलोड नहीं करता।

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows_%E0%A4%95%E0%A5%87_%E0%A4%B2%E0%A4%BF%E0%A4%8F_%E0%A4%A1%E0%A4%BE%E0%A4%89%E0%A4%A8%E0%A4%B2%E0%A5%8B%E0%A4%A1_%E0%A4%95%E0%A4%B0%E0%A5%87%E0%A4%82_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows के लिए डाउनलोड करें (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/%E0%A4%AE%E0%A5%81%E0%A4%9D%E0%A5%87_%E0%A4%8F%E0%A4%95_%E0%A4%95%E0%A5%89%E0%A4%AB%E0%A4%BC%E0%A5%80_%E0%A4%AA%E0%A4%BF%E0%A4%B2%E0%A4%BE%E0%A4%8F%E0%A4%81-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="मुझे एक कॉफ़ी पिलाएँ" height="46"></a>
</p>

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** पहले कुछ फ़ोटो पर आज़माएँ। हर बदलाव वापस लिया जा सकता है।

## यह कैसे काम करता है

![1. Edit 2. Learn 3. Apply](images/steps.svg)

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
| **कीमत** | मुफ़्त, ओपन सोर्स | $30 प्रति माह से |
| **शैली सीखने के लिए फ़ोटो** | मौजूदा शादी की 10, बेहतर हो तो 50 | कम से कम 2,500, बेहतर हो तो 5,000 |
| **क्या बदलता है** | एक्सपोज़र, तापमान, टिंट | पूरी एडिट, साथ में क्रॉप, सीधा करना और मास्क |
| **चयन और रीटचिंग** | नहीं | हाँ, दूसरे प्लान में |
| **किसके साथ चलता है** | Lightroom Classic या XMP फ़ाइलें | Lightroom, Capture One और अन्य |
| **सिस्टम** | Windows; Mac पर जाँचा नहीं गया | Windows और Mac |
| **फ़ोटो आपके कंप्यूटर पर रहती हैं** | हाँ | हाँ |

अगर आपको एक ही ऐप में चयन, रीटचिंग या पूरी एडिट चाहिए तो Aftershoot चुनें। उसकी जानकारी उसके [कीमत](https://aftershoot.com/pricing/) और [सहायता](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile) पेज से है, 27 दिसंबर 2026 को देखी गई।

## क्या जाँचा गया है

| | |
|---|---|
| अनुमान | 8 शादियों की 1,659 एडिट की हुई फ़ोटो, एक फ़ोटोग्राफ़र, Nikon कैमरे। आपकी शैली और कैमरे से नतीजा अलग हो सकता है। |
| Windows इंजन | असली DNG फ़ाइलों पर Learn और Apply, पहली बार लगभग 0.3 सेकंड प्रति फ़ोटो |
| मेनू, डायलॉग, Undo | नकली Lightroom के साथ स्वचालित परीक्षण। **असली Lightroom Classic में अभी नहीं चलाया गया।** |
| कमांड लाइन | XMP वाली 62 असली NEF फ़ाइलों पर Learn, Apply और Undo। **नतीजे को Lightroom में वापस पढ़ना अभी जाँचा नहीं गया।** |
| Mac | जाँचा नहीं गया। Python और सोर्स से इंस्टॉल करना ज़रूरी है। |

## ध्यान रखें

- यह केवल Exposure, Temperature और Tint बदलता है। बाकी एडिट वैसी ही रहती है।
- यह आपकी नज़र की जगह नहीं लेता: सिल्हूट और कलात्मक फ़ोटो खुद जाँचें।
- JPEG और गैर-Bayer सेंसर की RAW फ़ाइलें, जैसे Fujifilm X-Trans, छोड़ दी जाती हैं।
- सीखी हुई जानकारी `%APPDATA%\WeddingAutoExposure` में रहती है। प्लग-इन अपडेट करने से यह नहीं मिटती।
- `engine.exe` पर डिजिटल हस्ताक्षर नहीं है, इसलिए Windows चेतावनी दिखा सकता है। आप यहाँ कोड पढ़ सकते हैं या खुद बना सकते हैं।

## सोर्स से इंस्टॉल करें

Python 3.12 या नया चाहिए।

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## योगदान

[issue](../../issues) में अपना कैमरा, Lightroom का संस्करण और Learn के बाद दिखने वाले दोनों EV मान बताएँ। कृपया ग्राहकों की फ़ोटो पोस्ट न करें।

## लाइसेंस

[MIT](LICENSE)। कुछ विचार [Calotype](https://github.com/tobiashaas/Calotype) से लिए गए हैं; देखें [NOTICE](NOTICE)। स्वतंत्र प्रोजेक्ट, Adobe से कोई संबंध नहीं।
