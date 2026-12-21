# 디자인 레퍼런스: 대전 청년 × 기업 매칭 서비스

작성 2026-12-21 14:30 KST · 공개 페이지만 확인, 로그인/가입 없음

서비스 흐름: CV·포트폴리오 업로드 → AI 근거 추출 → (1) 대전 기업 매칭 + 합격 가능성(안정/적정/소신) (2) 예상 연봉 (3) 선호 조건(칼퇴, 분위기 등) (4) 부족한 이유 리포트

**검증 표기**
- `확인` = 오늘 페이지를 직접 열어 내용 확인
- `봇차단` = 자동 접근은 403/429/202로 막히지만 브라우저에서는 로그인 없이 열리는 공개 페이지. 내용은 검색 스니펫과 공식 도움말로 교차 확인
- `기억` = 오늘 직접 확인하지 못한 사전 지식. 빌드 전에 눈으로 한 번 확인 필요

---

## 화면별 바로가기

| 화면 | 주 레퍼런스 |
|---|---|
| 랜딩 / 업로드 | #9 Kickresume, #10 Component Gallery, #14 Muzli·Saaspo·CTA/Navbar Gallery·Recent |
| 분석 진행 | #10 Component Gallery(Progress indicator), #2 Teal |
| 매칭 결과 리스트 | #3 진학사, #5 Wellfound, #11 Linear/Vercel |
| 기업 상세 | #6 Welcome to the Jungle, #7 잡플래닛, #12 Recruited |
| 연봉 카드 | #8 원티드 연봉, #13 Dribbble salary shots |
| 부족 이유(갭) 리포트 | #1 Jobscan, #4 토스 신용점수 리포트, #2 Teal |
| 선호 조건 선택 | #7 잡플래닛 6개 항목, #8 원티드 출퇴근 지도 |

---

## 레퍼런스 14개

### 1. Jobscan: Resume Match Report `확인`
- URL: https://www.jobscan.co/resume-checker (보조: https://www.jobscan.co/jobscan-tutorial)
- 화면: **갭 리포트**, 매칭 점수 구간
- 가져올 것
  - 0–100 점수 막대에 50/75 기준선을 긋고 구간마다 이름을 붙인다("Typical Starting Point / On the Way / Strong Match"). 우리 서비스에서는 이 기준선을 소신/적정/안정 경계로 쓴다.
  - 점수를 5개 하위 카테고리(ATS Readability, Keywords & Skills, Content Strength, Job Match, Formatting)로 나누고 카테고리마다 "이슈 n개"를 단다. 우리 쪽은 직무역량 / 프로젝트 근거 / 자격·어학 / 경험 깊이 / 문서 완성도 정도로 바꾼다.
  - 빠진 항목은 "Stakeholder management is missing from your resume"처럼 문장으로 알려 준다. 고치고 나서 다시 스캔하는 루프가 있다. 'Highlighted Skills' 탭에서는 키워드가 이력서와 공고 어디에 있는지 양쪽을 대조해 보여 준다.

### 2. Teal: Resume ↔ Job Description Match `봇차단`
- URL: https://www.tealhq.com/tool/resume-job-description-match
- 화면: **분석 진행 → 결과**, 근거 하이라이트
- 가져올 것
  - 0–100% 점수를 쓰고 80% 이상을 "good"으로 안내한다. 이력서를 고치면 점수가 실시간으로 바뀐다.
  - 키워드를 '이미 있음 / 추가 추천'으로 나눈 칩 리스트로 보여 준다.
  - **highlight 토글**: 켜면 매칭된 키워드가 이력서 원문 어디에 있는지 표시된다. "AI가 이 근거를 여기서 찾았다"를 증명하는 패턴이라 우리 서비스의 신뢰 핵심으로 쓸 만하다.
  - 참고: Teal 도움말은 이 점수가 ATS 점수가 아니라고 명시한다. 우리도 "참고용 추정" 문구를 같은 방식으로 붙인다.

### 3. 진학사: 합격예측 칸수 표시 방식 `확인`
- URL: https://www.jinhak.com/jh/customer-center/faq?id=937 (매뉴얼: https://www.jinhak.com/jh/high3/early/manual)
- 화면: **매칭 결과 리스트의 점수 미터**
- 가져올 것
  - 확률(%) 대신 **칸수**로 보여 준다. 9칸에 가까울수록 상위권이고, 7칸 이상은 하향(=안정), 5–6칸은 적정, 4–5칸은 소신, 3칸 이하는 상향이다. 2027학년도부터는 10단계 칸수로 세분화됐고 "안정은 8칸 이상"으로 안내한다(검색 스니펫 기준).
  - 칸수 옆에 **모의지원자 중 내 등수**와 **과거 적중률**을 함께 보여 준다. 우리 서비스로 옮기면 "이 회사 서류 통과자 N명 기준 상위 X%"와 "표본 수"가 된다.
  - 이 점수는 대학이 실제로 반영하는 점수가 아니라 자체 기준 점수라는 고지가 붙어 있다. 우리도 "기업 공식 기준 아님" 고지를 똑같이 단다.

