

# Obsidian Zettelkasten + PARA Vault

Zettelkasten과 PARA 방법론을 결합한 Obsidian Vault 템플릿입니다.
Claude Code와 연동하여 노트 정리, 분류, 연결을 자동화할 수 있습니다.

## 핵심 원칙

> **연결이 분류보다 중요하다. 분류에 고민하느라 기록을 미루지 않는다.**

## 폴더 구조

```
00_Inbox/          — Fleeting Notes (부담 없이 던져놓는 곳)
01_Notes/
  01_Literature/   — 외부 자료 발췌 + 내 반응
  02_Permanent/    — 맥락 독립적 지식 (하나의 개념 = 하나의 노트)
02_PARA/
  01_Projects/     — 마감일과 목표가 있는 작업
  02_Areas/        — 지속 관리 영역
  03_Resources/    — 프로젝트 종속 참고 자료
  04_Archives/     — 완료된 프로젝트/자료 보관
03_Tracking/
  daily/           — Daily Notes
  weekly/          — 주간 회고
  monthly/         — 월간 회고
  yearly/          — 연간 회고
04_Atlas/          — MOC (Map of Content)
settings/
  template/        — Templater 템플릿
  attachment/      — 첨부 파일
```

## 설치 방법

### 1. 클론

```bash
git clone https://github.com/zeroam/obsidian-zettelkasten-setup.git <vault-name>
```

### 2. Obsidian에서 열기

Obsidian → Open folder as vault → 클론한 폴더 선택

### 3. 커뮤니티 플러그인 활성화

Settings → Community plugins → Turn on community plugins

포함된 플러그인 (이미 설정 파일이 포함되어 있어 별도 설정 불필요):
- **Dataview** — Daily/Weekly 템플릿의 자동 쿼리
- **Templater** — 템플릿 시스템 (Daily, Weekly, Monthly, Project)
- **Periodic Notes** — Daily/Weekly/Monthly 노트 자동 생성
- **Minimal Theme Settings** — 테마 커스터마이징
- **Obsidian Vimrc Support** — Vim 키바인딩 (`.obsidian.vimrc`)
- **Recent Files** — 최근 파일 목록
- **Excalidraw** — 다이어그램/스케치

> 플러그인이 자동으로 로드되지 않는 경우, 위 플러그인들을 Community plugins에서 검색하여 설치하세요.

### 4. 테마 확인

Minimal 테마가 포함되어 있습니다.
Settings → Appearance → Theme에서 "Minimal"이 선택되어 있는지 확인하세요.

## 템플릿

| 템플릿 | 용도 | 생성 방법 |
|--------|------|----------|
| `daily.md` | 일일 회고 + 계획 + Inbox 정리 | 좌측 달력에서 날짜 클릭 |
| `weekly.md` | 주간 회고 + Inbox 일괄 정리 | 좌측 달력에서 주 번호 클릭 |
| `monthly.md` | 월간 회고 | Periodic Notes 명령 |
| `project.md` | 프로젝트 관리 | 수동 생성 |

## Claude Code 연동

이 Vault는 [Claude Code](https://claude.com/claude-code)와 함께 사용할 수 있도록 설계되었습니다.

### CLAUDE.md

프로젝트 루트의 `CLAUDE.md`에 Vault 규칙이 정의되어 있습니다.
Claude Code가 이 파일을 읽고 노트 생성/편집 시 규칙을 따릅니다.

### Skills (.claude/skills/)

| Skill | 설명 | 사용법 |
|-------|------|--------|
| `inbox-triage` | Inbox 노트를 하나씩 분류 | `/inbox-triage` |
| `create-permanent` | Permanent Note 생성 + 기존 노트 연결 | `/create-permanent [주제]` |
| `create-literature` | Literature Note 생성 | `/create-literature [제목]` |

## 워크플로우

```
1. 캡처    → 00_Inbox에 부담 없이 기록
2. 발전    → "더 발전시키고 싶은가?" → Literature/Permanent로
3. 연결    → Permanent 노트 생성 시 기존 노트와 링크 (가장 중요!)
4. 글쓰기  → 연결된 노트들에서 패턴 발견 → 글로 발전
```

## Vim 모드

이 Vault는 기본적으로 Vim 모드가 켜져 있습니다. `.obsidian.vimrc` 파일에 커스텀 바인딩이 설정되어 있습니다:

| 키 | 동작 |
|----|------|
| `j` / `k` | 시각적 줄 이동 (긴 줄에서 유용) |
| `H` / `L` | 줄 시작/끝 이동 |
| `F9` | 검색 하이라이트 제거 |
| `Ctrl+O` / `Ctrl+I` | 뒤로/앞으로 이동 |
| `jj` (Insert mode) | Esc |

### Vim 모드 끄기

Vim에 익숙하지 않다면 아래 두 가지를 설정하세요:

1. **Vim 모드 비활성화**: Settings → Editor → "Vim key bindings" 토글 OFF
2. **Vimrc 플러그인 비활성화**: Settings → Community plugins → "Obsidian Vimrc Support" 토글 OFF

## 커스터마이징

- **테마 색상**: Settings → Minimal Theme Settings
- **Vim 바인딩**: `.obsidian.vimrc` 수정
- **CSS**: `.obsidian/snippets/obsidian.css` 수정
- **템플릿**: `settings/template/` 내 파일 수정
- **Claude 규칙**: `CLAUDE.md` 수정
- **Claude Skills**: `.claude/skills/` 내 SKILL.md 수정
