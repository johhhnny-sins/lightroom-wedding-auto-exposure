<h1 align="center">Wedding Auto Exposure for Lightroom Classic</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure for Lightroom Classic" width="100%"></p>

<div align="center">

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

A free plug-in that learns **exposure and white balance** from the photos you already edited at a wedding, then sets them on the rest. It works on RAW and DNG, runs on your own PC and uploads nothing.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/Buy_me_a_coffee-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Buy me a coffee" height="46"></a>
</p>

> [!NOTE]
> **Early version (0.1).** Try it on a few photos first. Every change can be undone.

## How it works

![1. Edit 2. Learn 3. Apply](images/steps.svg)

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

## Results

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

With 50 learned photos, the average exposure error fell from **0.65 EV to 0.29 EV**, and 64% of the photos landed within 0.3 EV of the final edit.

White balance is learned only from the same wedding, because a general rule did not help. With 50 photos, its average error fell by 28% compared with As Shot. Photos in light you never corrected stay As Shot.

## What has been tested

| | |
|---|---|
| Prediction | 1,659 edited photos from 8 weddings, one photographer, Nikon cameras. Your style and camera may give other results. |
| Windows engine | Learn and Apply on real DNG files, about 0.3 seconds per photo the first time |
| Menus, dialogs, Undo | Automatic tests with a simulated Lightroom. **Not yet run in the real Lightroom Classic.** |
| Mac | Not tested. It needs Python and an install from source. |

## Good to know

- It sets only Exposure, Temperature and Tint. Everything else in your edit stays.
- It does not replace your eye: silhouettes and other artistic photos need a check.
- JPEG files are skipped. So are RAW files from sensors that are not Bayer, such as Fujifilm X-Trans.
- What it learned stays in `%APPDATA%\WeddingAutoExposure`. Updating the plug-in does not erase it.
- `engine.exe` is not signed, so Windows may show a warning. You can read the code here or build it yourself.

## Install from source

Needs Python 3.12 or newer.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## Contributing

Tell me in an [issue](../../issues) which camera and Lightroom version you use, and the two EV numbers shown after Learn. Please do not post clients’ photos.

## License

[MIT](LICENSE). Some ideas come from [Calotype](https://github.com/tobiashaas/Calotype); see [NOTICE](NOTICE). Independent project, not affiliated with Adobe.