### 4. 토스: 신용점수 / 내 신용점수 리포트 `확인`
- URL: https://toss.im/service/credit-score , https://toss.im/tossfeed/article/creditt
- 화면: **갭 리포트**, 점수 숫자 타이포
- 가져올 것
  - 점수를 "859점"처럼 큰 숫자에 단위 '점'을 붙여 보여 주고, 바로 아래 한 줄짜리 해설을 대화체로 단다(예: "1000점에 가까울수록 신용이 높다고 평가돼요").
  - 점수에 영향을 준 요인을 **긍정 3개 + 부정 3개, 최대 6개**까지 시각적으로 정리한다. 우리 갭 리포트는 이 틀을 그대로 써서 "강점 3 / 보완 3"으로 만든다.
  - 점수가 오르거나 내리면 원인과 함께 알림을 보낸다. 우리 쪽에서는 "포트폴리오 업데이트 후 +1칸" 같은 변화 알림이 된다. 데이터를 더 연결하면(MyData) 분석 항목이 늘어나는 구조여서 "깃허브 연결하면 근거 +n" 같은 확장으로 이어 갈 수 있다.

### 5. Wellfound: Jobs / Startups `확인`
- URL: https://wellfound.com/jobs
- 화면: **매칭 결과 리스트 카드**, 기업 카드
- 가져올 것
  - 잡 카드에는 로고, 직무명, 근무형태(Remote/In office), **연봉 범위**, 지분(또는 "No equity"), 게시 경과일이 들어가고 Save/Apply 버튼이 붙는다. 우리 카드에는 연봉 범위와 출근형태를 같은 위치에 둔다.
  - 기업 카드에는 직원 수 구간(11-50), 한 줄 소개, 태그(B2B, Early Stage, "Growing fast"), 열린 포지션 수가 들어간다. 대전 태그로는 '대덕특구', '연구소기업', '팁스(TIPS)', '채용 중' 등을 쓸 수 있다.
  - 직군 카테고리별 가로 줄(Engineering / Product / Design) 끝에 "View all"을 둔다. 결과 화면을 '안정 / 적정 / 소신' 3줄로 묶을 때 쓰면 된다.

### 6. Welcome to the Jungle (Otta 통합): 기업 프로필 `봇차단` `기억`
- URL: https://www.welcometothejungle.com/en/companies (홈: https://www.welcometothejungle.com/en)
- 화면: **기업 상세**
- 가져올 것
  - 기업 프로필이 사진, 영상, 수치(stats) 중심이라는 점은 오늘 페이지 텍스트에서 확인했다. 사무실과 팀 사진 갤러리, 직원 인터뷰 같은 '사람이 보이는' 구성이 "분위기 좋은 회사"를 증명하는 장치가 된다.
  - 상단에 핵심 수치(설립연도, 직원 수, 평균 연령 등)를 작은 숫자 타일로 깐다. 이 부분은 `기억`이라 확인이 필요하다.
  - 브랜드 옐로와 블랙의 고대비, 에디토리얼 톤 타이포(`기억`). 우리 서비스에서는 노란색을 '근거 하이라이트' 색으로만 제한적으로 빌린다.

### 7. 잡플래닛: 기업 평점 6개 항목 `확인`(검색) `봇차단`(사이트)
- URL: https://www.jobplanet.co.kr/contents/news-8440 (항목별 평점 기사), 기업 커버: https://www.jobplanet.co.kr/companies/cover
- 화면: **선호 조건 선택**, 기업 상세 평판 섹션
- 가져올 것
  - 평점 축은 **총만족도, 급여·복지, 워라밸, 사내문화, 승진 기회 및 가능성, 경영진**이고 각각 5점 만점이다. 사용자가 말한 "빨리 퇴근"은 워라밸, "분위기 좋음"은 사내문화에 그대로 대응한다.
  - 선호 조건 화면은 이 6개 축을 칩으로 보여 주고 "중요한 순서 3개 고르기"로 받는다. 슬라이더 6개보다 빠르다. 기업 상세에서는 같은 축을 막대나 레이더로 보여 주면 '내 선호 vs 이 회사'를 바로 비교할 수 있다.
  - 리뷰 본문은 로그인 후 전체 공개라서 우리 서비스는 축과 점수 형식만 참고한다. 데이터는 직접 수집하지 않는다.

