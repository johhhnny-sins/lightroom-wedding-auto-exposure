<h1 align="center">Wedding Auto Exposure: Lightroom Classic에서 결혼식 사진의 노출과 화이트 밸런스 일괄 보정</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure: Lightroom Classic에서 결혼식 사진의 노출과 화이트 밸런스 일괄 보정" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

</div>

이미 보정한 결혼식 사진에서 **노출과 화이트 밸런스**를 배워 나머지 사진에 적용하는 무료 플러그인입니다. RAW와 DNG를 지원하고, 내 PC에서 실행되며, 아무것도 업로드하지 않습니다.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows%EC%9A%A9_%EB%8B%A4%EC%9A%B4%EB%A1%9C%EB%93%9C%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows용 다운로드(ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/%ED%8C%81_%EB%B3%B4%EB%82%B4%EA%B8%B0-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **이번 결혼식에서 학습**: 보정한 사진 10~50장이면 충분합니다
- **비공개**: 학습할 때도 아무것도 업로드하지 않습니다
- **무료, 자체 되돌리기 포함**: 명령줄에서 XMP 파일에도 쓸 수 있습니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 먼저 사진 몇 장으로 시험해 보세요. 모든 변경은 되돌릴 수 있습니다.

![데모: Wedding Auto Exposure](images/demo.gif)

## 작동 방식

![1. Edit 2. Learn 3. Apply](images/steps.png)

## 요구 사항 및 의존성

| 항목 | 필수 여부 | 설명 |
|---|---|---|
| Windows 10 또는 11(64비트) | 필수 | Windows 11에서 테스트 |
| Lightroom Classic | 플러그인을 쓸 때 | 제작자는 12.3 버전에서 사용합니다. 클라우드 버전 Lightroom에서는 작동하지 않습니다. |
| RAW(베이어 센서) 또는 DNG 사진 | 필수 | 직접 보정한 사진이 최소 10장, 가능하면 50장 |
| RAW 옆의 XMP 파일 | `wae.exe`를 쓸 때만 | Lightroom에서 **Ctrl+S**로 저장 |
| 인터넷 연결 | 내려받을 때만 | 아무것도 업로드하지 않습니다 |
| Python 3.12 이상, `rawpy`, `numpy`, `ExifRead` | 소스에서 설치할 때만 | `build.ps1`이 `requirements.txt`의 라이브러리와 빌드 및 테스트용 PyInstaller, `lupa`를 설치합니다 |

ZIP에 필요한 것이 모두 들어 있어 Python을 설치하지 않아도 됩니다.

## 설치

1. ZIP을 내려받아 옮기지 않을 폴더(예: `Documents`)에 압축을 풉니다.
2. Lightroom Classic에서 **File → Plug-in Manager → Add**를 열고 `WeddingAutoExposure.lrplugin` 폴더를 선택합니다.
3. 메뉴는 영어입니다. 대화 상자는 영어와 루마니아어를 지원합니다.

## 사용법

1. 준비, 예식, 야외, 식사, 댄스 등 하루의 모든 장면에서 **약 50장**을 보정합니다. 최소 10장이 필요합니다.
2. 보정한 사진을 선택하고 **Library → Plug-in Extras → Learn from this wedding**을 실행합니다. 보여 주지 않은 사진에서의 오차를 알려 줍니다.
3. 결혼식 전체를 선택하고 **Apply exposure and white balance**를 실행합니다. 직접 보정한 사진은 건너뜁니다.
4. 결과를 확인하고 마음에 들지 않는 사진을 고친 뒤 Learn과 Apply를 다시 실행하면 더 가까워집니다.
5. 마음에 들지 않으면 **Undo on selected photos**로 이전 값을 되돌립니다. 첫 변경 전에 사진마다 스냅샷도 저장됩니다.

## 플러그인 없이: 명령줄과 XMP

ZIP에는 `wae.exe`도 들어 있습니다. RAW 옆의 `.xmp` 파일에서 보정 값을 읽고 새 값을 그 파일에 씁니다. RAW 파일은 절대 바꾸지 않습니다.

1. Lightroom에서 보정한 사진에 색상 레이블(예: Red)을 지정합니다. 결혼식 전체를 선택하고 **Ctrl+S**를 눌러 XMP 파일을 저장합니다.
2. `WeddingAutoExposure.lrplugin\engine` 폴더에서 PowerShell을 열고 실행합니다.

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. Lightroom에서 사진을 선택하고 **Metadata → Read Metadata from Files**를 실행합니다.

- `--label`은 사용 중인 Lightroom의 레이블 글자와 같아야 합니다. 생략하면 노출이나 화이트 밸런스를 바꾼 모든 사진에서 배웁니다.
- DNG는 설정이 파일 안에 저장되므로 건너뜁니다. 플러그인을 사용하세요.
- Apply 전에 XMP를 저장하세요. XMP가 없는 사진에는 이 값만 담긴 새 파일이 생기며, 이를 읽으면 카탈로그의 다른 설정이 바뀔 수 있습니다.

## Claude Code, Codex 등 AI CLI와 함께 사용하기

[`AGENTS.md`](AGENTS.md)(영문)에는 AI 에이전트가 `wae`를 안전하게 사용하는 방법이 적혀 있습니다. Codex는 이 파일을 자동으로 읽고, Claude Code는 `CLAUDE.md`를 통해 읽습니다. 다른 도구에서는 먼저 `AGENTS.md`를 읽으라고 요청하세요.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

해당 폴더에서 도구를 실행한 뒤 다음을 붙여 넣으세요.

> AGENTS.md를 읽어 줘. 결혼식 사진은 D:\Weddings\June 14에 있고, 내가 보정한 사진에는 Red 레이블이 붙어 있어. 그 사진들로 학습한 다음 먼저 모의 실행 결과를 보여 주고, 무엇이든 쓰기 전에 나에게 물어봐.

## 결과

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

50장을 학습했을 때 평균 노출 오차가 **0.65 EV에서 0.29 EV**로 줄었고, 사진의 64%가 최종 보정과 0.3 EV 이내였습니다.

일반 규칙은 도움이 되지 않아 화이트 밸런스는 같은 결혼식에서만 배웁니다. 50장을 학습하면 평균 오차가 As Shot보다 28% 줄었습니다. 보정한 적 없는 조명의 사진은 As Shot으로 남습니다.

## 결혼식과 세례식을 위해 만들었습니다

정교회와 가톨릭 예식, 어두운 성당, 창가 빛, 야외, 식사와 댄스 플로어까지. 스피드라이트가 없어도, 하나여도, 여러 개여도 됩니다. 조명마다 사진 몇 장을 보여 주면 그에 맞춥니다.

| 조명 | 사진 수 | 보정 전 | 50장 학습 후 |
|---|--:|--:|--:|
| 스피드라이트 사용 | 960 | 0.77 | **0.27** |
| 스피드라이트 없음 | 699 | 0.50 | **0.30** |
| 세례식 × 2 | 340 | 0.95 | **0.29** |

평균 노출 오차(EV). 카메라는 플래시가 터졌는지만 기록하고 개수는 기록하지 않습니다.

## Aftershoot와 비교

여러 결혼식에서 Aftershoot와 이 플러그인의 이전 버전을 시험했습니다. 노출과 화이트 밸런스는 **제 도구가 더 믿을 만하다고 느꼈습니다**. 지금 보정하는 결혼식의 빛을 배우기 때문입니다. 사진가로서의 제 경험이며 독립적인 평가는 아닙니다.

|  | 이 플러그인 | Aftershoot Edit |
|---|---|---|
| **가격** | 무료, 코드 공개 | 월 30달러부터 |
| **스타일 학습에 필요한 사진** | 현재 결혼식의 10장, 가능하면 50장 | Professional 프로필은 2,500~5,000장, Instant는 필요 없음 |
| **조정 항목** | 노출, 색온도, 색조 | 전체 보정과 자르기, 수평 맞춤, 마스크 |
| **셀렉과 리터칭** | 없음 | 있음(다른 요금제) |
| **지원 대상** | Lightroom Classic 또는 XMP 파일 | Lightroom, Capture One 등 |
| **운영체제** | Windows, Mac은 테스트 안 함 | Windows와 Mac |
| **사진이 내 컴퓨터에 남음** | 예 | 보정할 때는 예. Professional 프로필은 온라인에서 만듭니다 |

셀렉, 리터칭, 전체 보정을 한 앱에서 하려면 Aftershoot를 선택하세요. Aftershoot 정보는 공식 [요금](https://aftershoot.com/pricing/) 및 [도움말](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile) 페이지에서 2026년 12월 27일에 확인했습니다.

## 사진 1,000장 비용

| 도구 | 가격 |
|---|---|
| **이 플러그인** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | $50, 처음 1,000장은 무료 |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | 월 $30부터 |

2026년 12월 30일에 확인했습니다. Imagen은 사용한 만큼 내며 장당 $0.05입니다. 월 최소 요금 $7는 크레딧으로 적립됩니다. Imagen과 Aftershoot는 전체 보정을 하고, 이 플러그인은 노출과 화이트 밸런스만 맞춥니다.

## 테스트 현황

| | |
|---|---|
| 예측 | 결혼식 8건의 보정 사진 1,659장, 사진가 1명, 니콘 카메라. 스타일과 카메라에 따라 결과가 다를 수 있습니다. |
| Windows 엔진 | 실제 DNG 파일로 Learn과 Apply 실행, 처음에는 장당 약 0.3초 |
| 메뉴, 대화 상자, Undo | 모의 Lightroom으로 자동 테스트. Learn, Apply, Undo는 제작자가 실제 Lightroom Classic에서도 테스트했습니다. |
| 명령줄 | XMP가 있는 실제 NEF 62장으로 Learn, Apply, Undo 실행. **결과를 Lightroom에서 다시 읽는 것은 아직 테스트하지 않았습니다.** |
| Mac | 테스트하지 않음. Python과 소스 설치가 필요합니다. |

## 알아 두기

- Exposure, Temperature, Tint만 바꿉니다. 나머지 보정은 그대로입니다.
- 눈을 대신하지는 않습니다. 실루엣 같은 예술 사진은 직접 확인하세요.
- JPEG와 후지필름 X-Trans처럼 베이어 방식이 아닌 센서의 RAW는 건너뜁니다.
- 학습 내용은 `%APPDATA%\WeddingAutoExposure`에 저장되며 플러그인을 업데이트해도 지워지지 않습니다.
- `engine.exe`는 서명되지 않아 Windows 경고가 나타날 수 있습니다. 여기서 코드를 읽거나 직접 빌드할 수 있습니다.

## 자주 묻는 질문

**사진이 업로드되나요?** 아니요. 모든 작업은 내 PC에서 이루어집니다.

**RAW 파일이 바뀌나요?** 아니요. 플러그인은 Lightroom 카탈로그의 설정만 바꾸고, `wae.exe`는 `.xmp` 파일만 씁니다.

**Lightroom의 자동 버튼과 무엇이 다른가요?** 자동 버튼은 이 결혼식을 어떻게 보정했는지 알지 못합니다. 이 플러그인은 이미 보정한 사진에서 배웁니다.

**클라우드 버전 Lightroom이나 휴대전화에서도 되나요?** 아니요. Lightroom Classic에서만 됩니다.

**“Only 4 edited photos found, at least 10 are needed”라고 나옵니다.** Lightroom에서 보정한 사진을 선택하고 **Ctrl+S**를 누른 뒤 `learn`을 다시 실행하세요. `--label`을 썼다면 레이블 글자와 같은지 확인하세요.

**되돌릴 수 있나요?** 네. **Undo on selected photos**나 `wae.exe undo`로 되돌릴 수 있습니다.

## 소스에서 설치

Python 3.12 이상이 필요합니다.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ko.md): Android 휴대폰 사진을 USB로 PC에 복사하고 검증
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

카메라, Lightroom 버전, Learn 뒤에 표시되는 두 EV 값을 [issue](../../issues)로 알려 주세요. 고객 사진은 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 본인의 유료 사진·영상 작업을 포함해 무료로 사용할 수 있습니다. 판매, 서비스 제공 또는 상용 제품에 포함하려면 먼저 [issue](../../issues)로 문의해 주세요. 일부 아이디어는 [Calotype](https://github.com/tobiashaas/Calotype)에서 얻었습니다([NOTICE](NOTICE)). Adobe와 관련 없는 독립 프로젝트입니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
