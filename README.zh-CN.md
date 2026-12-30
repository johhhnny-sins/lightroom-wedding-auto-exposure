<h1 align="center">Wedding Auto Exposure：在 Lightroom Classic 中批量调整婚礼照片的曝光和白平衡</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure：在 Lightroom Classic 中批量调整婚礼照片的曝光和白平衡" width="100%"></p>

<div align="center">

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

免费插件：从你已经修好的婚礼照片中学习**曝光和白平衡**，再应用到其余照片。支持 RAW 和 DNG，在你自己的电脑上运行，不上传任何内容。

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD_Windows_%E7%89%88%EF%BC%88ZIP%EF%BC%89-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="下载 Windows 版（ZIP）" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%E6%89%93%E8%B5%8F%E6%94%AF%E6%8C%81-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **从这场婚礼中学习**：10 到 50 张修好的照片就够了
- **保护隐私**：不会上传任何内容，学习时也不会
- **免费，自带撤销功能**：也可通过命令行处理 XMP 文件

> [!NOTE]
> **早期版本（0.1）。** 请先用少量照片试用。所有更改都可以撤销。

![演示: Wedding Auto Exposure](images/demo.gif)

## 工作原理

![1. Edit 2. Learn 3. Apply](images/steps.png)

## 环境要求与依赖

| 项目 | 是否必需 | 说明 |
|---|---|---|
| Windows 10 或 11（64 位） | 必需 | 已在 Windows 11 上测试 |
| Lightroom Classic | 使用插件时需要 | 作者使用的是 12.3 版。云端版 Lightroom 无法运行。 |
| RAW（拜耳传感器）或 DNG 照片 | 必需 | 其中至少 10 张已由你修好，最好有 50 张 |
| RAW 旁边的 XMP 文件 | 仅 `wae.exe` 需要 | 在 Lightroom 中按 **Ctrl+S** 保存 |
| 网络连接 | 仅下载时需要 | 不会上传任何内容 |
| Python 3.12 或更高版本、`rawpy`、`numpy`、`ExifRead` | 仅从源代码安装时需要 | `build.ps1` 会安装 `requirements.txt` 中的库，以及打包和测试用的 PyInstaller 和 `lupa` |

ZIP 已包含运行所需的一切，无需安装 Python。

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

## 不装插件：命令行和 XMP

ZIP 中还有 `wae.exe`。它从 RAW 旁边的 `.xmp` 文件读取你的修图数据，并把新数值写回那里。RAW 文件永远不会被修改。

1. 在 Lightroom 中给修好的照片加上颜色标签，例如 Red。选中整场婚礼，按 **Ctrl+S** 保存 XMP 文件。
2. 在 `WeddingAutoExposure.lrplugin\engine` 文件夹中打开 PowerShell，运行：

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. 在 Lightroom 中选中照片，点击 **Metadata → Read Metadata from Files**。

- `--label` 必须与你的 Lightroom 中的标签文字一致。不加它时，会从所有改过曝光或白平衡的照片中学习。
- DNG 会被跳过，因为它的设置保存在文件内部。请对它们使用插件。
- 请在 Apply 之前保存 XMP。没有 XMP 的照片会得到一个只含这些数值的新文件，读取后可能替换目录中的其他设置。

## 搭配 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md)（英文）写明了 AI 代理如何安全地使用 `wae`。Codex 会自动读取，Claude Code 通过 `CLAUDE.md` 读取；使用其他工具时，请先让它阅读 `AGENTS.md`。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

在该文件夹中启动你的工具，然后粘贴：

> 请阅读 AGENTS.md。婚礼照片在 D:\Weddings\June 14，我修好的照片带有 Red 标签。请从这些照片中学习，先给我看模拟结果，写入任何内容之前先问我。

## 测试结果

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

学习 50 张照片后，平均曝光误差从 **0.65 EV 降到 0.29 EV**，64% 的照片与最终修图相差不超过 0.3 EV。

白平衡只从同一场婚礼中学习，因为通用规则没有帮助。学习 50 张后，平均误差比 As Shot 降低 28%。如果某种光线你从未校正过，照片会保持 As Shot。

## 为婚礼和洗礼而做

东正教和天主教仪式、昏暗的教堂、窗光、户外、晚宴和舞池，不用闪光灯、用一支或多支都可以。每种光线给它看几张，它就会照着处理。

| 光线 | 照片数 | 未调整 | 学习 50 张后 |
|---|--:|--:|--:|
| 使用闪光灯 | 960 | 0.77 | **0.27** |
| 不用闪光灯 | 699 | 0.50 | **0.30** |
| 洗礼 × 2 | 340 | 0.95 | **0.29** |

