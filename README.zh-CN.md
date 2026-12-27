<h1 align="center">Wedding Auto Exposure（Lightroom Classic 插件）</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure（Lightroom Classic 插件）" width="100%"></p>

<div align="center">

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

免费插件：从你已经修好的婚礼照片中学习**曝光和白平衡**，再应用到其余照片。支持 RAW 和 DNG，在你自己的电脑上运行，不上传任何内容。

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD_Windows_%E7%89%88%EF%BC%88ZIP%EF%BC%89-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="下载 Windows 版（ZIP）" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/%E8%AF%B7%E6%88%91%E5%96%9D%E6%9D%AF%E5%92%96%E5%95%A1-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="请我喝杯咖啡" height="46"></a>
</p>

> [!NOTE]
> **早期版本（0.1）。** 请先用少量照片试用。所有更改都可以撤销。

## 工作原理

![1. Edit 2. Learn 3. Apply](images/steps.svg)

## 安装

1. 下载 ZIP，解压到一个不会再移动的文件夹，例如 `Documents`。
2. 在 Lightroom Classic 中打开 **File → Plug-in Manager → Add**，选择 `WeddingAutoExposure.lrplugin` 文件夹。
3. 菜单为英文，对话框提供英文和罗马尼亚文。

## 使用方法

1. 先修大约 **50 张照片**，覆盖全天各个环节：准备、仪式、户外、晚宴、舞池。至少 10 张。
2. 选中这些照片，点击 **Library → Plug-in Extras → Learn from this wedding**。它会告诉你在没见过的照片上误差有多大。
3. 选中整场婚礼，点击 **Apply exposure and white balance**。你自己修过的照片会被跳过。
4. 检查结果，改正不满意的照片，然后再次 Learn 和 Apply，结果会更接近。
5. 不满意？**Undo on selected photos** 会恢复之前的数值。首次更改前，每张照片还会保存一个快照。

## 测试结果

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

学习 50 张照片后，平均曝光误差从 **0.65 EV 降到 0.29 EV**，64% 的照片与最终修图相差不超过 0.3 EV。

白平衡只从同一场婚礼中学习，因为通用规则没有帮助。学习 50 张后，平均误差比 As Shot 降低 28%。如果某种光线你从未校正过，照片会保持 As Shot。

## 已测试的内容

| | |
|---|---|
| 预测 | 8 场婚礼的 1,659 张成片，来自一位摄影师和尼康相机。你的风格和相机可能得到不同结果。 |
| Windows 引擎 | 用真实 DNG 文件运行了 Learn 和 Apply，首次约每张 0.3 秒 |
| 菜单、对话框、Undo | 使用模拟的 Lightroom 进行了自动测试。**尚未在真实的 Lightroom Classic 中运行。** |
| Mac | 未测试。需要 Python，并从源代码安装。 |

## 注意事项

- 只更改 Exposure、Temperature 和 Tint，其他修图设置保持不变。
- 它不能代替你的眼睛：剪影等艺术照片需要自己检查。
- 跳过 JPEG，以及非拜耳传感器的 RAW，例如富士 X-Trans。
- 学习数据保存在 `%APPDATA%\WeddingAutoExposure`，更新插件不会删除。
- `engine.exe` 没有数字签名，Windows 可能显示警告。你可以在这里阅读代码，或自行构建。

## 从源代码安装

需要 Python 3.12 或更高版本。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## 参与贡献

请在 [issue](../../issues) 中告诉我你的相机、Lightroom 版本，以及 Learn 之后显示的两个 EV 数值。请不要发布客户照片。

## 许可证

[MIT](LICENSE)。部分思路来自 [Calotype](https://github.com/tobiashaas/Calotype)，详见 [NOTICE](NOTICE)。独立项目，与 Adobe 无关。
