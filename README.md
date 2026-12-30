<h1 align="center">Wedding Auto Exposure: Batch Edit Exposure and White Balance in Lightroom Classic</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure: Batch Edit Exposure and White Balance in Lightroom Classic" width="100%"></p>

<div align="center">

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

A free plug-in that learns **exposure and white balance** from the photos you already edited at a wedding, then sets them on the rest. It works on RAW and DNG, runs on your own PC and uploads nothing.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Learns from this wedding**: 10 to 50 edited photos are enough
- **Private**: nothing is uploaded, not even for learning
- **Free, with its own undo**: also works from the command line, on XMP files

> [!NOTE]
> **Early version (0.1).** Try it on a few photos first. Every change can be undone.

![Demo: Wedding Auto Exposure](images/demo.gif)

## How it works

![1. Edit 2. Learn 3. Apply](images/steps.png)

## Prerequisites and dependencies

| What | Needed? | Details |
|---|---|---|
| Windows 10 or 11, 64-bit | Yes | Tested on Windows 11 |
| Lightroom Classic | For the plug-in | Used by the author on version 12.3. The cloud version of Lightroom cannot run it. |
| RAW (Bayer sensor) or DNG photos | Yes | At least 10 you already edited, ideally 50 |
| XMP files next to the RAW files | Only for `wae.exe` | Save them from Lightroom with **Ctrl+S** |
| Internet connection | Only to download | Nothing is uploaded |
| Python 3.12 or newer, `rawpy`, `numpy`, `ExifRead` | Only from source | `build.ps1` installs the libraries from `requirements.txt`, plus PyInstaller and `lupa` for the build and the tests |

The ZIP already contains everything it needs: you do not install Python.

## Install

1. Download the ZIP and extract it to a folder that will stay in place, for example `Documents`.
2. In Lightroom Classic: **File → Plug-in Manager → Add**, then choose the folder `WeddingAutoExposure.lrplugin`.
3. The menus are in English. Dialogs can also be in Romanian: choose the language in the Plug-in Manager, then **Reload Plug-in**.

## Use

1. Edit about **50 photos** from every part of the day: getting ready, ceremony, outdoors, dinner, dance floor. At least 10.
2. Select them, then **Library → Plug-in Extras → Learn from this wedding**. It tells you how far off it is on photos it was not shown.
3. Select the whole wedding, then **Apply exposure and white balance**. The photos you edited yourself are skipped.
4. Go through the result. Correct what you do not like, then Learn and Apply again: it gets closer.
5. Not happy? **Undo on selected photos** brings back your earlier values. Each photo also gets a snapshot before the first change.

## Without the plug-in: command line and XMP

The ZIP also contains `wae.exe`. It reads your edits from the `.xmp` files next to the RAW files and writes the new values there. The RAW files are never changed.

1. In Lightroom, give your edited photos a colour label, for example Red. Select the whole wedding and press **Ctrl+S** to save the XMP files.
2. Open PowerShell in the folder `WeddingAutoExposure.lrplugin\engine` and run:

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. In Lightroom, select the photos, then **Metadata → Read Metadata from Files**.

- `--label` must match the label text in your Lightroom. Without it, every photo with changed exposure or white balance is learned from.
- DNG files are skipped, because they keep their settings inside the file. Use the plug-in for those.
- Save the XMP files before Apply. A photo without one gets a new file with only these values, and reading it can replace other settings from your catalog.

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to use `wae` safely. Codex reads it automatically, and Claude Code loads it through `CLAUDE.md`. In any other tool, ask it to read `AGENTS.md` first.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

Start your tool in that folder, then paste:

> Read AGENTS.md. My wedding photos are in D:\Weddings\June 14, and the ones I edited have the Red label. Learn from them, show me a dry run, and ask me before you write anything.

## Results

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

With 50 learned photos, the average exposure error fell from **0.65 EV to 0.29 EV**, and 64% of the photos landed within 0.3 EV of the final edit.

White balance is learned only from the same wedding, because a general rule did not help. With 50 photos, its average error fell by 28% compared with As Shot. Photos in light you never corrected stay As Shot.

## Made for weddings and christenings

