monthly_goal::

## 1. Weekly에서 수집된 월간 기록
> [!NOTE] 아래는 이번 달 Daily Note에서 자동 수집된 내용입니다. 읽고 정리만 하세요.

```dataview
LIST WITHOUT ID "**" + file.link + "**: " + monthly
FROM "03_Tracking/daily"
WHERE monthly AND monthly != "-"
WHERE file.day.month = date(this.file.name + "-01").month AND file.day.year = date(this.file.name + "-01").year
SORT file.day ASC
```

### 이번 달 한 줄 요약:


## 2. 전반적인 돌아보기

- 지난 달을 한 문장으로 표현한다면?
- 이번 달의 전체적인 기분/감정은?

## 3. 주요 영역별 회고

### A. 업무/프로젝트 성과

- 주요 성과 3가지
- 해결한 어려움/도전 2가지
- 미완성 과제와 그 이유

### B. 개인 성장

- 새롭게 배운 것들
- 개선된 스킬/능력
- 다음 달 학습 목표

### C. 관계 및 커뮤니케이션

- 주요 협업 경험과 배운 점
- 개선이 필요한 관계나 상황

### D. 일-삶 균형

- 시간 관리 효율성
- 스트레스 관리 방법의 효과
- 건강 및 취미 활동 현황

## 4. 다음 달 계획

- 핵심 목표 3가지 설정
- 각 목표 달성을 위한 구체적인 행동 계획

## 5. 마무리

- 이번 회고를 통해 얻은 주요 통찰
- 자신에게 해주고 싶은 말이나 격려의 메시지 작성
