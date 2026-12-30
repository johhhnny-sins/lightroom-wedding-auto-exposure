<h1 align="center">Wedding Auto Exposure：Lightroom Classic で結婚式写真の露出とホワイトバランスを一括補正</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure：Lightroom Classic で結婚式写真の露出とホワイトバランスを一括補正" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

編集済みの結婚式の写真から**露出とホワイトバランス**を学び、残りの写真に適用する無料プラグインです。RAW と DNG に対応し、お使いの PC 上で動作します。写真はアップロードしません。

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows_%E7%89%88%E3%82%92%E3%83%80%E3%82%A6%E3%83%B3%E3%83%AD%E3%83%BC%E3%83%89%EF%BC%88ZIP%EF%BC%89-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 版をダウンロード（ZIP）" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%E3%83%81%E3%83%83%E3%83%97%E3%82%92%E9%80%81%E3%82%8B-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **その結婚式から学習**：編集済みの写真 10～50 枚で足ります
- **プライバシー重視**：学習時も含め、何もアップロードしません
- **無料で、独自の取り消し機能付き**：コマンドラインから XMP ファイルにも使えます

> [!NOTE]
> **初期バージョン（0.1）です。** まず数枚で試してください。変更はすべて元に戻せます。

![デモ: Wedding Auto Exposure](images/demo.gif)

## 仕組み

![1. Edit 2. Learn 3. Apply](images/steps.png)

## 動作環境と必要なもの

| 項目 | 必須 | 説明 |
|---|---|---|
| Windows 10 または 11（64 ビット） | 必須 | Windows 11 で動作確認済み |
| Lightroom Classic | プラグインを使う場合 | 作者はバージョン 12.3 で使用。クラウド版の Lightroom では動きません。 |
| RAW（ベイヤーセンサー）または DNG の写真 | 必須 | 編集済みの写真が最低 10 枚、できれば 50 枚 |
| RAW と同じ場所にある XMP ファイル | `wae.exe` を使う場合のみ | Lightroom で **Ctrl+S** を押して保存します |
| インターネット接続 | ダウンロード時のみ | 写真などのアップロードは一切ありません |
| Python 3.12 以降、`rawpy`、`numpy`、`ExifRead` | ソースから使う場合のみ | `build.ps1` が `requirements.txt` のライブラリと、ビルドとテスト用の PyInstaller、`lupa` をインストールします |

ZIP には必要なものがすべて入っているので、Python のインストールは不要です。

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

## プラグインなしで使う：コマンドラインと XMP

ZIP には `wae.exe` も入っています。RAW の横にある `.xmp` ファイルから編集内容を読み取り、新しい値をそこに書き込みます。RAW ファイルは決して変更しません。

1. Lightroom で編集済みの写真にカラーラベル（例：Red）を付けます。結婚式の全写真を選択し、**Ctrl+S** で XMP ファイルを保存します。
2. `WeddingAutoExposure.lrplugin\engine` フォルダーで PowerShell を開き、次を実行します。

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. Lightroom で写真を選択し、**Metadata → Read Metadata from Files** を実行します。

- `--label` はお使いの Lightroom のラベル名と一致させてください。省略すると、露出かホワイトバランスを変更したすべての写真から学習します。
- DNG は設定がファイル内に保存されるため、スキップされます。プラグインをお使いください。
- Apply の前に XMP を保存してください。XMP のない写真にはこれらの値だけの新しいファイルが作られ、読み込むとカタログのほかの設定が置き換わることがあります。

## Claude Code、Codex などの AI CLI で使う

[`AGENTS.md`](AGENTS.md)（英語）に、AI エージェントが `wae` を安全に使うための手順をまとめています。Codex は自動で読み込み、Claude Code は `CLAUDE.md` 経由で読み込みます。ほかのツールでは、最初に `AGENTS.md` を読むよう指示してください。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

このフォルダーでツールを起動し、次の文を貼り付けます。

> AGENTS.md を読んでください。結婚式の写真は D:\Weddings\June 14 にあり、編集済みの写真には Red ラベルを付けています。その写真から学習し、まずドライランの結果を見せてください。書き込む前に必ず確認してください。

## 結果

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

50 枚を学習すると、露出の平均誤差は **0.65 EV から 0.29 EV** に下がり、64% の写真が最終編集との差 0.3 EV 以内に収まりました。

一般的なルールは効果がなかったため、ホワイトバランスは同じ結婚式の写真だけから学びます。50 枚の学習で、平均誤差は As Shot より 28% 減りました。補正したことのない光の写真は As Shot のままです。

## 結婚式と洗礼式のために

正教会とカトリックの式、暗い教会、窓からの光、屋外、披露宴、ダンスフロア。ストロボなし、1 灯、多灯のいずれも対象です。それぞれの光の写真を数枚見せれば、それに合わせます。

| 光 | 枚数 | 未調整 | 50 枚学習後 |
|---|--:|--:|--:|
| ストロボあり | 960 | 0.77 | **0.27** |
| ストロボなし | 699 | 0.50 | **0.30** |
| 洗礼式 × 2 | 340 | 0.95 | **0.29** |