Orthodox and Catholic ceremonies, dark churches, window light, outdoors, dinner and dance floor, with no speedlight, one or several. You show it a few photos from each light and it follows them.

| Light | Photos | Untouched | After 50 photos |
|---|--:|--:|--:|
| With speedlight | 960 | 0.77 | **0.27** |
| Without speedlight | 699 | 0.50 | **0.30** |
| Christening × 2 | 340 | 0.95 | **0.29** |

Average exposure error, in EV. The camera only records that a flash fired, not how many.

## Compared with Aftershoot

I tested Aftershoot and an earlier version of this plug-in on several weddings. For exposure and white balance, **I found mine more reliable**, because it learns the light of the wedding you are editing. That is my experience as a photographer, not an independent benchmark.

|  | This plug-in | Aftershoot Edit |
|---|---|---|
| **Price** | Free, code included | From $30 a month |
| **Photos needed to learn your style** | 10, ideally 50, from the current wedding | 2,500 to 5,000 for a Professional profile, none for an Instant one |
| **What it adjusts** | Exposure, temperature, tint | A full edit, plus crop, straighten and masks |
| **Culling and retouching** | No | Yes, in other plans |
| **Works with** | Lightroom Classic, or XMP files | Lightroom, Capture One and others |
| **System** | Windows; Mac not tested | Windows and Mac |
| **Photos stay on your computer** | Yes | Yes when editing; a Professional profile is built online |

Choose Aftershoot if you want culling, retouching or a complete edit in one app. Aftershoot details come from its [pricing](https://aftershoot.com/pricing/) and [help](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile) pages, checked on 27 December 2026.

## What 1,000 photos cost

| Tool | Price |
|---|---|
| **This plug-in** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | $50; your first 1,000 edits are free |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | From $30 a month |

Checked on 30 December 2026. Imagen: pay as you go, $0.05 per photo. Its $7 monthly minimum is added to your credit. Imagen and Aftershoot make a complete edit; this plug-in sets only exposure and white balance.

## What has been tested

| | |
|---|---|
| Prediction | 1,659 edited photos from 8 weddings, one photographer, Nikon cameras. Your style and camera may give other results. |
| Windows engine | Learn and Apply on real DNG files, about 0.3 seconds per photo the first time |
| Menus, dialogs, Undo | Automatic tests with a simulated Lightroom. Learn, Apply and Undo also tested by the author in the real Lightroom Classic. |
| Command line | Learn, Apply and Undo on 62 real NEF files with XMP. **Reading the result back in Lightroom is not tested yet.** |
| Mac | Not tested. It needs Python and an install from source. |

## Good to know

- It sets only Exposure, Temperature and Tint. Everything else in your edit stays.
- It does not replace your eye: silhouettes and other artistic photos need a check.
- JPEG files are skipped. So are RAW files from sensors that are not Bayer, such as Fujifilm X-Trans.
- What it learned stays in `%APPDATA%\WeddingAutoExposure`. Updating the plug-in does not erase it.
- `engine.exe` is not signed, so Windows may show a warning. You can read the code here or build it yourself.

## FAQ

**Does it upload my photos?** No. Everything runs on your PC.

**Does it change my RAW files?** No. The plug-in changes the settings in your Lightroom catalog, and `wae.exe` writes only `.xmp` files.

**How is it different from the Auto button in Lightroom?** Auto does not know how you edited this wedding. This plug-in learns from the photos you already corrected.

**Does it work with the cloud version of Lightroom, or on a phone?** No, only with Lightroom Classic.

**It says “Only 4 edited photos found, at least 10 are needed”.** Select your edited photos in Lightroom and press **Ctrl+S**, then run `learn` again. If you used `--label`, check that the text matches your label.

**Can I go back?** Yes, with **Undo on selected photos** or `wae.exe undo`.

## Install from source

Needs Python 3.12 or newer.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Tell me in an [issue](../../issues) which camera and Lightroom version you use, and the two EV numbers shown after Learn. Please do not post clients’ photos.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues). Some ideas come from [Calotype](https://github.com/tobiashaas/Calotype); see [NOTICE](NOTICE). Independent project, not affiliated with Adobe.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).
