<h1 align="center">Wedding Auto Exposure (Lightroom Classic용)</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure (Lightroom Classic용)" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

</div>

이미 보정한 결혼식 사진에서 **노출과 화이트 밸런스**를 배워 나머지 사진에 적용하는 무료 플러그인입니다. RAW와 DNG를 지원하고, 내 PC에서 실행되며, 아무것도 업로드하지 않습니다.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Windows%EC%9A%A9_%EB%8B%A4%EC%9A%B4%EB%A1%9C%EB%93%9C%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Windows용 다운로드(ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/%EC%BB%A4%ED%94%BC_%ED%95%9C_%EC%9E%94_%EC%82%AC%EC%A3%BC%EA%B8%B0-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="커피 한 잔 사주기" height="46"></a>
</p>

> [!NOTE]
> **초기 버전(0.1)입니다.** 먼저 사진 몇 장으로 시험해 보세요. 모든 변경은 되돌릴 수 있습니다.

## 작동 방식

![1. Edit 2. Learn 3. Apply](images/steps.svg)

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

## 결과

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

50장을 학습했을 때 평균 노출 오차가 **0.65 EV에서 0.29 EV**로 줄었고, 사진의 64%가 최종 보정과 0.3 EV 이내였습니다.

일반 규칙은 도움이 되지 않아 화이트 밸런스는 같은 결혼식에서만 배웁니다. 50장을 학습하면 평균 오차가 As Shot보다 28% 줄었습니다. 보정한 적 없는 조명의 사진은 As Shot으로 남습니다.

## 테스트 현황

| | |
|---|---|
| 예측 | 결혼식 8건의 보정 사진 1,659장, 사진가 1명, 니콘 카메라. 스타일과 카메라에 따라 결과가 다를 수 있습니다. |
| Windows 엔진 | 실제 DNG 파일로 Learn과 Apply 실행, 처음에는 장당 약 0.3초 |
| 메뉴, 대화 상자, Undo | 모의 Lightroom으로 자동 테스트. **실제 Lightroom Classic에서는 아직 실행하지 않았습니다.** |
| Mac | 테스트하지 않음. Python과 소스 설치가 필요합니다. |

## 알아 두기

- Exposure, Temperature, Tint만 바꿉니다. 나머지 보정은 그대로입니다.
- 눈을 대신하지는 않습니다. 실루엣 같은 예술 사진은 직접 확인하세요.
- JPEG와 후지필름 X-Trans처럼 베이어 방식이 아닌 센서의 RAW는 건너뜁니다.
- 학습 내용은 `%APPDATA%\WeddingAutoExposure`에 저장되며 플러그인을 업데이트해도 지워지지 않습니다.
- `engine.exe`는 서명되지 않아 Windows 경고가 나타날 수 있습니다. 여기서 코드를 읽거나 직접 빌드할 수 있습니다.

## 소스에서 설치

Python 3.12 이상이 필요합니다.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## 기여하기

카메라, Lightroom 버전, Learn 뒤에 표시되는 두 EV 값을 [issue](../../issues)로 알려 주세요. 고객 사진은 올리지 마세요.

## 라이선스

[MIT](LICENSE). 일부 아이디어는 [Calotype](https://github.com/tobiashaas/Calotype)에서 얻었습니다([NOTICE](NOTICE)). Adobe와 관련 없는 독립 프로젝트입니다.
