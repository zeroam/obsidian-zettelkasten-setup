---
name: create-literature
description: 책, 글, 영상을 읽고 문헌 노트를 `01_Notes/01_Literature/`에 만든다. "문헌 노트 만들어줘", "literature note로", "이 책 문헌 노트로"처럼 문헌 노트를 직접 말할 때 사용한다. "정리해줘", "요약해줘"만으로는 쓰지 않고 `00_Inbox/`에 둔다.
argument-hint: "[자료 제목]"
allowed-tools: [Read, Write, Glob, Grep]
---

# 문헌 노트 만들기

1. **같은 자료를 찾는다.** `00_Inbox/`와 `01_Notes/01_Literature/`를 본다. 있으면 새로 만들지 말고 이어 쓸지 묻는다.
2. **관련 노트를 찾는다.** 노트들의 `description`을 훑어 이을 만한 것을 고른다.
3. **`01_Notes/01_Literature/제목.md`를 만든다.** 모르는 칸은 비워 둔다.

```markdown
---
title: "제목"
description: "무엇에 대한 자료이고 핵심이 무엇인지 한 줄"
type: book
author:
source:
start_read_date: YYYY-MM-DD
finish_read_date:
status: reading
tags:
  - reading
---

## 핵심 내용

## 인상적인 부분
> 원문

- 내 반응이나 의문:

## 이어지는 노트
- [[노트]]: 왜 이어지는지
```

- `type`은 book, article, video, insight 가운데 고른다.
- 다 읽으면 `status`를 `done`으로 바꾸고 `finish_read_date`를 채운다.
- 자료의 말과 사용자의 반응을 나눠 적는다. 사용자가 말하지 않은 반응은 비워 둔다.
- 관련 노트가 없으면 `이어지는 노트`를 비워 둔다.
