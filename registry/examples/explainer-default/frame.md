---
name: explainer-default
description: Calm, airy product demo style with up-close vector UI moments, gentle camera pushes, and strict restraint.
colors:
  ground: "#F7F7F8"
  ink: "#111114"
  secondary: "#8A8A94"
  surface: "#FFFFFF"
  border: "#E7E7EC"
  accent: "#2E6BFF"
  highlight: "rgba(46, 107, 255, 0.18)"
typography:
  display: "Inter"
  body: "Inter"
  mono: "JetBrains Mono"
spacing:
  canvas: "1920x1080"
  safeAction: "90%"
  safeTitle: "80%"
components:
  radiusCard: "16px"
  borderCard: "1px solid #E7E7EC"
  highlightSweep: "left-to-right 18% accent box"
---

# Explainer Default — Look & Pacing Spec

차분하고 여백이 넓은 제품 데모 스타일. 한 번에 하나의 텍스트 또는 하나의 클로즈업 UI만 보여 주며, 카메라 이동으로 장면을 이끈다.

## Structure & Length Budget

- **45s**: Feature 2–3개 (각 ~9s), Proof 또는 Integrations 중 1개
- **60s (기본)**: Feature 3–4개 (각 ~10s), Proof 또는 Integrations 중 1개
- **90s**: Feature 4–5개 (각 ~12s), Proof + Integrations 모두 포함
- 흐름: `Open (0–5s) → Problem (≈5s) → Feature chapters (Title push-in + highlight → UI moment → Pull-back) → Proof / Integrations → Closer → End card (3s)`

## Motion & Camera Rules

- **Camera**: 하드 컷 대신 0.6–1.2s 부드러운 ease(`power2.inOut` / `power3.out`) 또는 과감쇠 스프링(`z >= 0.95`)만 사용. 바운스 금지.
- **Pacing**: 타이틀 라인 정착 후 ~2s 홀드, UI 타이핑 ~25자/초, 결과 등장 후 ~0.5s 정지.
- **One thing at a time**: 타이틀 장면과 UI 장면을 분리한다.

## Banned

- UI 뒤의 복잡한 배경이나 여러 개의 강조(accent) 색
- Bouncy easing (`elastic`, `back.out` 과다), 이모지
- 큰 드롭 섀도우, 과도한 glassmorphism
- 검증되지 않은 가짜 지표·후기·수치
