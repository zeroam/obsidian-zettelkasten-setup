---
description:
---
monthly_goal::

## 1. Daily에서 수집된 월간 기록
```dataview
LIST WITHOUT ID "**" + file.link + "**: " + monthly
FROM "03_Tracking/daily"
WHERE monthly AND monthly != "-"
WHERE file.day.month = date(this.file.name + "-01").month AND file.day.year = date(this.file.name + "-01").year
SORT file.day ASC
```

## 2. 이번 달 한 줄 요약

## 3. 목표 확인
> [!NOTE] 위 `monthly_goal`에 적은 목표를 얼마나 이뤘는지 적으세요.

## 4. 다음 달 핵심 목표
1. 
2. 
3. 

## 5. 회고 (선택)
- 주요 성과:
- 아쉬운 것:
- 배운 것:
