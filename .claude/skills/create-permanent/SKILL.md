---
name: create-permanent
description: Permanent Note를 생성할 때 사용. 하나의 개념을 내 언어로 정리하고, 기존 노트와 연결한다.
disable-model-invocation: true
argument-hint: "[주제]"
allowed-tools: [Read, Write, Glob, Grep]
---

Permanent Note를 생성합니다. 인자: `$ARGUMENTS` = 주제 또는 개념명.

## 수행 단계

1. **기존 노트 검색**: `01_Notes/02_Permanent/` 에서 `$ARGUMENTS`와 관련된 기존 노트를 Glob/Grep으로 탐색한다.
   - 관련 노트를 3~5개 후보로 제시하고, 어떤 노트와 연결할지 사용자에게 확인한다.

2. **노트 생성**: `01_Notes/02_Permanent/$ARGUMENTS.md` 파일을 생성한다.
   - YAML frontmatter:
     ```yaml
     ---
     title: "$ARGUMENTS"
     source: "[[출처]]"
     tags:
       - permanent
       - (관련 카테고리 태그)
     ---
     ```
   - `source`는 사용자가 출처를 알려주면 채우고, 없으면 비워둔다.

3. **본문 작성 가이드**:
   - 하나의 개념만 담는다.
   - 발췌문이 아닌 내 언어로 재구성한 내용을 작성한다.
   - 관련 기존 노트에 `[[위키링크]]`를 건다.
   - 사용자가 내용을 제공하면 그대로 정리하고, 제공하지 않으면 뼈대(제목 + frontmatter + 관련 링크)만 만든다.

4. **역방향 링크**: 연결 대상 기존 노트에도 새 노트로의 링크를 추가할지 사용자에게 확인한다.

## 주의사항

- 맥락 독립적 지식만 Permanent에 넣는다. "내가 이 일을 그만둬도 남는 지식인가?" 기준.
- 고립된 노트는 잊혀진다. 반드시 최소 1개 기존 노트와 연결한다.
- 태그는 list 형식(하이픈)으로 작성한다.
