# 수식에서 그림으로 · Manim Video

유튜브용 영상은 검은 배경에 흰 윤곽으로 핵심 현상부터 보여 준다. 인물의 기여를 소개할 때는 정지 초상을 곁들이고, 잔잔한 클래식 반주는 해설 아래로 낮춘다. 아래 예시는 충돌 한 번에서 모의 사건 18,000개의 방향 분포로, 다시 그 결과를 설명하는 파인만 도표로 이어진다.

![왼쪽부터 산란각, 같은 입체각으로 나눈 도수분포, 리처드 파인만의 정지 초상과 도표](docs/abstract.jpg)

[디자인 원칙](docs/design.md) · [유튜브 오프닝과 사진 출처](docs/opening.md) · [배경음 믹싱](tools/mix_score.py) · [PDF 영상 제작](docs/pdf-to-animation.md)

## Manim 예제

원 위의 높이를 그래프에 옮긴 다음, 나선의 시점을 돌려 같은 사인파를 다시 찾는다.

![왼쪽은 단위원과 사인 그래프의 높이를 잇는 점선, 오른쪽은 같은 두 점을 표시한 나선의 사선 시점](docs/preview.jpg)

| 만들고 싶은 장면 | 시작할 곳 |
|---|---|
| PDF 논문에서 근거를 찾고 영어·한국어 설명 영상 만들기 | [PDF → Manim · AI 작업 순서](docs/pdf-to-animation.md) · [페이지 검색 도구](tools/pdf_index.py) |
| 수식의 각 단계와 물리적 의미를 설명하기 | [수식·그래프·과학 시각화 원칙](docs/direction.md) |
| 확대, 복귀, 사선도와 평면 투영을 결정하기 | [카메라 각도 표와 코드](docs/camera.md) |
| 주제를 시간 순서와 화면 구성으로 나누기 | [샷 설계표와 예제 타임라인](docs/shot-plan.md) |
| 새 장면에 프로젝트 규칙 적용하기 | [AGENTS.md](AGENTS.md) · [공통 스타일](style.py) |
| 연구 근거와 API 확인하기 | [문헌 및 공식 문서](docs/sources.md) |

## GitHub에서 시작하기

저장소의 **Code → Codespaces**에서 새 개발 환경을 만든다. 또는 VS Code에서 **Dev Containers: Reopen in Container**를 실행한다. [개발 컨테이너](.devcontainer/devcontainer.json)가 Python 3.12, Cairo, Pango, 한글 글꼴, FFmpeg 및 LaTeX 도구를 준비한다. 생성 후 `.venv`에 [의존성](requirements.txt)을 설치하고 단위 테스트를 실행한다. 기존 환경을 쓴다면 컨테이너를 다시 빌드해야 새 설정이 반영된다.

설치가 끝나면 저장소 최상위 터미널에서 다음 명령으로 두 예제를 미리 본다.

```bash
python -m manim -ql phase.py CircleToSine HelixViews
```

`media/videos/phase/480p15/`에 MP4 두 개가 생긴다. [phase.py](phase.py)의 `CircleToSine`은 2D 확대와 복귀, `HelixViews`는 3D 카메라 이동과 투영을 보여 준다. 두 예제에는 음성 없이 읽을 수 있는 한국어 설명이 들어 있다.

## 로컬 설치