### 8. 원티드: 직군별 연봉 + 출퇴근 기반 포지션 지도 `확인`
- URL: https://www.wanted.co.kr/salary (예: https://www.wanted.co.kr/salary/518), 홈: https://www.wanted.co.kr/
- 화면: **연봉 카드**, 선호 조건(통근)
- 가져올 것
  - 직군과 경력(신입/전체) 필터를 두고 큰 숫자 하나("신입 개발 예상 연봉 3,184만원")를 보여 준다. 단위는 만원.
  - 출처를 한 줄로 밝힌다: "채용 정보에 포함된 직무별 요구 경력(최저·최대)과 연봉(최저·최대)을 바탕으로 추정". 우리 연봉 카드에도 이런 출처와 추정 근거 라인을 반드시 넣는다.
  - 홈에 **출퇴근 기반 포지션 지도**가 있다. 대전이라면 '집에서 30분 이내(지하철 1호선/BRT)' 필터로 바꿀 수 있어서 "빨리 퇴근"과 함께 체감도가 높은 선호 조건이 된다.

### 9. Kickresume: AI Job Matcher `확인`
- URL: https://www.kickresume.com/en/ai-job-matcher/
- 화면: **랜딩 / 업로드**
- 가져올 것
  - 랜딩에서 3단계 흐름을 그대로 보여 준다: ① 이력서 업로드 또는 작성 ② 스킬·경험·산업·연차 분석 ③ 매칭 점수 순 숏리스트. 우리 버전은 "올린다 → 근거를 찾는다 → 붙을 만한 대전 회사를 보여 준다".
  - "없는 경력을 지어내지 않는다"는 신뢰 문구를 넣는다. AI 서비스라면 꼭 필요한 카피다.
  - 선호 필터를 선택 사항으로 뒤에 둬서 업로드 장벽을 낮춘다.

### 10. The Component Gallery: Progress indicator / File upload `확인`
- URL: https://component.gallery/components/progress-indicator/ , https://component.gallery/components/file-upload/
- 화면: **분석 진행**, 업로드 드롭존
- 가져올 것
  - Progress indicator(stepper/steps/timeline/meter) 구현 34개를 비교할 수 있다. Carbon, Atlassian, Spectrum처럼 단계 라벨을 가로로 두고 현재 단계를 굵게 표시하는 형식을 쓴다: `업로드 → 텍스트 추출 → 근거 찾기 → 통과자 비교 → 매칭`.
  - File upload 구현 32개 중 **Wise, GOV.UK, Polaris(Drop zone)**를 참고한다. 큰 점선 드롭존, 허용 형식과 용량 안내, 업로드 후 파일 칩과 삭제 버튼 구성이다.
  - 미터(meter) 별칭 항목은 칸수형 점수 미터의 접근성(aria 값, 텍스트 라벨)을 정할 때 참고한다.

### 11. Linear / Vercel: 데이터형 대시보드 미감 `확인`(접속) `기억`(세부)
- URL: https://linear.app/ , https://vercel.com/
- 화면: **매칭 결과 리스트**, 전체 톤
- 가져올 것
  - 1px 보더와 중립 그레이 위주로 그림자를 최소화해서 데이터가 주인공인 화면을 만든다.
  - 밀도 높은 리스트 행 하나에 상태 칩과 메타 정보를 담는다. 정렬 탭(적합도 / 연봉 / 퇴근시간)을 리스트 상단에 붙인다.
  - 숫자는 tabular 정렬로, ID나 근거 인용은 모노스페이스 작은 글씨로 구분한다.

### 12. Awwwards: Recruited (Klutch Studio, Honorable Mention 2023-08-21) `확인`
- URL: https://www.awwwards.com/sites/recruited (참고 목록: https://www.awwwards.com/sites/on-recruitment , https://www.awwwards.com/sites/opal-digital-recruitment)
- 화면: **랜딩(구직자/기업 이중 타깃)**, 공고 상세 인터랙션
- 가져올 것
  - 스타트업과 후보자를 동시에 겨냥하는 이중 타깃 구조다. 우리 수익 모델(기업 측 B2B 채용 패키지)용 "기업이신가요?" 섹션 배치에 그대로 쓸 수 있다.
  - 팔레트에 블루 **#396DFF**가 들어간다. 우리 프라이머리와 같은 계열이라 방향이 맞다는 근거가 된다.
  - 'Job Listing' 인터랙션 영상과 microinteraction 태그. 카드를 호버하면 세부 정보가 펼쳐지는 방식을 참고한다.