露出の平均誤差（EV）。カメラが記録するのはストロボの発光の有無だけで、灯数は記録されません。

## Aftershoot との比較

複数の結婚式で Aftershoot とこのプラグインの以前のバージョンを試しました。露出とホワイトバランスでは、編集中の結婚式の光を学ぶ**自分のツールのほうが信頼できると感じました**。これは一人のフォトグラファーとしての経験で、第三者による検証ではありません。

|  | このプラグイン | Aftershoot Edit |
|---|---|---|
| **価格** | 無料、コード公開 | 月額 30 ドルから |
| **スタイルの学習に必要な枚数** | その結婚式の 10 枚、できれば 50 枚 | Professional プロファイルは 2,500～5,000 枚、Instant は不要 |
| **調整する項目** | 露出、色温度、色かぶり | 編集全体に加え、切り抜き、傾き補正、マスク |
| **セレクトとレタッチ** | なし | あり（別プラン） |
| **対応** | Lightroom Classic または XMP ファイル | Lightroom、Capture One など |
| **OS** | Windows（Mac は未テスト） | Windows と Mac |
| **写真は自分のパソコンに残る** | はい | 編集時ははい。Professional プロファイルはオンラインで作成 |

セレクト、レタッチ、編集全体を 1 つのアプリで済ませたい場合は Aftershoot が向いています。Aftershoot の情報は公式の[料金](https://aftershoot.com/pricing/)と[ヘルプ](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile)のページによるもので、2026 年 12 月 27 日に確認しました。

## 写真 1,000 枚の費用

| ツール | 価格 |
|---|---|
| **このプラグイン** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | $50（最初の 1,000 枚は無料） |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | 月額 $30 から |

2026 年 12 月 30 日に確認。Imagen は従量課金で 1 枚 $0.05 です。月額最低料金 $7 はクレジットに加算されます。Imagen と Aftershoot は編集全体を行いますが、このプラグインが調整するのは露出とホワイトバランスだけです。

## テスト状況

| | |
|---|---|
| 予測 | 結婚式 8 件、編集済み 1,659 枚、フォトグラファー 1 名、ニコン機。スタイルやカメラによって結果は変わります。 |
| Windows エンジン | 実際の DNG で Learn と Apply を実行。初回は 1 枚あたり約 0.3 秒 |
| メニュー、ダイアログ、Undo | 模擬 Lightroom での自動テスト。Learn、Apply、Undo は作者が実際の Lightroom Classic でもテスト済みです。 |
| コマンドライン | XMP 付きの実際の NEF 62 枚で Learn、Apply、Undo を実行。**結果を Lightroom で読み込むテストはまだです。** |
| Mac | 未テスト。Python とソースからのインストールが必要です。 |

## 知っておきたいこと

- 変更するのは Exposure、Temperature、Tint だけです。ほかの編集内容は残ります。
- 最終判断はご自身の目で行ってください。シルエットなどの作品的な写真は確認が必要です。
- JPEG と、富士フイルム X-Trans などベイヤー配列以外の RAW はスキップされます。
- 学習内容は `%APPDATA%\WeddingAutoExposure` に保存され、プラグインを更新しても消えません。
- `engine.exe` は署名されていないため、Windows の警告が出ることがあります。コードはここで確認でき、自分でビルドすることもできます。

## よくある質問

**写真はアップロードされますか？** いいえ。すべてお使いの PC 上で処理されます。

**RAW ファイルは変更されますか？** いいえ。プラグインが変えるのは Lightroom カタログ内の設定だけで、`wae.exe` が書き込むのも `.xmp` ファイルだけです。

**Lightroom の「自動」ボタンとの違いは？** 「自動」は、この結婚式をあなたがどう編集したかを知りません。このプラグインは、補正済みの写真から学習します。

**クラウド版の Lightroom やスマートフォンでも使えますか？** いいえ。Lightroom Classic 専用です。

**「Only 4 edited photos found, at least 10 are needed」と表示されます。** Lightroom で編集済みの写真を選び、**Ctrl+S** を押してから、もう一度 `learn` を実行してください。`--label` を付けた場合は、ラベル名と一致しているか確認してください。

**元に戻せますか？** はい。**Undo on selected photos** または `wae.exe undo` で戻せます。

## ソースからインストール

Python 3.12 以降が必要です。

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

カメラ、Lightroom のバージョン、Learn の後に表示される 2 つの EV 値を [issue](../../issues) で教えてください。お客様の写真は投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。無料です。ご自身の有償の写真・動画撮影の仕事にも使えます。販売、サービスとしての提供、商用製品への組み込みは、事前に [issue](../../issues) でご連絡ください。一部のアイデアは [Calotype](https://github.com/tobiashaas/Calotype) を参考にしています（[NOTICE](NOTICE)）。Adobe とは無関係の独立したプロジェクトです。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
