---
name: explainer-high-energy
description: 12-20 second high-energy showreel promo with beat-locked cuts, object-carried transitions, kinetic typography, and a camera viewfinder HUD frame.
colors:
  ground: "#0B0B10"
  accent: "#FF4F1A"
  cream: "#EDEBE4"
  blue: "#2F47FF"
  white: "#FFFFFF"
typography:
  display: "Inter"
  serif: "Instrument Serif"
  mono: "JetBrains Mono"
spacing:
  canvas: "1920x1080"
  safeAction: "90%"
  safeTitle: "80%"
components:
  hudFrame: "4 corner brackets, 12-14px mono at 50% opacity"
  transition: "object-carried flood, wipe, or detaching dot"
---

# Explainer High-Energy — Look & Pacing Spec

12~20초(기본 15초, 128 BPM / 8마디) 쇼릴 스타일의 고에너지 제품 홍보 영상 규격.

## Structure (6-8 scenes, 1.5-3s each on 120-140 BPM grid)

1. **Spark open** (dark): 희미한 그리드 위 강조점(spark)이 가로선으로 늘어난 뒤 세로로 화면 전체를 채우며 다음 배경으로 전환.
2. **Brand slam**: 묵직한 산세리프 대문자 타이틀 + 상단 모노 키커 + 하단 이탤릭 세리프 서브라인. 문장부호/점이 떨어져 나와 다음 장면 오브젝트로 이어짐.
3. **Kinetic triplet**: 핵심 가치 3단어(박자당 1스왑, 2~3박자 홀드).
4. **Signature visual**: 제품을 상징하는 3D/파티클/블롭 비주얼.
5. **Product micro-moment**: 3D 틸트 UI 카드 내 토글/클릭/진행률 인터랙션.
6. **Proof / Liquid bridge / End card**: 실제 수치(있을 때만) → 도트 모핑 → 로고·URL 엔드카드(2s 홀드).

## Rules

- **Transitions are objects, not cuts**: 하드 컷은 강박(downbeat)에서 최대 2회까지만 허용.
- **Beat-locked**: 큰 전환은 박자, 타이포는 1/8 또는 1/16 박자에 맞춰 배치하고 약간의 오버슈트(`z ≈ 0.6-0.7`) 허용.
- **HUD frame**: 모서리 브래킷, `SCENE NN / MM`, 카테고리 라벨, 결정적 타임코드(12~14px 모노, 투명도 ~50%).
- **Texture**: 플랫 배경에 부드러운 방사형 비네트, 사전 생성한 시드 필름 그레인.

## Banned

- 스톡 템플릿 느낌, 모든 요소에 글로우 남발, 이모지
- 한 장면에 흑백 제외 3색 초과 사용
- 한눈에 안 읽히는 작은 텍스트, 움직임 없는 정적 장면