### 13. Dribbble: 연봉·구직 대시보드 샷 `봇차단`(제목·설명만 확인)
- URL
  - 연봉 시뮬레이션: https://dribbble.com/shots/19803641-Cipher-Do-your-own-salary-simulation
  - 소득 추정 대시보드: https://dribbble.com/shots/19746754-Market-Insight-Income-Estimator-Dashboard-SaaS
  - 구직자 대시보드(조건 맞는 신규 공고 알림): https://dribbble.com/shots/25387805-Job-seeker-dashboard-design
  - 구직자·기업 연결 웹앱(Behance에도 게시): https://dribbble.com/shots/20654837-myFuture-web-app
- 화면: **연봉 카드**, 대시보드 홈
- 볼 포인트(시각 요소는 자동 확인 불가, 브라우저에서 1분만 확인)
  - 연봉 샷 2개에서 '범위와 내 위치' 표현 방식을 확인한다. 슬라이더로 조건을 바꾸면 금액이 바뀌는 시뮬레이션 인터랙션이 있다면 "이 보완점을 채우면 예상 연봉이 이렇게 된다"에 쓴다.
  - 구직자 대시보드에서는 '내 조건에 맞는 새 공고' 알림 카드 배치를 본다.

### 14. 랜딩 갤러리 묶음: Muzli · Saaspo · CTA Gallery · Navbar Gallery · Recent(구 Godly)
- URL
  - https://muz.li/inspiration/saas-landing-pages/ `확인`
  - https://saaspo.com/page-types/saas-landing-page-examples `봇차단`
  - https://www.cta.gallery/ `확인` , https://navbar.gallery/ `확인`(접속)
  - https://recent.design/ `확인` (godly.website가 여기로 301 리다이렉트됨)
- 화면: **랜딩**
- 가져올 것
  - Muzli가 정리한 순서: 헤드라인 + CTA + **실제 제품 스크린샷** → 고객 로고 → 기능 3–5개(실제 UI와 함께) → 수치/후기 → FAQ → 마지막 CTA. "하나의 주 CTA를 페이지 아래로 반복하고, 추상 일러스트보다 실제 제품 이미지를 쓰라"는 조언도 있다. 우리 히어로에는 '안정 8칸' 결과 카드 스크린샷을 넣는다.
  - CTA Gallery의 Form/Download 카테고리에서 "파일 올리기" 형식의 CTA를 참고한다. 최근 추가된 사례로 Tines, Zero.inc, Kite.new 등이 있는데 카테고리는 확인하지 못했다.
  - Recent의 Web Interface / App Screenshots 카테고리에서 스크린샷 연출 톤(배경 그라데이션 위 기울인 목업)을 고른다.

---

