---
created: <% tp.file.creation_date() %>
last modified: <% tp.file.last_modified_date() %>
---
<< [[<% tp.date.now('YYYY-[W]ww', 'P-1W') %>|Last Week]] | [[<% tp.date.now('YYYY-MM') %>|Monthly]] | [[<% tp.date.now('YYYY-[W]ww', 'P+1W') %>|Next Week]] >>

## 1. 주간 목표
weekly_goal::


## 2. Inbox 일괄 정리 (15분)
> [!IMPORTANT] 이번 주에 쌓인 Inbox 노트를 모두 분류하세요.
> 각 노트마다 아래 질문을 던지세요:
> 1. **당장 해야 할 일인가?** → `02_PARA/01_Projects`
> 2. **두고두고 쓸 개념인가?** → `01_Notes/02_Permanent` + MOC 링크 걸기
> 3. **참고만 할 파일인가?** → `02_PARA/03_Resources`
> 4. **쓸모없거나 중복인가?** → 삭제

### 이번 주 정리 결과
- 처리한 노트 수:
- Permanent로 이동:
- Project로 이동:
- 삭제:

```dataview
LIST FROM "00_Inbox"
SORT file.ctime DESC
LIMIT 15
```


## 3. Daily에서 수집된 주간 기록
> [!NOTE] 아래는 이번 주 Daily Note에서 자동 수집된 내용입니다. 읽고 한 줄 요약만 추가하세요.

```dataview
TABLE WITHOUT ID
	file.link AS "날짜",
	weekly AS "주간 기록"
FROM "03_Tracking/daily"
WHERE weekly
WHERE file.day >= date("<% moment(tp.file.title, 'GGGG-[W]WW').startOf('isoWeek').format('YYYY-MM-DD') %>") AND file.day <= date("<% moment(tp.file.title, 'GGGG-[W]WW').endOf('isoWeek').format('YYYY-MM-DD') %>")
SORT file.day ASC
```

### 이번 주 한 줄 요약:


## 4. 주간 성찰
(잘한 점, 개선할 점, 특별히 기억에 남는 학습 경험 등)
1. 만족도(1-10):
2. 생산성(1-10):
3. 행복감(1-10):

