<h1 align="center">Wedding Auto Exposure: expunere și balans de alb pentru toată nunta, în Lightroom Classic</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure: expunere și balans de alb pentru toată nunta, în Lightroom Classic" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

</div>

Un plugin gratuit care învață **expunerea și temperatura de culoare** din pozele editate deja de tine la o nuntă, apoi le pune pe restul. Merge pe RAW și DNG, rulează pe PC-ul tău și nu trimite nimic pe internet.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Descarc%C4%83_pentru_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Las%C4%83_un_bac%C8%99i%C8%99-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Învață din nunta asta**: ajung între 10 și 50 de poze editate
- **Privat**: nimic nu pleacă de pe calculator, nici la învățare
- **Gratuit, cu anulare proprie**: merge și din linia de comandă, pe fișiere XMP

> [!NOTE]
> **Versiune de început (0.1).** Încearcă întâi pe câteva poze. Orice schimbare se poate anula.

![Demo: Wedding Auto Exposure](images/demo.gif)

## Cum funcționează

![1. Edit 2. Learn 3. Apply](images/steps.png)

## Cerințe și dependențe

| Ce | Obligatoriu? | Detalii |
|---|---|---|
| Windows 10 sau 11, pe 64 de biți | Da | Testat pe Windows 11 |
| Lightroom Classic | Pentru plugin | Autorul îl folosește pe versiunea 12.3. În Lightroom-ul din cloud nu merge. |
| Poze RAW (senzor Bayer) sau DNG | Da | Minimum 10 editate deja de tine, ideal 50 |
| Fișiere XMP lângă RAW-uri | Doar pentru `wae.exe` | Le salvezi din Lightroom cu **Ctrl+S** |
| Internet | Doar la descărcare | Nu se încarcă nimic |
| Python 3.12 sau mai nou, `rawpy`, `numpy`, `ExifRead` | Doar din surse | `build.ps1` instalează bibliotecile din `requirements.txt`, plus PyInstaller și `lupa` pentru împachetare și teste |

ZIP-ul are deja tot ce îi trebuie: nu instalezi Python.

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

## Fără plugin: linie de comandă și XMP

În ZIP găsești și `wae.exe`. Citește editările tale din fișierele `.xmp` de lângă RAW-uri și scrie acolo valorile noi. RAW-urile nu sunt modificate niciodată.

1. În Lightroom, pune o etichetă de culoare pe pozele editate, de exemplu Red. Selectează toată nunta și apasă **Ctrl+S**, ca să salvezi fișierele XMP.
2. Deschide PowerShell în folderul `WeddingAutoExposure.lrplugin\engine` și rulează:

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. În Lightroom, selectează pozele, apoi **Metadata → Read Metadata from Files**.

- `--label` trebuie să fie exact textul etichetei din Lightroom-ul tău. Fără el, învață din toate pozele cu expunerea sau temperatura schimbată.
- Fișierele DNG sunt sărite, pentru că își țin reglajele în interior. Pentru ele folosește pluginul.
- Salvează fișierele XMP înainte de Apply. O poză fără XMP primește un fișier nou doar cu aceste valori, iar citirea lui poate înlocui alte reglaje din catalog.

## Cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) (în engleză) îi explică agentului cum folosește `wae` în siguranță. Codex îl citește singur, iar Claude Code îl încarcă prin `CLAUDE.md`. În orice alt program, cere-i întâi să citească `AGENTS.md`.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

Pornește programul în folderul acela, apoi lipește:

> Citește AGENTS.md. Pozele de la nuntă sunt în D:\Weddings\June 14, iar cele editate de mine au eticheta Red. Învață din ele, arată-mi întâi o simulare și întreabă-mă înainte să scrii ceva.

## Rezultate

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

Cu 50 de poze învățate, eroarea medie de expunere a scăzut de la **0,65 EV la 0,29 EV**, iar 64% din poze au ajuns la cel mult 0,3 EV de editarea finală.

Temperatura se învață doar din aceeași nuntă, pentru că o regulă generală nu a ajutat. Cu 50 de poze, eroarea medie a scăzut cu 28% față de As Shot. Pozele dintr-o lumină pe care n-ai corectat-o rămân As Shot.

## Făcut pentru nunți și botezuri

Ceremonii ortodoxe și catolice, biserici întunecate, lumină de la geam, exterior, masă și dans, fără blitz, cu unul sau cu mai multe. Îi arăți câteva poze din fiecare lumină și le urmează.

| Lumină | Poze | Neatinse | După 50 de poze |
|---|--:|--:|--:|
| Cu blitz | 960 | 0,77 | **0,27** |
| Fără blitz | 699 | 0,50 | **0,30** |
| Botez × 2 | 340 | 0,95 | **0,29** |

