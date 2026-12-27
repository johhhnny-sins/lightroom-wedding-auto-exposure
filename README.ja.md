<h1 align="center">Wedding Auto Exposure（Lightroom Classic 用）</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure（Lightroom Classic 用）" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

編集済みの結婚式の写真から**露出とホワイトバランス**を学び、残りの写真に適用する無料プラグインです。RAW と DNG に対応し、お使いの PC 上で動作します。写真はアップロードしません。

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows_%E7%89%88%E3%82%92%E3%83%80%E3%82%A6%E3%83%B3%E3%83%AD%E3%83%BC%E3%83%89%EF%BC%88ZIP%EF%BC%89-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 版をダウンロード（ZIP）" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%82%92%E3%81%8A%E3%81%94%E3%82%8B-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="コーヒーをおごる" height="46"></a>
</p>

> [!NOTE]
> **初期バージョン（0.1）です。** まず数枚で試してください。変更はすべて元に戻せます。

## 仕組み

![1. Edit 2. Learn 3. Apply](images/steps.svg)

## インストール

1. ZIP をダウンロードし、今後移動しないフォルダー（例：`Documents`）に展開します。
2. Lightroom Classic で **File → Plug-in Manager → Add** を開き、`WeddingAutoExposure.lrplugin` フォルダーを選びます。
3. メニューは英語です。ダイアログは英語とルーマニア語に対応しています。

## 使い方

1. 支度、挙式、屋外、披露宴、ダンスなど、一日の各場面から **約 50 枚**を編集します。最低 10 枚必要です。
2. それらを選択し、**Library → Plug-in Extras → Learn from this wedding** を実行します。見せていない写真での誤差が表示されます。
3. 結婚式の全写真を選択し、**Apply exposure and white balance** を実行します。自分で編集した写真はスキップされます。
4. 結果を確認し、気になる写真を直してから Learn と Apply を繰り返すと、さらに近づきます。
5. 気に入らない場合は **Undo on selected photos** で以前の値に戻せます。最初の変更前にスナップショットも保存されます。

## 結果

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

50 枚を学習すると、露出の平均誤差は **0.65 EV から 0.29 EV** に下がり、64% の写真が最終編集との差 0.3 EV 以内に収まりました。

一般的なルールは効果がなかったため、ホワイトバランスは同じ結婚式の写真だけから学びます。50 枚の学習で、平均誤差は As Shot より 28% 減りました。補正したことのない光の写真は As Shot のままです。

## テスト状況

| | |
|---|---|
| 予測 | 結婚式 8 件、編集済み 1,659 枚、フォトグラファー 1 名、ニコン機。スタイルやカメラによって結果は変わります。 |
| Windows エンジン | 実際の DNG で Learn と Apply を実行。初回は 1 枚あたり約 0.3 秒 |
| メニュー、ダイアログ、Undo | 模擬 Lightroom での自動テスト。**実際の Lightroom Classic ではまだ実行していません。** |
| Mac | 未テスト。Python とソースからのインストールが必要です。 |

## 知っておきたいこと

- 変更するのは Exposure、Temperature、Tint だけです。ほかの編集内容は残ります。
- 最終判断はご自身の目で行ってください。シルエットなどの作品的な写真は確認が必要です。
- JPEG と、富士フイルム X-Trans などベイヤー配列以外の RAW はスキップされます。
- 学習内容は `%APPDATA%\WeddingAutoExposure` に保存され、プラグインを更新しても消えません。
- `engine.exe` は署名されていないため、Windows の警告が出ることがあります。コードはここで確認でき、自分でビルドすることもできます。

## ソースからインストール

Python 3.12 以降が必要です。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## 協力する

カメラ、Lightroom のバージョン、Learn の後に表示される 2 つの EV 値を [issue](../../issues) で教えてください。お客様の写真は投稿しないでください。

## ライセンス

[MIT](LICENSE)。一部のアイデアは [Calotype](https://github.com/tobiashaas/Calotype) を参考にしています（[NOTICE](NOTICE)）。Adobe とは無関係の独立したプロジェクトです。
