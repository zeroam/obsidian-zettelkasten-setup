# Obsidian Zettelkasten + PARA Vault

Zettelkasten과 PARA 방법론을 결합한 Obsidian Vault 템플릿입니다.
Claude Code나 Codex 같은 AI 도구에게 노트 정리, 찾기, 연결을 맡길 수 있습니다.

## 핵심 원칙

> **연결이 분류보다 중요하다. 분류에 고민하느라 기록을 미루지 않는다.**

## 폴더 구조

```
00_Inbox/          — Fleeting Notes (부담 없이 던져놓는 곳)
01_Notes/
  01_Literature/   — 외부 자료의 요지 + 내 반응
  02_Permanent/    — 맥락 독립적 지식 (하나의 개념 = 하나의 노트)
02_PARA/
  01_Projects/     — 끝이 있는 작업
  02_Areas/        — 지속 관리 영역
  03_Resources/    — 참고 자료 (이 볼트의 안내서도 여기)
  04_Archives/     — 끝난 프로젝트와 지난 자료
03_Tracking/       — 일간, 주간, 월간, 연간 노트
Excalidraw/        — 그림
settings/
  template/        — Templater 템플릿
  attachment/      — 첨부 파일
AGENTS.md          — AI가 따르는 볼트 규칙 (원본)
CLAUDE.md          — AGENTS.md를 가리키는 Claude Code용 입구
.agents/skills/    — AI가 쓰는 스킬 (원본)
.claude/skills     — .agents/skills를 가리키는 링크
```

처음이라면 [볼트 안내서](02_PARA/03_Resources/99_Obsidian_System_Guide.md)부터 읽어 보세요. 어디에 둘지 헷갈릴 때 보는 분류 표가 맨 위에 있습니다.

## 써 보고 바꾼 것

2026년 2월에 처음 올린 뒤 같은 구조를 매일 쓰면서 고친 것들입니다.

| 바꾼 것 | 까닭 |
|---|---|
| 규칙을 `AGENTS.md` 하나에 모으고 `CLAUDE.md`는 그것을 가리키기만 함 | 도구마다 규칙을 따로 두면 서로 어긋납니다 |
| 규칙은 짧게, 절차는 스킬로 | 규칙이 400줄을 넘자 같은 말이 겹치고 충돌해서 100줄 남짓으로 줄였습니다 |
| 목차 폴더 `04_Atlas`를 없앰 | 손으로 고치는 목차는 금세 낡고 노트의 일부만 담았습니다. 검색과 백링크로 찾습니다 |
| 노트마다 `description` 한 줄 | AI가 본문을 다 읽지 않고도 맞는 노트를 고릅니다 |
| `vault-lint`로 볼트 검사 | 첫 검사에서 끊어진 링크가 100건 넘게 나왔습니다. 눈으로는 보이지 않습니다 |
| 일간 노트에서 고정 점검표와 점수 칸을 뺌 | 2주를 세어 보니 매일 찍혀 나오는 칸은 거의 비었고, 그날 직접 쓴 할 일은 모두 해냈습니다 |
| Inbox는 전체 목록부터 봄 | 전체를 봐야 무엇부터 처리하고 무엇을 버릴지 고를 수 있습니다 |
| 일간, 주간 노트의 주 번호를 맞춤 | 주를 세는 방식이 서로 달라 일요일마다 링크와 기록이 어긋났습니다 |

## 설치 방법

### 1. 클론

```bash
git clone https://github.com/zeroam/obsidian-zettelkasten-setup.git my-vault
cd my-vault
git remote remove origin
```

`my-vault`는 원하는 이름으로 바꾸세요. 마지막 줄은 이 공개 저장소와의 연결을 끊습니다. 내 노트를 백업하려면 **비공개** 저장소를 따로 만들어 연결하세요.

> Windows에서는 `.claude/skills` 링크가 글자만 든 파일로 받아질 수 있습니다. Claude Code를 쓴다면 그 파일을 지우고 `.agents/skills` 폴더를 `.claude/skills`로 복사하세요.

### 2. Obsidian에서 열기

Obsidian → Open folder as vault → 클론한 폴더 선택

### 3. 커뮤니티 플러그인 활성화