## 건너뛴 곳
- **Mobbin**: 앱 화면을 보려면 로그인이 필요해서 제외. 토스 앱 실제 화면은 Mobbin 대신 #4 공식 페이지로 대체했다.
- **Behance**: 자동 접근이 403이고 검색으로도 매칭이나 점수 관련 공개 케이스 스터디를 찾지 못했다. myFuture(#13)가 Behance 교차 게시작이다.
- **Land-book, Siteinspire, Landing Love, Design Spells**: 공개 사이트지만 자동 접근이 403/429로 막혀서 구체적 페이지를 검증하지 못했다. 브라우징 용도로만 쓴다.
- **Inspora**: 도메인에 접속되지 않았다. **CSS Design Awards, Rebrand Gallery, Curated, Toools.design**: 접속은 되지만 시간 안에 이 서비스에 맞는 구체 사례를 찾지 못했다. Toools는 Color Tools / UI Kits 카테고리가 있어서 팔레트 점검용으로 쓸 수 있다.

---

## 제안 비주얼 방향: "믿을 수 있는 성적표, 친근한 말투"

1. **팔레트 (WCAG 대비 계산 완료)**
   - Primary 대전 블루 `#2B5CE6` (흰 글자 5.56:1), 틴트 `#EAF0FF`
   - Ink `#191F28` · Sub 텍스트 `#6B7684` (흰 배경 4.62:1) · Border `#E5E8EB` · BG `#F7F8FA` · Surface `#FFFFFF`
   - 구간 색(글자색/배경틴트, 모두 4.6:1 이상): **안정** `#0A7D56`/`#E6F7F0` · **적정** `#2B5CE6`/`#EAF0FF` · **소신** `#9A5B00`/`#FFF4E0` · **도전** `#C92A2A`/`#FFECEC`
   - 근거 하이라이트 `#FFF3BF` (Ink 글자 14.85:1). 형광펜 느낌의 '근거 표시' 전용색이다.
   - 색만으로 의미를 전달하지 않는다. 항상 라벨 텍스트와 칸수를 같이 표시한다.
2. **폰트**: 한글과 UI는 **Pretendard Variable**(jsDelivr CDN). Google Fonts만 쓸 수 있다면 `Noto Sans KR`로 대체한다. 근거 인용과 ID에는 **JetBrains Mono**(Google Fonts)를 쓴다. 모든 숫자에 `font-variant-numeric: tabular-nums`를 적용한다. 스케일은 점수 숫자 48/700, H1 28/700, H2 20/600, 본문 15–16/400, 캡션 13/500이다.
3. **반경·간격**: 카드 16px, 내부 블록과 입력창 12px, 버튼 12px, 칩 999px. 간격은 4pt 그리드(8/12/16/24/32)로 맞춘다. 토스 톤의 둥근 모서리에 Linear 톤의 1px 보더를 조합한다.
4. **카드 스타일**: 흰 배경에 1px `#E5E8EB` 보더를 두고 평소에는 그림자를 쓰지 않는다. 호버 시 `0 6px 20px rgba(25,31,40,.06)`와 2px 상승을 준다. 매칭 카드 구성은 [로고 40 + 회사명 + 태그(대덕특구·연구소기업·채용 중)] | [10칸 미터 + 구간 칩] | 하단 [예상 연봉 범위 · 근거 n개 칩 · 선호 일치 아이콘(칼퇴/분위기)]이다.
5. **점수 표시 = 진학사 칸 + 토스 숫자**
   - %를 단독으로 쓰지 않고 **10칸 미터**로 보여 준다. 안정 8–10 / 적정 6–7 / 소신 4–5 / 도전 1–3.
   - 미터 옆에 "서류 통과자 23명 기준 상위 30%"를 쓰고, 표본이 10명 미만이면 "표본 적음" 회색 배지를 단다.
   - 상세 화면 상단에는 큰 숫자 + 대화체 한 줄을 둔다(예: "**7칸 · 적정**. 프로젝트 근거는 충분해요, 자격증 하나가 아쉬워요").
6. **근거 표시 = Teal 하이라이트**
   - AI가 내린 판단마다 출처 칩 `[CV p.2]` `[포트폴리오 3번]`을 붙인다. 칩을 누르면 원문 문장이 `#FFF3BF`로 하이라이트된 사이드 패널이 열린다.
   - 근거가 없는 주장은 표시하지 않는다. 추정치에는 "AI 추정" 라벨을 단다.
7. **갭 리포트 = 토스 3+3 + Jobscan 문장형**
   - 강점 3 / 보완 3 카드로 구성한다.
   - 보완 카드 하나에는 ① 문장형 진단("SQL 실무 경험이 CV에서 확인되지 않아요") ② 비교 근거("이 회사 통과자 78%가 보유") ③ 예상 효과("+1칸, 예상 연봉 +150만원") ④ 바로 할 일 하나를 담는다.
   - 연봉 카드는 P25–P75 범위 막대에 내 위치 점을 찍고 단위는 만원으로 쓴다. 하단에 원티드식 출처 한 줄을 넣는다.
8. **모션**: 분석 진행 스테퍼는 단계마다 추출된 키워드가 칩으로 하나씩 떠오르게 하고(스트리밍 느낌), 결과가 나타날 때 미터 칸을 왼쪽부터 60ms 간격으로 채운다. 기본 전환은 150–250ms ease-out이고 `prefers-reduced-motion`에서는 끈다.

```css
:root{
  --primary:#2B5CE6; --primary-tint:#EAF0FF;
  --ink:#191F28; --sub:#6B7684; --border:#E5E8EB; --bg:#F7F8FA; --surface:#FFFFFF;
  --safe:#0A7D56; --safe-bg:#E6F7F0;     /* 안정 */
  --fit:#2B5CE6;  --fit-bg:#EAF0FF;      /* 적정 */
  --reach:#9A5B00; --reach-bg:#FFF4E0;   /* 소신 */
  --stretch:#C92A2A; --stretch-bg:#FFECEC; /* 도전 */
  --evidence:#FFF3BF;
  --r-card:16px; --r-ui:12px; --r-chip:999px;
  --font:"Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,monospace;
}
```

> 사용자가 지정한 [Image #9] 레퍼런스와 3학년 폴더의 AutoRAG 웹사이트 UI 분석은 이 문서 범위 밖이다. 두 자료와 위 방향이 충돌하면 사용자가 만든 기존 UI 톤을 우선한다.
