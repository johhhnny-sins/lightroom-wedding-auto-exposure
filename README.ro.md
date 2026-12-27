<h1 align="center">Wedding Auto Exposure pentru Lightroom Classic</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure pentru Lightroom Classic" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

</div>

Un plugin gratuit care învață **expunerea și temperatura de culoare** din pozele editate deja de tine la o nuntă, apoi le pune pe restul. Merge pe RAW și DNG, rulează pe PC-ul tău și nu trimite nimic pe internet.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Descarc%C4%83_pentru_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/F%C4%83--mi_cinste_cu_o_cafea-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Fă-mi cinste cu o cafea" height="46"></a>
</p>

> [!NOTE]
> **Versiune de început (0.1).** Încearcă întâi pe câteva poze. Orice schimbare se poate anula.

## Cum funcționează

![1. Edit 2. Learn 3. Apply](images/steps.svg)

## Instalare

1. Descarcă ZIP-ul și dezarhivează-l într-un folder care rămâne la locul lui, de exemplu `Documents`.
2. În Lightroom Classic: **File → Plug-in Manager → Add**, apoi alegi folderul `WeddingAutoExposure.lrplugin`.
3. Meniurile sunt în engleză. Ferestrele pot fi și în română: alegi limba în Plug-in Manager, apoi **Reload Plug-in**.

## Folosire

1. Editează cam **50 de poze** din toate momentele zilei: pregătiri, ceremonie, exterior, masă, dans. Minimum 10.
2. Selectează-le, apoi **Library → Plug-in Extras → Learn from this wedding**. Îți spune cât greșește pe poze pe care nu i le-ai arătat.
3. Selectează toată nunta, apoi **Apply exposure and white balance**. Pozele editate de tine sunt sărite.
4. Verifică rezultatul. Corectează ce nu-ți place, apoi din nou Learn și Apply: se apropie tot mai mult.
5. Nu-ți place? **Undo on selected photos** readuce valorile dinainte. Fiecare poză primește și un snapshot înainte de prima schimbare.

## Rezultate

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

Cu 50 de poze învățate, eroarea medie de expunere a scăzut de la **0,65 EV la 0,29 EV**, iar 64% din poze au ajuns la cel mult 0,3 EV de editarea finală.

Temperatura se învață doar din aceeași nuntă, pentru că o regulă generală nu a ajutat. Cu 50 de poze, eroarea medie a scăzut cu 28% față de As Shot. Pozele dintr-o lumină pe care n-ai corectat-o rămân As Shot.

## Ce s-a testat

| | |
|---|---|
| Predicția | 1.659 de poze editate de la 8 nunți, un singur fotograf, aparate Nikon. Cu stilul și aparatul tău poate ieși altfel. |
| Motorul pe Windows | Learn și Apply pe DNG-uri reale, cam 0,3 secunde pe poză prima dată |
| Meniuri, ferestre, Undo | Teste automate cu un Lightroom simulat. **Încă nerulat în Lightroom Classic real.** |
| Mac | Netestat. Are nevoie de Python și de instalare din surse. |

## Bine de știut

- Schimbă doar Exposure, Temperature și Tint. Restul editării rămâne.
- Nu îți înlocuiește ochiul: siluetele și alte poze artistice trebuie verificate.
- Fișierele JPEG sunt sărite. La fel și RAW-urile de la senzori care nu sunt Bayer, cum e Fujifilm X-Trans.
- Ce a învățat rămâne în `%APPDATA%\WeddingAutoExposure`. Actualizarea pluginului nu șterge nimic de acolo.
- `engine.exe` nu e semnat, deci Windows poate afișa un avertisment. Poți citi codul aici sau îl poți construi singur.

## Instalare din surse

Ai nevoie de Python 3.12 sau mai nou.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## Contribuie

Scrie într-un [issue](../../issues) ce aparat și ce versiune de Lightroom ai, plus cele două valori EV afișate după Learn. Te rog să nu publici pozele clienților.

## Licență

[MIT](LICENSE). Câteva idei vin din [Calotype](https://github.com/tobiashaas/Calotype); vezi [NOTICE](NOTICE). Proiect independent, fără legătură cu Adobe.
