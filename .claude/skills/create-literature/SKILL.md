---
name: create-literature
description: Literature Note를 생성할 때 사용. 책, 아티클, 영상 등 외부 자료를 읽으며 원문 발췌와 내 반응을 함께 기록한다.
disable-model-invocation: true
argument-hint: "[제목]"
allowed-tools: [Read, Write, Glob, Grep]
---

Literature Note를 생성합니다. 인자: `$ARGUMENTS` = 자료 제목.

## 수행 단계

1. **중복 확인**: `01_Notes/01_Literature/`에 동일 제목의 노트가 이미 있는지 확인한다.

2. **정보 수집**: 사용자에게 다음을 확인한다 (제공된 것만 사용, 없으면 비워둠):
   - `type`: book / video / article / insight
   - `author`: 저자/제작자
   - `start_read_date`: 읽기 시작일 (기본: 오늘)
   - 카테고리 태그

3. **노트 생성**: `01_Notes/01_Literature/$ARGUMENTS.md` 파일을 생성한다.
   - YAML frontmatter:
     ```yaml
     ---
     title: "$ARGUMENTS"
     type: (book/video/article/insight)
     author: (저자)
     start_read_date: YYYY-MM-DD
     finish_read_date:
     status: reading
     tags:
       - reading
       - (카테고리 태그)
     ---
     ```

4. **본문 뼈대**: 다음 구조로 본문을 작성한다.
   ```markdown
   ## 핵심 내용

   ## 인상적인 부분
   > 원문 발췌
   - 내 반응/의문:

   ## 연결할 수 있는 기존 지식
   -
   ```

## 주의사항

- 원문 발췌만으로 끝내지 않고, 내 반응이나 의문을 덧붙이는 구조를 유지한다.
- `status`는 생성 시 `reading`으로 시작하고, 완독 후 `done`으로 변경한다.
- `finish_read_date`는 생성 시 비워두고, 완독 시 채운다.
