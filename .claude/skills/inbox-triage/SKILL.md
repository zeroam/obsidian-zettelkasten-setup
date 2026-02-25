---
name: inbox-triage
description: Inbox 정리를 할 때 사용. 00_Inbox의 노트를 하나씩 순차적으로 처리한다.
disable-model-invocation: true
allowed-tools: [Read, Edit, Write, Glob, Grep]
---

Inbox 노트를 하나씩 순차적으로 정리합니다.

## 수행 단계

1. **Inbox 스캔**: `00_Inbox/` 폴더의 모든 `.md` 파일 목록을 가져온다.
   - 파일이 없으면 "Inbox가 비어있습니다"라고 알린다.

2. **순차 처리**: 노트를 **한 건씩** 사용자에게 보여주고 처리한다. 일괄 분류표를 먼저 제시하지 않는다.

   각 노트에 대해:
   1. 노트 내용을 읽고 요약을 보여준다.
   2. 아래 기준으로 분류를 제안한다.
   3. 사용자의 결정을 받는다 (이동, 병합, 삭제, 보류, 패스 등).
   4. 사용자 결정에 따라 즉시 실행한다.
   5. 완료 후 다음 노트로 넘어간다.

   | 판단 기준 | 분류 | 대상 폴더 |
   |----------|------|----------|
   | 내가 이 일을 그만둬도 남는 지식인가? | Permanent Note | `01_Notes/02_Permanent/` |
   | 외부 자료의 발췌 + 반응인가? | Literature Note | `01_Notes/01_Literature/` |
   | 마감일과 목표가 있는 작업인가? | Project | `02_PARA/01_Projects/` |
   | 특정 프로젝트의 참고 자료인가? | Resource | `02_PARA/03_Resources/` |
   | 발전시킬 가치가 없는가? | 삭제 후보 | (삭제) |
   | 판단이 어려운가? | 보류 | `00_Inbox/` (유지) |

3. **사용자 주도 처리**: 사용자가 제안과 다른 결정을 내릴 수 있다.
   - 다른 노트에 병합 요청 → 대상 노트를 읽고 병합 실행
   - 내용 보강 요청 → 웹 검색, 기존 노트 탐색 등으로 내용 보강
   - 패스 → 해당 노트는 건드리지 않고 다음으로 넘어감
   - 여러 노트 통합 → 하나의 노트로 합쳐서 생성

4. **이동/생성 시 규칙**:
   - Permanent로 이동: YAML frontmatter를 Permanent 형식으로 추가/수정하고, 기존 노트와의 연결을 제안한다.
   - Literature로 이동: YAML frontmatter를 Literature 형식으로 추가/수정한다.
   - Project로 생성: `settings/template/project.md` 템플릿 구조를 따른다.
   - Resource로 이동: YAML frontmatter를 Resource 형식으로 추가/수정한다.
   - 삭제는 반드시 사용자 명시적 승인 후에만 실행한다.

5. **Daily Note 업데이트**: 모든 처리가 끝난 후(또는 사용자가 중단할 때) 오늘 날짜의 Daily Note(`03_Tracking/daily/YYYY/MM-Month/YYYY-MM-DD-Day.md`)의 `## 2. Inbox Triage` 섹션을 업데이트한다.
   - `- [ ] Inbox 확인 완료 (오늘 처리한 노트: )` 항목에 처리한 노트명을 기록하고 체크 표시한다.
     - 예: `- [x] Inbox 확인 완료 (오늘 처리한 노트: RSI+BB 전략 아이디어 → Permanent, 임시 메모 → 삭제)`
   - 기존에 이미 기록된 내용이 있으면 덮어쓰지 않고 아래에 새 항목을 추가한다.
   - YAML frontmatter와 Dataview 쿼리 블록은 수정하지 않는다.

## 주의사항

- 분류에 고민하느라 시간을 쓰지 않는다. 애매하면 "보류"로 남긴다.
- 한 번에 전부 처리하지 않아도 된다. 사용자가 원하는 만큼만 처리한다.
- Permanent Note로 승격 시 반드시 기존 노트와 연결을 제안한다.
- 노트를 이동할 때 기존 내용을 보존하고, frontmatter만 추가/수정한다.