Eroarea medie de expunere, în EV. Aparatul notează doar că s-a declanșat un blitz, nu și câte.

## Comparație cu Aftershoot

Am testat Aftershoot și o versiune anterioară a acestui plugin la mai multe nunți. La expunere și temperatură, **al meu mi s-a părut mai fiabil**, pentru că învață lumina nunții pe care o editezi. E experiența mea de fotograf, nu un test independent.

|  | Acest plugin | Aftershoot Edit |
|---|---|---|
| **Preț** | Gratuit, cu codul inclus | De la 30 $ pe lună |
| **Poze necesare ca să-ți învețe stilul** | 10, ideal 50, din nunta curentă | Între 2.500 și 5.000 pentru un profil Professional, niciuna pentru unul Instant |
| **Ce reglează** | Expunere, temperatură, tentă | Editare completă, plus crop, îndreptare și măști |
| **Selecție și retuș** | Nu | Da, în alte abonamente |
| **Merge cu** | Lightroom Classic sau fișiere XMP | Lightroom, Capture One și altele |
| **Sistem** | Windows; Mac netestat | Windows și Mac |
| **Pozele rămân pe calculatorul tău** | Da | Da, la editare; profilul Professional se face online |

Alege Aftershoot dacă vrei selecție, retuș sau editare completă într-o singură aplicație. Datele despre Aftershoot vin din paginile lor de [prețuri](https://aftershoot.com/pricing/) și [ajutor](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile), verificate pe 27 decembrie 2026.

## Cât costă 1.000 de poze

| Unealtă | Preț |
|---|---|
| **Pluginul acesta** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | 50 $; primele 1.000 de editări sunt gratuite |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | De la 30 $ pe lună |

Verificat pe 30 decembrie 2026. Imagen: plată la utilizare, 0,05 $ pe poză. Minimul lunar de 7 $ se adaugă la creditul tău. Imagen și Aftershoot fac o editare completă; pluginul acesta reglează doar expunerea și balansul de alb.

## Ce s-a testat

| | |
|---|---|
| Predicția | 1.659 de poze editate de la 8 nunți, un singur fotograf, aparate Nikon. Cu stilul și aparatul tău poate ieși altfel. |
| Motorul pe Windows | Learn și Apply pe DNG-uri reale, cam 0,3 secunde pe poză prima dată |
| Meniuri, ferestre, Undo | Teste automate cu un Lightroom simulat. Learn, Apply și Undo, testate de autor și în Lightroom Classic real. |
| Linia de comandă | Learn, Apply și Undo pe 62 de NEF-uri reale cu XMP. **Citirea rezultatului înapoi în Lightroom nu e testată încă.** |
| Mac | Netestat. Are nevoie de Python și de instalare din surse. |

## Bine de știut

- Schimbă doar Exposure, Temperature și Tint. Restul editării rămâne.
- Nu îți înlocuiește ochiul: siluetele și alte poze artistice trebuie verificate.
- Fișierele JPEG sunt sărite. La fel și RAW-urile de la senzori care nu sunt Bayer, cum e Fujifilm X-Trans.
- Ce a învățat rămâne în `%APPDATA%\WeddingAutoExposure`. Actualizarea pluginului nu șterge nimic de acolo.
- `engine.exe` nu e semnat, deci Windows poate afișa un avertisment. Poți citi codul aici sau îl poți construi singur.

## Întrebări frecvente

**Îmi încarcă pozele undeva?** Nu. Totul rulează pe PC-ul tău.

**Modifică fișierele RAW?** Nu. Pluginul schimbă reglajele din catalogul Lightroom, iar `wae.exe` scrie doar fișiere `.xmp`.

**Prin ce diferă de butonul Auto din Lightroom?** Auto nu știe cum ai editat nunta asta. Pluginul învață din pozele pe care le-ai corectat deja.

**Merge cu Lightroom din cloud sau pe telefon?** Nu, doar cu Lightroom Classic.

**Scrie „Only 4 edited photos found, at least 10 are needed”.** Selectează pozele editate în Lightroom, apasă **Ctrl+S** și rulează din nou `learn`. Dacă ai folosit `--label`, verifică să fie exact textul etichetei tale.

**Pot reveni la cum era?** Da, cu **Undo on selected photos** sau `wae.exe undo`.

## Instalare din surse

Ai nevoie de Python 3.12 sau mai nou.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Scrie într-un [issue](../../issues) ce aparat și ce versiune de Lightroom ai, plus cele două valori EV afișate după Learn. Te rog să nu publici pozele clienților.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues). Câteva idei vin din [Calotype](https://github.com/tobiashaas/Calotype); vezi [NOTICE](NOTICE). Proiect independent, fără legătură cu Adobe.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
