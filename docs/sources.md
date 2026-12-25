# 참고자료와 적용 근거

자료 확인일은 2026년 12월 25일이다. Manim 실행 기준은 Community 0.22.1이다. `stable` 문서는 새 버전으로 바뀔 수 있으므로 API가 다르면 [고정 버전의 소스](https://github.com/ManimCommunity/manim/tree/v0.22.1)와 비교한다.

## 수학·과학을 설명하는 순서

| 자료 | 이 프로젝트에 적용한 판단 |
|---|---|
| [Noetel 외, Multimedia Design for Learning](https://journals.sagepub.com/doi/10.3102/00346543211052329) | 여러 연구 종합 결과를 바탕으로 핵심 단서, 설명의 시간·공간적 근접성, 내용 분절을 우선한다. |
| [Fiorella & Mayer, Principles for Reducing Extraneous Processing](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5) | 해설이 지칭하는 항을 그 순간, 대상 가까이에서 강조한다. 장식과 중복 문장을 덜어 낸다. |
| [Brame, Effective Educational Videos](https://pmc.ncbi.nlm.nih.gov/articles/PMC5132380/) | 영상 중간에 예측 질문을 놓고 사고할 시간을 남긴다. |
| [Ainsworth, DeFT](https://eric.ed.gov/?id=EJ737858) | 도형·수식·그래프 사이에서 학습자가 어떤 대응을 찾아야 하는지 명시한다. |
| [Tversky, Morrison & Bétrancourt, Animation: Can It Facilitate?](https://www.sciencedirect.com/science/article/pii/S1071581902910177) | 움직임 자체가 개념을 설명하는지 점검한다. 빠르게 사라지는 정보에는 정지와 직접 비교를 쓴다. |
| [Wieman, Adams & Perkins, PhET: Simulations That Enhance Learning](https://phet.colorado.edu/publications/PhET_Simulations_That_Enhance_Learning.pdf) | 보이지 않는 변수를 명시적 표식과 측정 눈금으로 보여 준다. 영상에서는 시청자가 조작할 수 없으므로 예측과 결과를 분리한다. |
| [Grant Sanderson, Make Math Videos!](https://www.3blue1brown.com/lessons/some1/) | 제작자의 관점에서 문제 선택과 설명 구성을 검토한다. |

## 그래프와 시점 전환

| 자료 | 이 프로젝트에 적용한 판단 |
|---|---|
| [Heer & Robertson, Animated Transitions in Statistical Data Graphics](https://idl.uw.edu/papers/animated-transitions) | 축·표현·데이터가 함께 달라질 때 한 번에 읽어야 할 변화를 나누고 대응점을 유지한다. |
| [Segel & Heer, Narrative Visualization](https://pubmed.ncbi.nlm.nih.gov/20975152/) | 어떤 순서로 데이터를 드러내야 결론을 독자가 직접 확인할 수 있는지 설계한다. |
| [van Wijk & Nuij, A Model for Smooth Viewing and Navigation of Large 2D Information Spaces](https://pubmed.ncbi.nlm.nih.gov/18579972/) | 먼 영역을 확대 상태로 가로지르기 전에 전체에서 상대 위치를 보여 준다. 예제는 단순한 보간을 쓴다. |
| [View-projection Animation for 3D Occlusion Management](https://www.sciencedirect.com/science/article/pii/S0097849307001719) | 핵심 형상이 가려지면 시점과 투영을 재검토하고 회전 도중에도 가림을 검사한다. |
| [Wilke, Fundamentals of Data Visualization · No 3D](https://clauswilke.com/dataviz/no-3d.html) | 정량 비교는 평면에 정렬한다. 세 번째 축이 설명할 정보를 가진 경우에 3D를 쓴다. |
| [Rougier 외, Ten Simple Rules for Better Figures](https://pmc.ncbi.nlm.nih.gov/articles/PMC4161295/) | 목적, 독자, 실제 표시 크기를 고려해 선·글자·라벨을 결정한다. |
| [Crameri 외, The Misuse of Colour in Science Communication](https://www.nature.com/articles/s41467-020-19160-7) | 무지개 색상표가 만들어 낼 수 있는 인공적인 경계와 명도 왜곡을 피한다. |
| [Matplotlib, Choosing Colormaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html) | 순차형·발산형·순환형을 데이터 구조에 맞춘다. |

## 접근성

웹 접근성 기준을 영상 제작의 참고선으로 적용한다. 코드의 명목상 대비 검사만으로 영상이나 플레이어 전체의 적합성을 판정할 수 없다.

- W3C의 [글자 대비](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [비문자 요소 대비](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [색 사용](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)을 참고해 구분 가능한 색·선·모양을 함께 사용한다.
- [섬광](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html), [사전 녹화 자막](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html) 기준을 검토한다. 상호작용형 버전에서는 [동작 줄이기](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)도 고려한다.

## 구현할 때 찾아볼 공식 문서

| 작업 | 문서 |
|---|---|
| 패키지와 도구 설치 | [PyPI 0.22.1](https://pypi.org/project/manim/0.22.1/) · [OS별 설치](https://docs.manim.community/en/stable/installation/uv.html) · [GitHub Codespaces Python](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/setting-up-your-python-project-for-codespaces) · [Python Dev Container](https://github.com/devcontainers/images/blob/main/src/python/README.md) |
| 품질, CLI와 설정 경로 | [Configuration](https://docs.manim.community/en/stable/guides/configuration.html) · [Quickstart](https://docs.manim.community/en/stable/tutorials/quickstart.html) |
| 한글·조판·항 변형 | [Rendering Text and Formulas](https://docs.manim.community/en/stable/guides/using_text.html) · [MathTypst](https://docs.manim.community/en/stable/reference/manim.mobject.text.typst_mobject.MathTypst.html) · [MathTex](https://docs.manim.community/en/stable/reference/manim.mobject.text.tex_mobject.MathTex.html) · [TransformMatchingTex](https://docs.manim.community/en/stable/reference/manim.animation.transform_matching_parts.TransformMatchingTex.html) |
| 축과 곡선 | [Axes](https://docs.manim.community/en/stable/reference/manim.mobject.graphing.coordinate_systems.Axes.html) · [CoordinateSystem](https://docs.manim.community/en/stable/reference/manim.mobject.graphing.coordinate_systems.CoordinateSystem.html) · [ParametricFunction](https://docs.manim.community/en/stable/reference/manim.mobject.graphing.functions.ParametricFunction.html) |
| 시간·연동 | [ValueTracker](https://docs.manim.community/en/stable/reference/manim.mobject.value_tracker.ValueTracker.html) · [Updaters](https://docs.manim.community/en/stable/reference/manim.animation.updaters.mobject_update_utils.html) · [Rate functions](https://docs.manim.community/en/stable/_modules/manim/utils/rate_functions.html) |
| 2D 확대·복귀 | [MovingCameraScene](https://docs.manim.community/en/stable/reference/manim.scene.moving_camera_scene.MovingCameraScene.html) · [ZoomedScene](https://docs.manim.community/en/stable/reference/manim.scene.zoomed_scene.ZoomedScene.html) |
| 3D 카메라·화면 고정 | [ThreeDScene](https://docs.manim.community/en/stable/reference/manim.scene.three_d_scene.ThreeDScene.html) · [ThreeDCamera의 회전 및 투영 코드](https://docs.manim.community/en/stable/_modules/manim/camera/three_d_camera.html) |

## 근거의 범위

학습 연구는 정보의 배치와 강조, 과제 분할을 정하는 데 사용했다. 인터랙티브 시뮬레이션과 탐색 연구는 선형 영상에 응용한 부분이 있다. 카메라 각도, 색상 코드, 글꼴 크기, 이동 시간은 이 예제를 위한 제작 선택이며 학습 효과가 최대가 되는 보편적인 수치로 해석하지 않는다.
