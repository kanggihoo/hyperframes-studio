# hyperframes-studio

HyperFrames 커스텀 레지스트리(`registry/`), 스타일 프리셋(`presets/`), 로컬 영상 제작 작업 공간(`projects/`, git 제외)을 함께 관리하는 저장소다. 한국어, 짧게.

## 레지스트리 주소 (Public)

```text
https://raw.githubusercontent.com/kanggihoo/hyperframes-studio/main/registry
```

## 영상 제작 워크플로 (`projects/`)

1. 작업 폴더는 `projects/<영상-이름>/`에 둔다. (`projects/`는 `.gitignore`에 포함돼 있어 Public 원격에 올라가지 않는다.)
2. 새 프로젝트 시작:
   - `npx hyperframes init projects/<영상-이름> --skip-skills` 후 `hyperframes.json`의 `"registry"` 값을 위 URL로 지정해 `npx hyperframes add <이름>`으로 부품을 가져온다.
   - 또는 `registry/examples/<이름>/`을 `projects/<영상-이름>/`으로 복사해 시작하고, 필요 시 `frame.md`를 `presets/<스타일>/FRAME.md`에서 맞춘다.
3. 제작 후 `npx hyperframes check --json` → `npx hyperframes preview` → `npx hyperframes render` 순서로 검증·렌더한다.

## `registry/` 작성 규칙

- **이름**: kebab-case(`^[a-z0-9]([a-z0-9-]*[a-z0-9])?$`).
- **`examples/`** (`hyperframes:example`): `index.html` 필수. `dimensions`·`duration` 필수. (`hyperframes.json`은 CLI가 생성하므로 `files`에 넣지 않는다.)
- **`blocks/`** (`hyperframes:block`): 독립 장면. 루트에 `data-composition-id`·`data-width`·`data-height`·`data-duration`을 두고 `window.__timelines["<id>"]`에 `paused: true` 타임라인을 등록한다. `registry-item.json`에 `dimensions`·`duration` 필수.
- **`components/`** (`hyperframes:component`): 부분 효과 스니펫. `registry-item.json`에 `dimensions`·`duration` **금지**. 배경 `transparent`, 부모가 타이밍 소유(`data-composition-id`·`__timelines` 없음).
- **ID 충돌 방지**: 블록/컴포넌트마다 2~3글자 접두사(예: `ed-t-`)를 모든 element `id`에 붙인다.
- **결정성**: `Math.random()`, `Date.now()`, CSS `transition`, `requestAnimationFrame` 기반 시계 금지. GSAP `fromTo` 사용(`from` 금지).

## 프로젝트 전용 스킬

- `.agents/skills/hyperframes/` (`.claude/skills/hyperframes/` symlink): 이 저장소 전용 공식 `hyperframes` 스킬이 설치돼 있다. 영상 제작·레지스트리 작업 시 이 스킬의 계약과 워크플로를 따른다.

## 필수 검증

`registry/`를 수정하거나 추가한 뒤에는 반드시 아래 세 검증을 순서대로 실행한다.

```bash
python3 scripts/validate_registry.py         # 매니페스트·JSON 스키마·파일 정합성
node scripts/lint-registry-items.mjs         # 공식 hyperframes lint로 블록·컴포넌트 HTML 검사
node scripts/check-registry-innerhtml.mjs    # 변수 읽기 파일의 innerHTML 보안 검사
```

## 보안·공개 범위 규칙

이 저장소는 **Public**이다. `projects/` 내부의 개인 대본·브랜드 파일·`.env`·렌더 산출물(`.mp4`, `.mov`, `.webm`)은 절대 강제 `git add -f` 하지 않는다.
