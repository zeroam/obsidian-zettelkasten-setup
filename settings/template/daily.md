---
created: <% tp.file.creation_date() %>
last modified: <% tp.file.last_modified_date() %>
description:
---
<< [[<% tp.date.yesterday("YYYY-MM-DD-dddd") %>|Yesterday]] | [[<% tp.date.now('gggg-[W]ww') %>]] | [[<% tp.date.tomorrow('YYYY-MM-DD-dddd') %>|Tomorrow]] >>

> [!SUCCESS] 월간 목표
> ```dataview
> LIST WITHOUT ID monthly_goal
> FROM "03_Tracking/monthly"
> WHERE file.name = "<% tp.date.now('YYYY-MM') %>"
> ```

> [!ABSTRACT] 주간 목표
> ```dataview
> LIST WITHOUT ID weekly_goal
> FROM "03_Tracking/weekly"
> WHERE file.name = "<% tp.date.now('gggg-[W]ww') %>"
> ```

> [!EXAMPLE] 활성 프로젝트
> ```dataview
> TABLE WITHOUT ID
> 	file.link AS "프로젝트",
> 	priority AS "우선순위"
> FROM "02_PARA/01_Projects"
> WHERE status = "active"
> SORT choice(priority = "high", 1, choice(priority = "medium", 2, 3)) ASC
> ```

## 1. 하루 계획
> [!NOTE] 오늘 할 것만 적으세요. 며칠 걸리는 일은 프로젝트 노트에 둡니다.

### 오늘 가장 중요한 것:
### 중요 작업 (1~3개):
- [ ] 

## 2. 회고 및 로그
> [!TIP] 다 채울 필요 없습니다. 한 칸이라도 쓰면 충분합니다.

### 잘한 것
### 아쉬운 것
### 배운 것

## 3. Rolling Review
> [!TIP] 매일 한 줄만 적으세요. 주간 노트와 월간 노트에 저절로 모입니다.

weekly::
monthly::