平均曝光误差，单位 EV。相机只记录闪光灯是否触发，不记录数量。

## 与 Aftershoot 比较

我在多场婚礼上测试过 Aftershoot 和本插件的早期版本。在曝光和白平衡方面，**我觉得自己的更可靠**，因为它学习的是你正在修的这场婚礼的光线。这是我作为摄影师的经验，并非独立评测。

|  | 本插件 | Aftershoot Edit |
|---|---|---|
| **价格** | 免费、代码公开 | 每月 30 美元起 |
| **学习你的风格所需照片** | 当前婚礼的 10 张，最好 50 张 | Professional 配置需要 2,500 到 5,000 张；Instant 配置不需要 |
| **调整内容** | 曝光、色温、色调 | 完整修图，以及裁剪、拉直和蒙版 |
| **选片和人像修饰** | 无 | 有，属于其他套餐 |
| **适用于** | Lightroom Classic 或 XMP 文件 | Lightroom、Capture One 等 |
| **系统** | Windows；Mac 未测试 | Windows 和 Mac |
| **照片保留在你的电脑上** | 是 | 修图时是；Professional 配置需联网创建 |

如果你想在一个应用里完成选片、修饰或整套修图，请选择 Aftershoot。其信息来自官方[价格](https://aftershoot.com/pricing/)和[帮助](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile)页面，查阅于 2026 年 12 月 27 日。

## 1,000 张照片的费用

| 工具 | 价格 |
|---|---|
| **本插件** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | $50；前 1,000 次修图免费 |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | 每月 $30 起 |

核对日期：2026 年 12 月 30 日。Imagen 按量付费，每张 $0.05；每月最低 $7 会计入你的余额。Imagen 和 Aftershoot 会完成整套修图；本插件只调整曝光和白平衡。

## 已测试的内容

| | |
|---|---|
| 预测 | 8 场婚礼的 1,659 张成片，来自一位摄影师和尼康相机。你的风格和相机可能得到不同结果。 |
| Windows 引擎 | 用真实 DNG 文件运行了 Learn 和 Apply，首次约每张 0.3 秒 |
| 菜单、对话框、Undo | 使用模拟的 Lightroom 进行了自动测试。作者也已在真实的 Lightroom Classic 中测试了 Learn、Apply 和 Undo。 |
| 命令行 | 在 62 个带 XMP 的真实 NEF 文件上运行了 Learn、Apply 和 Undo。**尚未测试在 Lightroom 中读回结果。** |
| Mac | 未测试。需要 Python，并从源代码安装。 |

## 注意事项

- 只更改 Exposure、Temperature 和 Tint，其他修图设置保持不变。
- 它不能代替你的眼睛：剪影等艺术照片需要自己检查。
- 跳过 JPEG，以及非拜耳传感器的 RAW，例如富士 X-Trans。
- 学习数据保存在 `%APPDATA%\WeddingAutoExposure`，更新插件不会删除。
- `engine.exe` 没有数字签名，Windows 可能显示警告。你可以在这里阅读代码，或自行构建。

## 常见问题

**会上传我的照片吗？** 不会，全部在你的电脑上运行。

**会修改 RAW 文件吗？** 不会。插件只更改 Lightroom 目录中的设置，`wae.exe` 只写入 `.xmp` 文件。

**和 Lightroom 自带的“自动”按钮有什么区别？** “自动”不知道你是怎么修这场婚礼的，而本插件会从你已经修好的照片中学习。

**云端版 Lightroom 或手机上能用吗？** 不能，只支持 Lightroom Classic。

**提示“Only 4 edited photos found, at least 10 are needed”怎么办？** 在 Lightroom 中选中修好的照片，按 **Ctrl+S**，再运行一次 `learn`。如果用了 `--label`，请确认它与你的标签文字一致。

**可以还原吗？** 可以，使用 **Undo on selected photos** 或 `wae.exe undo`。

## 从源代码安装

需要 Python 3.12 或更高版本。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请在 [issue](../../issues) 中告诉我你的相机、Lightroom 版本，以及 Learn 之后显示的两个 EV 数值。请不要发布客户照片。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。免费使用，包括用于你自己的付费摄影和摄像工作。如需出售、作为服务提供或集成到商业产品中，请先通过 [issue](../../issues) 联系。部分思路来自 [Calotype](https://github.com/tobiashaas/Calotype)，详见 [NOTICE](NOTICE)。独立项目，与 Adobe 无关。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