처음 열 때 플러그인을 켤지 물으면 켭니다. 묻지 않으면 Settings → Community plugins → Turn on community plugins를 누르세요.

포함된 플러그인 (이미 설정 파일이 포함되어 있어 별도 설정 불필요):
- **Dataview** — Daily/Weekly 템플릿의 자동 쿼리
- **Templater** — 템플릿 시스템 (Daily, Weekly, Monthly, Project)
- **Periodic Notes** — Daily/Weekly/Monthly 노트 자동 생성
- **Minimal Theme Settings** — 테마 커스터마이징
- **Obsidian Vimrc Support** — Vim 키바인딩 (`.obsidian.vimrc`)
- **Recent Files** — 최근 파일 목록
- **Excalidraw** — 다이어그램/스케치

> 플러그인이 자동으로 로드되지 않는 경우, 위 플러그인들을 Community plugins에서 검색하여 설치하세요.

플러그인과 테마는 각각 만든 사람의 사용 허락 조건을 따릅니다. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)를 보세요.

### 4. 테마 확인

Minimal 테마가 포함되어 있습니다.
Settings → Appearance → Theme에서 "Minimal"이 선택되어 있는지 확인하세요.

## 템플릿

| 템플릿 | 용도 | 생성 방법 |
|--------|------|----------|
| `daily.md` | 하루 계획 + 회고 | 왼쪽 리본의 달력 아이콘 클릭 |
| `weekly.md` | 주간 목표 + 일간 기록 모아 보기 | 달력 아이콘을 오른쪽 클릭 → Open this week |
| `monthly.md` | 월간 목표 + 일간 기록 모아 보기 | 달력 아이콘을 오른쪽 클릭 → Open this month |
| `project.md` | 프로젝트 관리 | 새 노트에서 명령 창(Cmd/Ctrl+P) → Templater: Open insert template modal |

일간 노트의 `weekly::`와 `monthly::`에 한 줄씩 적으면 주간 노트와 월간 노트에 저절로 모입니다.

## AI와 함께 쓰기

볼트 폴더에서 [Claude Code](https://claude.com/claude-code)나 Codex를 열면 `AGENTS.md`의 규칙을 읽고 따릅니다. 아래처럼 말하면 맞는 스킬이 움직입니다.

| 이렇게 말하면 | 스킬 | 하는 일 |
|---|---|---|
| "하루 시작" | `daily-start` | 어제 계획의 결과를 짚고 오늘 할 일을 먼저 제안 |
| "인박스 정리해줘" | `inbox-triage` | 쌓인 메모를 표로 보여 주고 고른 것부터 옮김 |
| "이 책 문헌 노트로 만들어줘" | `create-literature` | 자료의 말과 내 반응을 나눠 기록 |
| "이 메모 영구 노트로 만들어줘" | `create-permanent` | 개념 하나로 다듬고 기존 노트와 연결 |
| "내 노트에서 찾아줘" | `search` | 노트의 한 줄 설명부터 훑어 출처와 함께 답함 |
| "이 노트 다듬어줘" | `refine-note` | 내용은 그대로 두고 읽기 좋게 다시 짬 |
| "볼트 검사해줘" | `vault-lint` | 끊어진 링크, 외딴 노트, 빠진 칸을 찾음 (Python 3 필요) |

혼자 볼 노트는 `private/` 폴더를 만들어 두세요. AI에게 읽지 말라고 적어 두었고 Git에도 올라가지 않습니다. 규칙으로 부탁한 것이지 잠근 것은 아니니, 비밀번호 같은 값은 볼트에 두지 마세요.

## 워크플로우

```
1. 캡처    → 00_Inbox에 부담 없이 기록
2. 발전    → "더 발전시키고 싶은가?" → Literature/Permanent로
3. 연결    → 새 노트를 만들 때 기존 노트와 링크 (가장 중요!)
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
- **AI 규칙**: `AGENTS.md` 수정
- **AI 스킬**: `.agents/skills/` 내 SKILL.md 수정

## 사용 허락

직접 쓴 규칙, 스킬, 템플릿, 안내는 [MIT](LICENSE) 조건으로 쓸 수 있습니다.
`.obsidian/plugins`와 `.obsidian/themes`에 함께 든 것은 각자의 조건을 따릅니다. 자세한 내용은 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)를 보세요.
