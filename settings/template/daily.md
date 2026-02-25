---
created: <% tp.file.creation_date() %>
last modified: <% tp.file.last_modified_date() %>
---
<< [[<% tp.date.yesterday("YYYY-MM-DD-dddd") %>|Yesterday]] | [[<% tp.date.now('YYYY-[W]WW') %>]] | [[<% tp.date.tomorrow('YYYY-MM-DD-dddd') %>|Tomorrow]] >>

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
> WHERE file.name = "<% tp.date.now('YYYY-[W]WW') %>"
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

## 1. Daily Review
### Daily Score: 0/10
### 1. 긍정적인 요소들
### 2. 아쉬운 부분
### 3. 오늘 좀 더 시도해 볼 부분


## 2. Inbox Triage (5분)
> [!NOTE] Inbox에서 1~3개만 골라 분류하세요. 완벽하지 않아도 됩니다.
> - **할 일** → `02_PARA/01_Projects`
> - **맥락 독립적 지식** → `01_Notes/02_Permanent` + 기존 노트와 연결
> - **참고자료** → `02_PARA/03_Resources`
> - **쓸모없음** → 삭제

- [ ] Inbox 확인 완료 (오늘 처리한 노트: )


## 3. 하루 계획
### 주요 목표:
### 중요 작업:
#### 1.
#### 2.
#### 3.


## 4. 회고 및 로그
### 오늘 학습한 것
### 오늘 잘 한 것
### 오늘 아쉬운 것


## 5. Rolling Review
> [!TIP] 매일 1~2줄만 적으세요. 주말에 Weekly/Monthly가 이미 채워져 있습니다.

weekly::
monthly::

