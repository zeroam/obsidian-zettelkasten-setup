---
created: <% tp.file.creation_date() %>
last modified: <% tp.file.last_modified_date() %>
description:
---
<< [[<% tp.date.now('gggg-[W]ww', 'P-1W') %>|Last Week]] | [[<% tp.date.now('YYYY-MM') %>|Monthly]] | [[<% tp.date.now('gggg-[W]ww', 'P+1W') %>|Next Week]] >>

## 1. 주간 목표
weekly_goal::

## 2. Daily에서 수집된 주간 기록
```dataview
TABLE WITHOUT ID
	file.link AS "날짜",
	weekly AS "주간 기록"
FROM "03_Tracking/daily"
WHERE weekly
WHERE file.day >= date("<% moment(tp.file.title, 'gggg-[W]ww').startOf('week').format('YYYY-MM-DD') %>") AND file.day <= date("<% moment(tp.file.title, 'gggg-[W]ww').endOf('week').format('YYYY-MM-DD') %>")
SORT file.day ASC
```

### 이번 주 한 줄 요약:
### 다음 주에 집중할 것 하나:

## 3. Inbox
> [!NOTE] 비우는 것이 목표가 아닙니다. 건질 것이 있는지 보세요. AI에게 "인박스 정리"라고 해도 됩니다.

```dataview
LIST FROM "00_Inbox"
SORT file.ctime DESC
LIMIT 15
```

## 4. 주간 성찰 (선택)
- 잘한 것:
- 개선할 것:
