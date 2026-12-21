# 웹 디자인 레퍼런스 2차: "대전행 열차" 콘셉트

작성 2026-12-21 15:41 KST. 공개 페이지만 열었고 로그인은 하지 않았다. `이미지 봄`은 화면을 캡처하거나 이미지를 받아 직접 본 것이다. 원본은 `/home/data/web_refs/`에 있다.

## 1. 쓸 레퍼런스

### 1) SBB Lyne `train-formation` (스위스 연방철도 디자인 시스템) · 이미지 봄
- https://lyne-storybook.app.sbb.ch/?path=/story/elements-train--train-formation
- 실제 철도 회사가 열차 편성을 웹에서 그리는 방식이다. 칸은 1px 검은 선에 흰 바탕의 둥근 사각형이고, 맨 앞과 맨 뒤 칸만 바깥쪽 모서리가 기울어 있다. 칸 번호는 칸 아래에 작게 둔다. 바퀴, 창문, 연기는 없다.
- 0.51.1판 스타일 값은 칸 너비 80px, 높이 40px, 모서리 12px이다.
- **가져올 곳: 결과 목록과 상세의 10칸 막대.** 외곽선 칸과 끝 칸 모양만 가져온다. 칸 안의 아이콘은 가져오지 않는다.

### 2) SBB Lyne `timetable-row` · 이미지 봄
- https://lyne-storybook.app.sbb.ch/?path=/story/experimental-timetable-row--train
- 한 줄 카드다. 맨 위는 노선 이름, 가운데는 굵은 출발 시각과 도착 시각 사이의 선, 아래는 승강장, 혼잡도, 걸리는 시간이 온다. 굵은 글자는 양 끝 시각뿐이다.
- **가져올 곳: 결과 목록 한 줄.** 굵게 쓰는 것은 회사 이름과 칸수 둘뿐이다.

### 3) Berthline (INSIDEA, 가상 야간열차 예매 사이트의 데스크톱 시안) · 이미지 봄
- https://insidea.com/website-design-examples/travel-booking/berthline
- 출발 안내판을 표로 만들었다. 열은 출발, 노선, 도착, 소요, 침대, 요금이고 요금은 오른쪽 정렬이다. 경로 계획 화면은 왼쪽에서 고르고 오른쪽 합계가 바뀐다. 합계 숫자가 그 화면에서 가장 크다.
- **가져올 곳: 결과 목록의 열 구성, 상세의 "채웠다면"(왼쪽 체크, 오른쪽 고정 요약).**
- 가져오지 않을 것: 어두운 전체 배경, 좁은 대문자 글꼴, 낱자 판 시계, 후기 왼쪽의 주황 세로선(금지 규칙에 걸린다).

### 4) 원티드 기업 상세 · 이미지 봄, 글자 크기 잼
- https://www.wanted.co.kr/company/426
- Pretendard Variable. 회사 이름 24/32/700, 구역 제목 20/28/600, 본문 16/26/500, 보조 14/20/400. 왼쪽 본문과 오른쪽 300px 행동 칸으로 나뉜다. 선은 아주 옅고 그림자는 없다.
- **가져올 곳: 회사 상세의 두 단 배치와 글자 단계.**

### 5) 당근알바 목록 (대전 용전동) · 이미지 봄, 글자 크기 잼
- https://jobs.daangn.com/s?regionId=1106
- 글꼴 목록에 Pretendard Variable이 있다(맥에서는 시스템 글꼴이 먼저다). 페이지 제목 24/32/700, 항목 제목 20/27/700, 조건 16/22/400, 메타 13/18/400. 왼쪽 필터, 오른쪽 목록이고 항목은 상자 대신 1px 가로선으로 나눈다.
- **가져올 곳: 결과 목록의 뼈대.** 왼쪽 필터 240px, 오른쪽 가로선 목록.

### 6) Network Rail Wayfinding Design Guidance (Spaceagency, 2020) · 이미지 봄
- https://spaceagency-design.squarespace.com/networkrail
- 제목 틀은 옅은 회색 상위 제목 위에 굵은 검은 제목을 놓고 아래에 굵은 가로 띠를 둔다. 노랑은 넓은 면 두세 곳에만 쓴다. 설명 글은 작고 한 단 폭이 좁다.
- **가져올 곳: 올리기 화면과 근거 화면의 제목 틀.** 가로 띠는 화면 맨 위에 한 번만 쓴다.

### 분위기 참고
- The Train Factory (Hasan & Partners, 헬싱키) · 이미지 봄: https://www.creativeboom.com/work/all-aboard-helsinkis-old-train-factory-new-identity/ . 옛 철도 정비 표식 하나를 로고로 바꿨다. 열차 그림 없이도 철도로 읽힌다. 표식 하나면 충분하다는 근거다.
- Eurostar (DesignStudio) · 이미지 봄: https://www.creativeboom.com/work/eurostar-group/ . 실제 차량이 짙은 남색 몸체에 앞머리만 노랑이다. 남색이 넓고 노랑이 좁은 비율이 우리 색 비율의 근거다.
- 토스 채용 · 이미지 봄, 크기 잼: https://toss.im/career . 큰 제목 44.8/60/700. **토스는 Pretendard가 아니라 Toss Product Sans를 쓴다.** 비율만 참고한다.

### 보았지만 쓰지 않는 것
- Train Ticket Booking UI (Abdullah Siddiqui, Contra) · 이미지 봄: 기차 사진과 빨간 버튼을 반복한다. 피해야 할 전형이다.
- Awwwards 검색(train, ticket, boarding pass, transportation), Navbar Gallery, Recent: 열었지만 표 모양이나 시간표 웹 화면은 찾지 못했다.
- Muzli, CTA Gallery, Component Gallery, Dribbble은 이번에 다시 열지 않았다(1차 문서에 있음).
- 막힌 곳: Saaspo 429, sbb.ch 403, 독일철도 예매 화면 403, Welcome to the Jungle 403, Behance Bileto 403. Trainline, Omio, 독일철도 첫 화면은 쿠키 창에 가려 근거로 쓰지 않았다. 코레일은 200이 왔지만 로딩 표시만 떠서 쓰지 않았다.

## 2. 판정: 쓴다. 단, 열차는 한 번만 그린다

- 성립하는 이유: "칸"이 점수 칸이자 열차 칸이라 설명이 필요 없다. SBB가 같은 그림을 실제 서비스에서 쓴다. 대전이 철도 도시라는 점과 "서울 가기 전에"라는 문장도 이어진다.
- 열차는 10칸 막대, 표 모양은 회사 상세의 요약 한 장, 말은 첫 화면 한 줄에만 쓴다.
- 목록은 최대 60개다. 60장을 모두 표 모양으로 만들면 톱니만 보인다. 목록은 가로선으로 나눈 시간표로 만든다.
- 유치해지는 것: 바퀴, 연기, 달리는 열차, 기적 소리, 낱자 판 넘기기, QR과 바코드, 가짜 좌석 번호, "탑승", "발차" 같은 버튼 말.
- 버튼은 하는 일을 그대로 쓴다: "이력서 올리기", "회사 보기", "채웠다면 체크".
- 오해 위험: 표는 "확정"으로 읽힌다. 상세 표 안에 "모의 · 추정"을 14px로 꼭 넣는다.

## 3. 만들 값

### 글자 (Pretendard, 크기/줄높이/굵기)
| 쓰임 | 값 |
|---|---|
| 첫 화면 구호 | 64/76/800, 자간 -0.03em |
| 화면 제목 | 36/46/700, -0.02em |
| 상세 칸수 | 56/60/800, 고정폭 숫자, "칸"은 20/600 |
| 목록 칸수 | 28/34/800, 고정폭 숫자 |
| 구역 제목 | 24/32/700 |
| 회사 이름 | 20/28/700 |
| 본문, 근거 인용 | 16/26/400~500 |
| 버튼 | 16/24/600 |
| 보조 | 14/20/400~500 |

한 화면에 800은 한 가지 숫자에만 쓴다. 14보다 작은 글자는 쓰지 않는다.

### 색과 대비 (계산한 값)
| 쓰임 | 값 | 대비 |
|---|---|---|
| 글자, 채운 칸, 주 버튼 | `#0B2447` | 흰 바탕 15.47 |
| 보조 글자 | `#4A5B73` | 흰 6.92, `#F4F6F9` 6.39 |
| 새로 오른 칸 | `#FFC72C` + 남색 1.5px 테두리 | 남색과 9.91, **흰 바탕과 1.56이라 글자나 테두리 없는 면으로 쓰지 않는다** |
| 근거 형광펜 | `#FFF3C4` 위 남색 글자 | 13.90 |
| 링크 | `#1F5FBF` | 흰 6.09 |
| 오류 | `#B4231F` | 흰 6.56 |
| 빈 칸 테두리 | `#8492A6` | 흰 3.16 (비글자 기준 3 통과) |
| 나눔선 | `#D9DFE8` | 장식용 |
| 바탕, 표 오른쪽 | `#F4F6F9`, `#EAF0F8` | 남색 14.29, 13.49 |

비율은 흰색 계열 80, 남색 15, 노랑 5. 구간(안정, 적정, 소신, 도전)은 색 네 개 대신 글자로 구분한다. 노랑이 "방금 오른 칸"으로만 읽히게 하기 위해서다.

### 10칸 막대 (크롬에서 그려 확인함)
```css
.train{display:grid;grid-template-columns:repeat(10,1fr);gap:4px;max-width:560px;list-style:none;padding:0}
.car{height:28px;border-radius:4px;background:#fff;box-shadow:inset 0 0 0 1.5px #8492A6;position:relative}
.car.on{background:#0B2447;box-shadow:none}
.car.add{background:#FFC72C;box-shadow:inset 0 0 0 1.5px #0B2447}
.car:last-child{border-radius:4px 16px 6px 4px}            /* 앞머리: 오른쪽 끝 */
.car:not(:last-child)::after{content:"";position:absolute;right:-4px;bottom:6px;width:4px;height:3px;background:#8492A6}
```
- 목록은 높이 20px, 너비 280px. 상세는 높이 36px, 너비 560px.
- 왼쪽부터 채운다. 오른 칸은 60ms 간격으로 하나씩 `background-color` 200ms. 움직임 줄이기 설정이면 바로 바꾼다.
- `role="meter"`, `aria-valuenow`, `aria-valuetext="10칸 중 6칸, 적정"`. 옆에 "4칸 → 6칸"을 글자로 쓴다.

### 표 모양 (크롬에서 그려 확인함, 상세에 한 장)
```css
.ticket{--r:10px;--stub:248px;display:grid;grid-template-columns:1fr var(--stub);background:#fff;border-radius:16px;overflow:hidden;
 mask:radial-gradient(circle var(--r) at calc(100% - var(--stub)) 0,#0000 98%,#000) top/100% 51% no-repeat,
      radial-gradient(circle var(--r) at calc(100% - var(--stub)) 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.stub{background:#EAF0F8;padding:28px 32px}
.ticket-wrap{filter:drop-shadow(0 0 1px #0B244766)}        /* mask가 border를 자르므로 바깥에 */
```
- 톱니는 위아래 반원 두 개뿐이다.
- **세로 점선 절취선을 넣지 않는다.** 처음 그려 보니 오른쪽 칸의 왼쪽 세로선으로 보여 금지 규칙에 걸린다. 바탕색 차이로 나눈다.

### 간격과 배치
- 본문 너비 1120, 화면 옆 여백 40 이상. 간격은 8, 12, 16, 24, 32, 48, 80만 쓴다. 구역 사이 80, 카드 안 28~32.
- 올리기: 왼쪽 구호와 한 줄 설명, 오른쪽 올리는 칸 480x320(점선 네 변). 주 버튼 하나, 높이 52, 모서리 12.
- 근거: 역량 이름 20/700, 아래에 인용 16/26. 인용은 `#FFF3C4` 형광펜으로만 표시한다. 상자와 선은 쓰지 않는다.
- 목록: 왼쪽 필터 240, 간격 48, 오른쪽 목록. 한 줄 높이 약 104, 열은 `1fr 280px 88px 160px`(회사, 막대, 칸수, 연봉). 연봉은 오른쪽 정렬.
- 상세: 왼쪽 본문과 체크 목록, 오른쪽 320 고정 요약(`position:sticky;top:88px`). 맨 위에 표 한 장.

## 4. 피할 것
1. 세로선: 인용 왼쪽 선, 표의 세로 절취선, 구간 표시용 왼쪽 띠.
2. 노랑 남용: 노란 버튼, 노란 배지, 흰 바탕 위 노란 글자.
3. 열차 소품과 사진: 바퀴, QR, 달리는 열차, 어두운 역 배경 사진.

## 확인하지 못한 것
- 프로토타입은 1280px 크롬에서만 봤다. 390px 화면과 사파리는 확인하지 않았다. 그려 본 막대는 높이 28이고, 목록용 20과 상세용 36, 배치 치수는 값으로만 제안한 것이다.
- `docs/DESIGN.md`의 초록 색 체계와 다르다. 바꾸려면 그 문서도 함께 고쳐야 한다.