[Manim Community 0.22.1](https://pypi.org/project/manim/0.22.1/)과 Typst 0.15.2를 사용한다. 아래 명령은 프로젝트 루트에서 실행한다.

### Windows · PowerShell

64비트 Python 3.12와 맑은 고딕 또는 Noto Sans KR을 준비한다. 가상환경을 활성화하지 않아도 아래 경로로 실행할 수 있다.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests
.\.venv\Scripts\python.exe -m manim -ql phase.py CircleToSine HelixViews
```

### Ubuntu 24.04 · Bash

```bash
sudo apt-get update
sudo apt-get install -y python3-venv python3-dev build-essential pkg-config \
  libcairo2-dev libpango1.0-dev fonts-noto-cjk ffmpeg
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s tests
python -m manim -ql phase.py CircleToSine HelixViews
```

다른 OS의 시스템 패키지는 [공식 설치 문서](https://docs.manim.community/en/stable/installation/uv.html)를 따른다. 한국어 글꼴은 [style.py](style.py)의 `korean_font()`에서 확인한다. 여러 OS에서 같은 구도가 필요하면 컨테이너의 Noto Sans CJK KR을 사용한다.

### 수식 엔진

- **기본 예제**는 `MathTypst`로 수식을 조판한다. 컴파일러가 Python 패키지에 들어 있어 별도 TeX 배포판 없이 실행할 수 있다.
- **LaTeX 원문**을 `MathTex`로 렌더할 때는 `latex`와 `dvisvgm`이 필요하다. 로컬 Windows에는 MiKTeX, Ubuntu에는 `sudo apt-get install texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm`을 사용할 수 있다. 설치 후 `python -m manim checkhealth`로 확인한다. 사용자 지정 패키지나 글꼴은 사용하는 수식에 맞춰 추가한다.

## PDF에서 필요한 페이지만 읽기

개발 컨테이너에 Poppler를 포함했다. 기존 Ubuntu 환경에서는 `sudo apt-get install poppler-utils`로 설치한다. Windows에서는 Poppler의 `pdftotext`와 `pdftoppm`이 PATH에 있어야 한다.

```bash
python tools/pdf_index.py data/local/paper.pdf --pages 1-2 --limit 1500
python tools/pdf_index.py data/local/paper.pdf --find '(12)' --context 2
```

쪽 번호는 PDF 첫 장이 1이다. 원문 텍스트 캐시는 `media/pdf/`에만 남는다. 수식과 그림은 해당 쪽을 이미지로 대조한다.

## 렌더와 검수

다음 명령은 가상환경의 Python이 선택된 상태를 기준으로 한다. Windows에서는 위의 `.\.venv\Scripts\python.exe`를 그대로 써도 된다.

```bash
# 저해상도에서 동작, 수식과 카메라 경로 확인
python -m manim -ql phase.py CircleToSine HelixViews

# 마지막 화면만 저장해 구도 확인
python -m manim -s -qh phase.py HelixViews

# 최종 영상 두 편
python -m manim -qh phase.py CircleToSine HelixViews
```

| 옵션 | 화면 크기 | 프레임 속도 | 용도 |
|---|---|---|---|
| `-ql` | 854 × 480 | 15 fps | 전개와 배치 확인 |
| `-qm` | 1280 × 720 | 30 fps | 시간과 가독성 검토 |
| `-qh` | 1920 × 1080 | 60 fps | 최종본 |

[manim.cfg](manim.cfg)는 Cairo, 16:9, 1080p60과 검은 배경을 기본값으로 둔다. 흰 배경은 `style.PAPER`의 전경색과 함께 선택한다. 새 장면 파일은 이 설정과 같은 폴더에 둔다. 하위 폴더라면 `--config_file manim.cfg`를 명시하고 모듈 경로도 확인한다. 최종 MP4는 `media/videos/phase/1080p60/`에 생성된다. `media/`와 `.venv/`는 Git에 포함되지 않는다.

[테스트](tests/test_phase.py)는 원과 그래프의 높이, 끝·옆 방향의 투영, 타입세팅과 배치, 전경과 배경의 대비를 확인한다. 실제 재생 중 가림과 시선 이동은 [검수표](docs/direction.md)로 따로 점검한다.

## 설치나 렌더가 멈출 때

| 증상 | 먼저 확인할 사항 |
|---|---|
| `pangocairo`나 `cairo`를 찾지 못함 | Linux에서 개발 패키지를 먼저 설치한다. `pkg-config --modversion pangocairo cairo`로 확인하고 pip 설치를 다시 실행한다. |
| 한글이 네모로 나옴 | 설치한 글꼴의 패밀리 이름을 `manimpango.list_fonts()`에서 확인한 뒤 Python을 재시작한다. |
| `dvisvgm`을 찾지 못함 | `MathTex`를 쓰면 위의 LaTeX 도구를 설치한다. 기본 두 장면에서는 `MathTypst`를 사용하므로 테스트와 예제 렌더로 확인한다. |
| 배경색이나 해상도가 예상과 다름 | 장면 코드와 설정 파일의 위치, 명령줄 옵션을 확인한다. 색이나 데이터가 이전 결과로 남으면 `--disable_caching`으로 다시 검증한다. |
