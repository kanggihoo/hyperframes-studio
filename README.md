# hyperframes-studio

HyperFrames 커스텀 레지스트리(`registry/`), 스타일 프리셋(`presets/`), 로컬 영상 제작 공간(`projects/`, git 제외)을 통합 관리하는 저장소입니다.

## 디렉터리 구조

```text
hyperframes-studio/
├── registry/
│   ├── registry.json            # 레지스트리 전체 목록 (CLI가 읽는 진입점)
│   ├── examples/                # 프로젝트 전체 템플릿 (hyperframes:example)
│   ├── blocks/                  # 독립 장면 부품 (hyperframes:block)
│   └── components/              # 장면에 끼우는 효과 스니펫 (hyperframes:component)
├── presets/                     # 스타일별 FRAME.md 명세 (팔레트·타이포·금지 규칙)
├── scripts/
│   ├── validate_registry.py        # registry.json 및 각 아이템 스키마·파일 검증
│   ├── lint-registry-items.mjs     # 공식 hyperframes lint로 블록·컴포넌트 HTML 검증
│   └── check-registry-innerhtml.mjs # 변수 읽기 파일의 innerHTML 보안 검사
└── projects/                    # 실제 영상 제작 폴더 (.gitignore로 로컬 전용 유지)
```

## 커스텀 레지스트리 연결

영상 프로젝트의 `hyperframes.json`에 아래 `registry` URL을 설정하면 `npx hyperframes add <이름>`으로 이 저장소의 부품을 바로 설치할 수 있습니다.

```json
{
  "registry": "https://raw.githubusercontent.com/kanggihoo/hyperframes-studio/main/registry"
}
```

## 검증

```bash
python3 scripts/validate_registry.py
node scripts/lint-registry-items.mjs
node scripts/check-registry-innerhtml.mjs
```
