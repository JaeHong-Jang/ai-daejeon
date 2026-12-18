# 대전 밖 유사 대회 수상작과 초단기 해커톤 요령 (GPT-6.3-Astra)

> 출처: GPT-6.3-Astra(max)가 웹 검색으로 조사한 답변을 그대로 옮김 (`omc ask codex`, 생성 2026-12-18T08:41:30.691Z).
> 원본: .omc/artifacts/ask/codex-ai-120-aifrenz-2026-12-21-15-00-17-00-ibs-30-1-3-ai-ai-ai-30-2026-12-18T08-41-30-690Z.md
> 주의: 다른 모델의 조사 결과이므로, 보고서에서 핵심 수치로 쓰기 전에 출처 URL로 다시 확인해야 한다.

# 대전 × AI 120분 해커톤을 위한 국내외 수상작 조사

**조사 기준일은 2026년 12월 18일이며, 조사 대상 기간은 2023년 1월부터 기준일까지다.**

## 먼저 결론

이번 대회에서 가장 추천하는 아이디어는 **대전역 심야 도착 승객을 위한 AI 막차 환승 판단 서비스**다.

| 추천 근거 | 확인한 내용 |
|---|---|
| 대전에서 실제로 제기된 문제 | 2026년 12월 15일 대전시의회에서 심야 열차 도착 승객의 대중교통 단절 문제가 제기됐다. [대전시의회](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=) · [뉴시스](https://www.newsis.com/view/NISX20261215_0003910299) |
| 매우 유사한 대상 수상작 | 2026년 대구 AI 드래프톤에서 심야 교통 문제를 해결하는 귀뚤톡크팀의 ‘막차 다음 버스’가 대구시장상을 받았다. [헤럴드경제](https://biz.heraldcorp.com/article/10951321) |
| 실제 사용할 데이터 | 대전교통공사의 2026년 3월 30일 기준 열차시각표에서 대전역의 평일 반석행 막차는 23시 46분, 판암행 막차는 다음 날 0시 6분이다. [대전교통공사 시각표 원본](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| 120분 구현 가능성 | **추정.** 자연어에서 도착 시각과 목적지를 추출하고, 공식 시간표와 비교해 환승 가능 여부를 보여주는 기능으로 한정할 수 있다. 국내에서도 두 사람이 2시간 안에 지역 돌봄 매칭 서비스를 구현해 최우수상을 받은 선례가 있다. [루트임팩트 결과 발표](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |

두 번째 추천은 **대전 관광지의 휴관·입장시간·이동약자 접근 조건을 확인하는 AI**, 세 번째는 **외국인 연구자의 대전 초기 정착 안내 AI**다. [동해 AI 해커톤 대상](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) · [서울관광 프롬프톤 최우수상](https://sto.or.kr/press/16911_/16911) · [대전시 외국인 과학자 생활 가이드](https://daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=sci_0002&menuSeq=5683&ntatcSeq=1500156350&pageIndex=1)

### 조사 결과를 읽는 방법

- 대전 대회의 배점과 사전 제작 금지 규칙은 질문에서 제공한 공식 포스터·신청서 내용을 전제로 사용했다. 해당 원본의 공개 URL은 미확인이다.
- 아래의 **원문**은 확인한 평가 항목명과 배점을 뜻한다. 평가 항목별 점수와 평가위원 구성 비율을 구분했다.
- 작품의 정식 명칭을 확인한 경우에는 작품명을 표시했다. 나머지는 기능을 요약했다. 표에서 별도로 확인되지 않은 팀명·작품명·사용 데이터·AI 모델·세부 배점은 각각 **미확인**이다.
- 수상 결과와 심사평, 수상자의 개인적인 성공 원인 분석, 이번 대회를 위한 제안은 구분했다.
- 기업 사내 행사와 순수 모델 성능 대회는 제외했다. 요청에 포함된 보건복지부 직원 대상 대회는 공공행정 사례로 별도 표시했다.
- 대전 개최 대회와 대전 기관 주최 대회는 비교 대상에서 제외했다. 대전 지역 자료는 문제의 실재성을 검증하는 용도로만 사용했다.

---

# 1. 지역·시민 문제 해결형 AI 해커톤과 경진대회에서는 무엇이 수상했나?

### 요약

조사한 대회 가운데 대전 해커톤의 심사 구조와 특히 가까운 사례는 다음 네 가지다.

| 우선도 | 대회 | 참고할 이유 |
|---|---|---|
| 1 | 2026 인천대·울산대 지역문제 해결형 AI 해커톤 | AI 활용, 지역문제 해결, 창의성, 발표 전달력을 모두 평가했다. [인천대 공식 결과](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |
| 2 | 2026 청도 바이브코딩 해커톤 | 지역 및 일상 문제를 당일 공개하고 실제 개발·배포·제출까지 진행했다. [공식 홈페이지](https://hackersground.kr/hackathon/) |
| 3 | 2026 서울관광 프롬프톤 | 실제 구동 및 완성도에 35점, 인수 적합성에 30점을 부여했다. [공식 평가표](https://prompt2026.sto.or.kr/) |
| 4 | 2026 대구 AI 드래프톤 | 지방자치단체가 직접 제시한 현안을 AI로 해결하며 심야 교통 문제가 대상을 받았다. [공식 홈페이지](https://drafthon.ai.kr/) · [수상 결과](https://biz.heraldcorp.com/article/10951321) |

가장 참고할 만한 수상작 유형은 **심야 교통, 이동약자 접근성, 복잡한 공공정보의 개인화, 지역 주민의 실제 업무를 줄이는 AI**다. [대구](https://biz.heraldcorp.com/article/10951321) · [부산](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) · [강원](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) · [서울관광](https://sto.or.kr/press/16911_/16911)

### 근거(출처 포함)

## 1-1. 대구·서울 주요 대회

### ① 2026 대구 대학(원) AI 드래프톤

대구시가 실제 다루는 행정 서비스, 교통, 산업·일자리, 상권·관광, 안전, 복지·돌봄 등의 문제를 현장에서 공개하고, 참가자가 48시간 동안 AI 활용 정책 초안을 만드는 대회다. [공식 홈페이지](https://drafthon.ai.kr/)

| 구분 | 확인 내용 |
|---|---|
| 심사 기준 원문 | “문제 파악, 기존 방식과의 차별성, AI 활용 방안의 구체성, 실현 가능성, 발표” [공식 홈페이지](https://drafthon.ai.kr/) |
| 평가 방식 | 그룹 예선은 멘토 심사 70%와 참가팀 상호평가 30%, 결승은 심사위원 8인이다. [공식 홈페이지](https://drafthon.ai.kr/) |
| 대상 | 귀뚤톡크팀, **막차 다음 버스**, 대구시장상. [헤럴드경제](https://biz.heraldcorp.com/article/10951321) |
| 지역 문제 | 자정 이후 퇴근하는 청년 근로자의 귀가 교통수단 부족. [수상 보도](https://biz.heraldcorp.com/article/10951321) |
| 데이터·AI | 예약 수요에 따라 차량과 경로를 조정하고 탑승 기록을 다음 운행 계획에 반영하는 AI 심야 버스 제안. 사용 모델과 실제 운행 데이터 연동 여부는 미확인. [수상 보도](https://biz.heraldcorp.com/article/10951321) |

운영 용역 자료에는 심사 기준 **안**으로 문제 파악 25점, AI 활용의 적합성 20점, 정책 설계의 구체성 25점, 실현 가능성 20점, 발표 10점이 제시돼 있다. 최종 행사에서 이 배점이 그대로 사용됐는지는 미확인이다. [운영 용역 자료](https://work.00data.kr/projects/R26BK01790310)

**참고 가치가 높은 부분**은 심야 교통이라는 구체적인 문제와 이용 기록을 차후 운영에 반영하는 구조다. 정책 기획 대회였으므로 48시간 동안 실제 서비스를 완성했다는 증거로 사용하기는 어렵다. [대회 형식](https://drafthon.ai.kr/)

### ② 2025 서울 AI 해커톤

서울AI재단이 주최·주관하고 AWS가 공동주관한 대회로, 서울시 정책 방향에 맞춘 지정주제와 공익 목적의 자유주제를 운영했다. 개발 기간은 9월 8일부터 25일, 최종 발표는 10월 2일 코엑스였다. [서울시 공고](https://mediahub.seoul.go.kr/gongmo/2000665) · [공식 안내문](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3)

| 단계 | 심사 기준 원문 | 배점 |
|---|---|---|
| 1차 서면 | 주제 적합성, 혁신과 창의성, 실현 가능성 | 미확인. [안내문 3쪽](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3) |
| 2차 서면 | 기술적 완성도, 기술의 활용성, 구체성 등 | 미확인. [안내문 3쪽](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3) |
| 최종 발표 | 보완성, 사업성, 기대효과 등 | 미확인. 발표 10분, 질의 5분. [안내문 3쪽](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3) |

‘보완성’은 공식 안내문의 표기 그대로다. [공식 안내문](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3)

| 상격 | 팀·작품 | 문제와 구현 내용 |
|---|---|---|
| 대상 | 리틀브라더 — **서울 메아리** | 광화문 등 서울 명소의 VR 체험과 AI 도슨트, 시민 사진에서 포트홀·쓰레기를 탐지하는 도시관리 기능을 결합했다. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 최우수상·자유 | 물망초 | 실종자의 예상 이동 반경을 지도에 표시해 시민 참여를 유도했다. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 최우수상·지정 | k-aption(캡션) | K콘텐츠 영상 속 한국어 단어와 문맥을 학습하는 서비스다. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 우수상 | 오랄노말 | 근육과 입술 움직임을 인식해 언어 재활을 지원했다. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 우수상 | 파라솔 | 안구 운동 등을 활용한 파킨슨 질환 감별 서비스다. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 장려상 | HDA, 아이그로우, 지혜와 AI연구소, 베리핏, 웰파운데이션 | 개별 기능과 사용 모델은 미확인. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 인기상 | 로드센트럴, 충무로, AI 알려주자, 니어케어 | 개별 기능은 미확인. [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |

### ③ 2026 서울 야간경제 활성화 해커톤

서울 열린데이터를 이용해 시민이 체감할 수 있는 야간경제 서비스와 정책을 만드는 대회다. 본선은 12월 18~19일이고 시상식은 12월 19일로 공지됐다. [공식 대회 페이지](https://aifactory.space/ko/competitions/9320)

**따라서 조사 기준일인 12월 18일에는 최종 수상작이 미확인이다.** [공식 일정](https://aifactory.space/ko/competitions/9320)

| 예선 심사 기준 원문 | 배점 |
|---|---:|
| 타당성 | 20점. [공식 평가표](https://aifactory.space/ko/competitions/9320) |
| 창의성 | 25점. [공식 평가표](https://aifactory.space/ko/competitions/9320) |
| 완성도 | 25점. [공식 평가표](https://aifactory.space/ko/competitions/9320) |
| 사업성 | 30점. [공식 평가표](https://aifactory.space/ko/competitions/9320) |

동점일 경우 사업성, 완성도, 창의성, 타당성 순으로 우선하며, 본선 평가 기준은 공식 페이지에서 추후 공개 대상으로 표시했다. [공식 심사 안내](https://aifactory.space/ko/competitions/9320)

특히 결과물을 실제 현장에서 시범 운영할 수 있는 수준으로 만들고, 심사위원이 직접 사용할 수 있는 MVP를 보여 달라고 명시한 점이 참고할 만하다. [공식 대회 페이지](https://aifactory.space/ko/competitions/9320)

### ④ 2025 서울 새싹(SeSAC) 해커톤

주제는 ‘AI와 함께 만드는 새로운 변화(Redesign everything with AI)’였다. 923명이 참가하고 30팀이 본선에 진출해 서비스와 포스터를 현장에서 설명하고 시연했다. [본선 현장 기록](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks)

**본선 공식 심사 배점**

| 평가 항목 원문 | 배점 |
|---|---:|
| 혁신성 | 25점. [공식 평가표 이미지](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) |
| 사업성 | 25점. [공식 평가표 이미지](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) |
| 구현 완성도 | 20점. [공식 평가표 이미지](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) |
| 시연역량 | 20점. [공식 평가표 이미지](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) |
| 주제적합성 | 10점. [공식 평가표 이미지](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) |

본선은 전문가 8인의 정성평가 방식이며, 시연역량의 세부 기준에는 결과물 전달의 명확성과 질의응답 대응이 포함됐다. [데이콘 평가 방식](https://dacon.io/competitions/official/236642/overview/evaluation) · [평가표](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png)

| 상격 | 팀·작품 | 데이터·AI 기술 |
|---|---|---|
| 대상·서울시장상 | 200OK — **CueCode** | 수어 이용자의 손동작과 표정 등을 인식해 문장과 음성으로 전달한다. MediaPipe, LangGraph, Llama, GPT-4.1-mini, Gemini 등이 프로젝트에 사용됐다. [수상팀 인터뷰](https://dacon.io/competitions/official/236642/talkboard/415987) · [프로젝트 설명](https://dacon.io/competitions/official/236624/codeshare/13329) · [GitHub](https://github.com/kkdo11/CueCode) |

대상팀은 사용자에게 실제로 어려운 부분을 먼저 살피고 핵심 기능을 정확하게 만드는 데 집중했다고 회고했다. 첫 발표에서 시연과 질의응답이 매끄럽지 않았다는 점도 밝혔다. [대상팀 인터뷰](https://dacon.io/competitions/official/236642/talkboard/415987)

---

## 1-2. 카카오·구름의 제주 구름톤과 구름톤 유니브

| 대회·상격 | 팀·작품 | 지역 문제와 해결 방법 | 데이터·기술 |
|---|---|---|---|
| 제주 구름톤 12기 대상 | 수놀음 — **소랑소랑** | 어르신의 이야기를 아이들이 접할 동화와 퀴즈로 바꿔 세대 간 경험을 전달한다. | Clova STT, GPT-4o-mini, 단계별 프롬프트. [공식 전시관](https://9oormthon.goorm.io/1754e699-7fb0-8099-93d7-c3dfd4cd591e) |
| 제주 구름톤 15기 최우수상 | **포트홀맵 제주** | 도민이 포트홀을 제보하고 도로 위험 위치를 지도에서 확인한다. | 사용자 위치·제보, Flutter, Naver Map SDK, Spring, MySQL Spatial Index. AI 사용은 미확인. [공식 전시관](https://9oormthon.goorm.io/28d4e699-7fb0-8068-9511-e98796774057) |
| 2025 제주 구름톤 16기 대상 | **삼춘한수** | 제주 시니어가 가진 기술과 경험을 관광객 대상 원데이클래스로 판매하도록 등록 과정을 단순화한다. | 비짓제주 체험·공방 자료, OpenAI 임베딩, 검색증강생성(RAG), AI 강의계획 초안. [수상팀 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| 2026 제주 구름톤 17기 대상 | **전허게** | 고령화와 청년 유출로 단절되는 제주 전통직종을 체험·구직·기술 전수로 연결한다. | 체험 공고, 예약, 결제 흐름. AI 세부 기술은 미확인. [공식 전시관](https://9oormthon.goorm.io/3484e699-7fb0-80b1-abad-d8414b6f656e) |
| 2026 제주 구름톤 17기 우수상 | **한집줄클** | 빈집 소유주가 리모델링 지원사업을 신청할 때 겪는 서류 작성 부담을 줄인다. | AI 신청서 자동완성. 모델 미확인. [공식 전시관](https://9oormthon.goorm.io/3484e699-7fb0-8067-9df6-c27c5a292d3b) |
| 2024 구름톤 유니브 벚꽃톤 대상 | 소동 — **소상공인을 위한 마케팅 AI 파트너** | 중장년 소상공인의 SNS 홍보 부담을 줄인다. | 메뉴 이름·가격·사진을 바탕으로 홍보 게시물 자동 생성. [구름 공식 발표](https://blog.goorm.io/goorm_beotkkotthon/) |
| 구름톤 유니브 벚꽃톤 최우수상 | 발표몇분? — **발표가 쉬워진다. 발표몇분!** | 정해진 발표 시간에 맞는 대본 작성과 연습을 지원한다. | 대본 자동 생성. 모델 미확인. [구름 공식 발표](https://blog.goorm.io/goorm_beotkkotthon/) |
| 구름톤 유니브 벚꽃톤 최우수상 | 백곰:백신아 곰아워! | 20대 백신 접종률 개선을 위한 조회·추천 서비스를 만들었다. | 구체적인 데이터와 AI 사용 여부 미확인. [구름 공식 발표](https://blog.goorm.io/goorm_beotkkotthon/) |

제주 구름톤은 제주와 클라우드 외에 추가 주제를 행사 시작 후 공개하는 방식을 운영한다. 16기의 추가 주제는 문화다양성 증진과 지역경제 활성화였다. [구름톤 공식 홈페이지](https://9oormthon.goorm.io/) · [16기 대상팀 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)

구름톤 유니브 2기 벚꽃톤은 사전 기획·개발 기간을 거쳐 무박 2일 본 행사를 진행했으므로 대전 120분 해커톤의 구현 가능 범위를 직접 비교하기는 어렵다. [구름 공식 발표](https://blog.goorm.io/goorm_beotkkotthon/)

**구름톤에서 특히 중요한 발견**

16기 대상팀은 다음 기능을 의도적으로 줄였다고 밝혔다. [삼춘한수 개발 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)

- 음성 인식 기능을 제외하고 AI 초안 생성에 집중했다.
- 양방향 플랫폼을 입력 폼 하나로 단순화했다.
- 관광객 탐색 기능을 줄이고 시연을 클래스 등록 과정에 집중했다.
- 외부 API 지연에 대비해 검색이 실패하더라도 생성 기능이 계속 동작하도록 처리했다.

여러 날을 사용할 수 있는 대상팀조차 시연할 기능을 하나로 좁혔다는 점이 이번 조사에서 가장 유용한 구현 근거 중 하나다. [삼춘한수 개발 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)

---

## 1-3. 청도 바이브코딩 해커톤과 Microsoft 해커그라운드

### 2026 청도 바이브코딩 해커톤 with 해커그라운드

2026년 11월 5일 진행된 행사로, 해커그라운드가 주최하고 Microsoft의 GitHub Copilot과 Azure를 활용해 당일 서비스를 개발·배포했다. [공식 홈페이지](https://hackersground.kr/hackathon/) · [매일신문](https://www.imaeil.com/page/view/2026110616470276249)

| 항목 | 확인 내용 |
|---|---|
| 평가 기준 원문 | **기획 · 코드 구현 · 사용자 경험**. 세부 배점 미확인. [공식 홈페이지](https://hackersground.kr/hackathon/) |
| 제출물 | 기획서, 코드, 배포된 서비스. [공식 홈페이지](https://hackersground.kr/hackathon/) |
| 개발 시간 | 11~13시, 14~15시, 15시 20분~16시 30분으로 집중 개발 총 4시간 10분. [공식 시간표](https://hackersground.kr/hackathon/) |
| 중간 제출 | 15시 1차 제출 및 자동 검수, 16시 30분 최종 제출 및 심사. [공식 시간표](https://hackersground.kr/hackathon/) |
| 완주 현황 | 31팀을 구성했고 23팀이 결과물을 제출했다. [스포츠동아](https://sports.donga.com/region/article/all/20261106/134978492/1) |

| 상격 | 팀·작품 | 구현 내용 |
|---|---|---|
| 대상 | 갈렙·이건주 — **비서실** | 여러 AI 비서가 단체 대화방·업무 메일·일정을 읽어 할 일과 답장 초안을 정리하고 원문을 제시한다. [스포츠동아](https://sports.donga.com/region/article/all/20261106/134978492/1) |
| 최우수상 | 하루설계 | 흩어진 할 일을 붙여 넣으면 여러 AI 에이전트가 하루 시간표를 구성한다. [스포츠동아](https://sports.donga.com/region/article/all/20261106/134978492/1) |
| 우수상 | 프라나 — **감스닥(GAMSDAQ)** | AI로 가격을 검증하는 농산물 거래 서비스다. [매일신문](https://www.imaeil.com/page/view/2026110616470276249) |
| 우수상 | 툴콜링 — **청도 농가 AI 사무장** | 지역 농가의 행정·사무 부담을 줄이는 AI 서비스다. [매일신문](https://www.imaeil.com/page/view/2026110616470276249) |

### 2023 해커그라운드 해커톤

대구·경북 지역의 문제를 Microsoft 기술로 해결하는 행사였다. [경북대 공고](https://www.knu.ac.kr/wbbs/wbbs/bbs/btin/viewBtin.action?bbs_cde=28&btin.appl_no=000000&btin.bbs_cde=28&btin.doc_no=1329236&btin.note_div=row&btin.page=1) · [Microsoft GitHub](https://github.com/microsoft/hackers-ground)

| 상격 | 팀·작품 | 내용 |
|---|---|---|
| 대상·Microsoft 사장상 | Get-it — **카센터 잉여자원 활용 대구시 전기차 인프라 구축** | 카센터의 유휴 자원을 활용해 지역 전기차 충전 인프라를 확대하는 아이디어다. 프로젝트 DEPS 관련 자료에서 Azure 기반 구현을 확인할 수 있다. [결과 기사](https://www.imaeil.com/page/view/2023070314324916579) · [경북대 자료](https://aicollege.knu.ac.kr/bbs/board.php?bo_table=sub6_2_a&page=4&wr_id=561) · [팀원 이력](https://kr.linkedin.com/in/pmhonly/en) |
| 최우수상 | 우아한남매들, 배그 | 팀명 확인. 개별 작품명·AI 기술은 미확인. [결과 기사](https://www.imaeil.com/page/view/2023070314324916579) |

2023년 행사의 평가 항목별 배점은 미확인이다.

---

## 1-4. 부산·광주·인천·울산·전북·강원·제주의 지역 문제 해결 사례

### 주요 수상작

| 지역·대회 | 상격·팀 | 해결한 지역 문제와 기술 |
|---|---|---|
| 부산 Junction Asia 2023 | 종합우승 휘바(hyva) | 종이 영수증 대신 ESL 디스플레이를 활용해 주방 작업 효율과 환경 문제를 개선했다. [아시아경제](https://view.asiae.co.kr/article/2023082410555976800) |
| 부산 Junction Asia 2023 | 부산시·신한카드 과제 우승 Slow Village | 독거노인과 워케이션을 원하는 청년을 연결하는 주거공유 플랫폼을 제안했다. [아시아경제](https://view.asiae.co.kr/article/2023082410555976800) |
| 부산 Junction Asia 2023 | 부산관광공사 과제 우승 Omirekona | AI와 미션·보상을 활용해 지역의 숨은 명소를 찾도록 유도했다. [아시아경제](https://view.asiae.co.kr/article/2023082410555976800) |
| **부산 DIVE 2026** | 종합대상 SZLL | 장애인 이동수단 두리발의 이용 수요와 무장애 기반시설 정보를 결합해 접근성 사각지대 및 개선 우선순위를 대시보드로 보여줬다. [중도일보](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) |
| 부산 DIVE 2026 | 최우수 FORIF, 우수 MIND | 각각 부산도시공사·선도소프트, HUG·아이엔 과제에 참여했다. 세부 작품명 미확인. [시사매거진](https://www.sisamagazine.co.kr/article/528744) |
| 광주 2026 SW미래채움 바이브코딩 해커톤 | 대상 **같은 시민 다른 혜택** | 통합 이전 광주·전남의 서로 다른 복지제도를 비교할 수 있도록 시각화했다. [전자신문](https://www.etnews.com/20261021000431?m=1) |
| 광주 2024 오아시스 해커톤 | 대상 플로우 — **백 투 더 로컬** | 지역경제 활성화와 상생을 위한 마일리지 서비스를 제안했다. [에이빙뉴스](https://kr.aving.net/news/articleView.html?idxno=1793258) |
| **인천대·울산대 2026 AI 해커톤** | 대상 물범고래 | 울산 실시간 버스 위치와 AI 지연 예측, 이용 목적별 노선 안내를 결합했다. [대학저널](https://dhnews.co.kr/news/view/1065589922169091) |
| 인천대·울산대 2026 AI 해커톤 | 최우수 이상무 | 인천 공항·항만의 분산된 공공데이터를 통합하고 이상 탐지 모델로 안전·보안 관제를 지원했다. [인천대 공식 발표](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |
| 인천대·울산대 2026 AI 해커톤 | 최우수 조사원단 — **이웃연결단** | 돌봄이 필요한 이웃을 지역사회와 연결하고 행정 연계를 지원했다. [인천대 공식 발표](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |
| 인천시 2026 공공데이터·AI 창업경진대회 | 대상 온유 — **하이브리드 케어 서비스** | 돌봄 분야 서비스. 세부 모델과 데이터 미확인. [인천시 발표](https://www.incheon.go.kr/IC010205/view?repDt=2026-07-19&repSeq=DOM_0000000015166027) |
| 인천시 2026 공공데이터·AI 창업경진대회 | 최우수 루모스·이창민 | SeeLight와 시각장애인 AI 목걸이·연동 점자 시계가 각각 수상했다. [인천시 발표](https://www.incheon.go.kr/IC010205/view?repDt=2026-07-19&repSeq=DOM_0000000015166027) |
| **울산시 2026 거점형 스마트시티 해커톤** | 대상 하동우·U-로드팀 — **U-로드** | 경사도와 노면 상태를 활용해 이동약자의 출발지부터 목적지까지 안전 점수를 제공했다. [울산테크노파크](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) |
| 울산시 2026 거점형 스마트시티 해커톤 | 우수 장수현·장선열 | SMART-SEAT는 AI 버스 빈 좌석 안내, 스마트 컵-스테이션은 공공 컵 회수 서비스다. [울산테크노파크](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) |
| 울산시 2026 거점형 스마트시티 해커톤 | 장려 표대선·이광민 | U-Recycle AI는 맞춤형 수거, 울산 근력 안전망은 노쇠 위험군 발굴 서비스다. [울산테크노파크](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) |
| **전북 2026 JST 두드림** | 대상 셜록홀(Hole)즈 | AI 기반 실시간 도로 노면 불량 탐지와 포트홀 관제 시스템을 구현했다. [JST 공식 발표](https://www.jst.ac.kr/ko/jst/report/view/2156) |
| 전북 2026 JST 두드림 | 최우수 패트&매트&AI, 우수 에덴바이오 | 소규모 공정 품질예측 시스템, AI 맞춤형 한방 립케어 추천 서비스다. [JST 공식 발표](https://www.jst.ac.kr/ko/jst/report/view/2156) |
| 전북도 2026 공공데이터·AI 창업경진대회 | 대상 PetGraphy — **Animal-Route** | 이기종 공공데이터와 AI 지식그래프로 반려동물 증상별 동물병원 추천 및 진료비 정보 비대칭 문제를 해결한다. [군산대](https://www.kunsan.ac.kr/board/view.kunsan?boardId=BBS_0000446&dataSid=1385429&paging=ok&startPage=1) |
| 전북도 2026 공공데이터·AI 창업경진대회 | 장려 데굴데굴 — **SeniorCare** | 독거노인 돌봄을 지원하는 온디바이스 AI 서비스다. [군산대](https://www.kunsan.ac.kr/board/view.kunsan?boardId=BBS_0000446&dataSid=1385429&paging=ok&startPage=1) |
| **강원 동해시·한림대 2026 지역문제해결 해커톤** | 대상 동해물과 백두AI | **이동약자를 위한 AI 맞춤 여행 설계 서비스**를 구현했다. [한림대 공식 발표](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) |
| 강원 동해시·한림대 2026 | 최우수 동해시 AI잇다, 아스트라와 함께라면 | 정보 취약계층의 집수리 지원사업·업체 연결, 바다 위험 경보와 방문객 행동 안내다. [한림대 공식 발표](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) |
| 제주·AWS 글로벌 스페이스 챌린지 2026 | 대상 하나라봉 | 인공위성 데이터와 AI로 괭생이모자반 유입을 예측하고 수거·처리 과정을 최적화하는 시스템을 설계했다. [항공뉴스](https://www.kairnews.com/news/469176) |
| 제주·AWS 2026 | 최우수 섬루션, 우수 샘승·에코스페이스·재주도 좋다·가디언즈 | 개별 작품과 데이터는 미확인. [수상 결과](https://www.kairnews.com/news/469176) |

### 확인된 지역대회 심사 기준 원문

| 대회 | 평가 기준 및 배점 |
|---|---|
| 인천대·울산대 2026 | “AI 기술 활용성 및 완성도”, “지역문제 해결성”, “창의성 및 혁신성”, “발표 전달력”. 배점 미확인. [인천대](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |
| 인천시 공공데이터·AI 2026 본선 | 발표 및 역량(10), 공공데이터 활용(20), AI 기술 및 혁신성(20), AI 서비스(20), 독창성(15), 발전가능성(10), 사회적가치 및 파급력(5). [공고문 4쪽](https://me.inu.ac.kr/bbs/ime/352/383170/download#page=4) |
| 울산 스마트시티 2026 발표 | 공공성 및 필요성 20점, 데이터 활용성 20점, 창의성 및 혁신성 25점, 실현 가능성 25점, 발표 및 질의응답 10점. [울산시 공고·첨부 심사표](https://www.ulsan.go.kr/u/rep/bbs/view.do?bbsId=BBS_0000000000000003&dataId=181730&mId=001004001000000000) |
| 전북 공공데이터·AI 2026 | 공공데이터 활용(20), 독창성(20), 완성도(25), 발전 가능성(25), AI 혁신성(10). 두 부문에 적용. [모집 공고문](https://stat.jbnu.ac.kr/bbs/stat/834/348329/download.do) |
| 강원 동해 2026 예선 | “지역이해도, 창의성, 실현가능성, AI 기술 활용성 등”. 본선 배점 미확인. [모집 공고문](https://www.hallym.ac.kr/bbs/ANCHOR/1447/235604/download.do) |
| 전북 JST 두드림 | “기술 실현가능성, 시장 경쟁력 등”. 개별 배점 미확인. [공식 결과](https://www.jst.ac.kr/ko/jst/report/view/2156) |
| 광주 SW미래채움 2026 | “완성도와 창의성, 문제해결 과정”. 개별 배점 미확인. [전자신문](https://www.etnews.com/20261021000431?m=1) |

---

## 1-5. 행정안전부 범정부 공공데이터 활용 창업경진대회 2023~2026

이 대회는 아이디어 기획과 제품·서비스 개발을 구분한다. 따라서 아이디어 부문 수상작은 문제 선정과 데이터 활용을, 제품·서비스 부문은 실제 구현 형태를 참고하는 것이 적절하다. [2023 행정안전부 결과](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1) · [2026 행정안전부 결과](https://aigov.go.kr/promotion/notice/258)

### 연도별 왕중왕전 심사 기준

| 연도 | 확인한 기준 및 방식 |
|---|---|
| 2023·서울 | 공공데이터 활용도, 사회적 가치, 창업·투자유치 가능성 등이 주요 평가 요소였다. 전문가와 80여 명의 국민평가단이 참여했다. 세부 배점 미확인. [행안부 결과](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1) · [지디넷코리아](https://zdnet.co.kr/view/?no=20231022151352) |
| 2024·광주 | “공공데이터 활용도”, “독창성”, “사회적 가치”, “창업·투자유치 등 발전 가능성”, “기술성·구체성”. 항목별 배점 미확인. [행안부 공식 자료 2쪽](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1#page=2) |
| 2025·청주 | ‘인공지능(AI) 혁신성’ 평가기준 신설. 왕중왕전은 전문가 평가단 70%, 국민 평가단 30%. 세부 항목별 배점 미확인. [행안부 공고](https://itskorea.kr/downloadFile.do?fileId=FILE_000000000099563&fileSn=1#page=2) · [결과 보도](https://zdnet.co.kr/view/?no=20251204091256) |
| 2026·고양 | 전문가 심사 60%, 국민 평가단 100명 35%, 인공지능(AI) 심사 5%. 이 수치는 심사 주체별 반영 비율이다. [행안부 공식 결과](https://aigov.go.kr/promotion/notice/258) |

### 2026년 제14회 수상작 전체

| 상격 | 아이디어 기획 부문 | 제품·서비스 개발 부문 |
|---|---|---|
| 대통령상 | **Fearless After Cancer** — K-CURE, 검진 코호트 등으로 암 생존자의 재발 불안을 예측하고 맞춤 심리치료 지원 | **AI NAMs 연구팀 — SMART-NAMs**. 식약처 원료·독성 데이터로 5종 독성을 AI 예측하고 근거를 시각화. [행안부 수상내역](https://aigov.go.kr/promotion/notice/258) |
| 국무총리상 | 한국해양교통안전공단 — SENS. 선박 운항·발권·조류 데이터로 안전경제운항점수 산출 | Cichl — 의약품 허가, 복지부 고시, 심사기준, 법령을 교차 검색해 건강보험 심사 근거 제공. [행안부](https://aigov.go.kr/promotion/notice/258) |
| 행안부장관상 | 아이에스엔 — EXROAD. 해외시장·통관·신용위험 정보로 수출 위험과 필요서류 안내 | zyra — 가축질병·기상 데이터를 활용한 AI 방역 지원. [행안부](https://aigov.go.kr/promotion/notice/258) |
| 중기부장관상 | 메디 로드온 — 병원·약국·고령인구 정보로 고령환자의 병원 동행과 진료 준비 지원 | 박동훈 — 돌쇠. 학교 사업계획서를 법령·행정규칙과 비교해 누락 및 보완사항 확인. [행안부](https://aigov.go.kr/promotion/notice/258) |
| 장려상 | 더 넥스트 테이블 — 급식·푸드뱅크 자료로 학교 예비식 기부 연결 | 비아이씨엔에스 시너지AI사업팀 — TAGO·지역 BIS 등 31종 데이터를 연계한 12개 국어 음성 스마트 버스정류장. [행안부](https://aigov.go.kr/promotion/notice/258) |

### 2025년 제13회 수상작 전체

| 상격 | 아이디어 기획 부문 | 제품·서비스 개발 부문 |
|---|---|---|
| 대통령상 | **이우석 — SAFETY365**. 과업지시서와 산업재해 위험 사례를 RAG로 연결해 안전 체크리스트 생성 | **QLAUDIO — 조선 시리즈**. 국립국악원 음원에 AI·디지털 신호처리를 적용한 가상악기. [NIA 결과](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) · [수상작 카드](https://www.data.go.kr/tcs/eds/ctm/selectContestDataList.do?contestYear=2025) |
| 국무총리상 | 부엉이들 — 아울러. 행정처분·HACCP 정보 등을 활용한 매장 운영 준수 지원 | 섬루션 — SUM:BUOY. AI, GPS, LoRa 등을 활용한 해양쓰레기 수거·해상안전 부표. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) · [작품 자료](https://www.data.go.kr/tcs/eds/ctm/selectContestDataList.do?contestYear=2025) |
| 행안부장관상 | 플라트 — 미술활동 기반 AI 발달지연 선별 | 완드 — PatSol. 특허데이터를 기반으로 지식재산권 검색·작성 지원. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) · [작품 자료](https://www.data.go.kr/tcs/eds/ctm/selectContestDataList.do?contestYear=2025) |
| 중기부장관상 | 가이드 — 교통·배경지도 정보를 활용한 AI 점자지팡이 스티커 | E-CUBE — 환경·기상 데이터를 활용한 침수예보 투수블록. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) · [작품 자료](https://www.data.go.kr/tcs/eds/ctm/selectContestDataList.do?contestYear=2025) |
| 장려상 | 디탭 — Factory E-DNA. 공장 전력·탄소 관리 | 루센트블록 — 소유. 상가·공실 관련 데이터 활용. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) · [작품 자료](https://www.data.go.kr/tcs/eds/ctm/selectContestDataList.do?contestYear=2025) |

2025년에는 화해글로벌과 케어닥이 별도 특별상인 행정안전부장관상도 받았다. [NIA 최종 결과](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835)

### 2024년 제12회 수상작 전체

| 상격 | 아이디어 기획 부문 | 제품·서비스 개발 부문 |
|---|---|---|
| 대통령상 | 지비티에스 — 쉬핑노트. 수출입 통관 진행 정보로 화물 실시간 추적 | 애프터레인 — Seedling. 병해충·기상·농약 정보로 산림양묘 병해충 예측. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) · [행안부 작품 설명](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1) |
| 국무총리상 | 잡생각 — 외국인 고용허가 및 채용 관련 종합서비스 | 씨라이프 사이언스랩 — 씨차트. 수산물 수출입 자료로 시장 분석·구매 지원. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) · [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1) |
| 행안부장관상 | 힐링하트 — 시각장애인 안마사 예약·고용 연결 | 별따러 가자 — 라이더 로그. 교통사고·과속방지턱 데이터와 포트홀 위험 안내. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) · [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1) |
| 중기부장관상 | 리에종 — 링컬처. 이동약자의 문화·여가 활동을 위한 무장애 정보 | 리버트리 — 데이터의 서재. 공공도서관·공문서 데이터의 내용 기반 검색. [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) · [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1) |
| 장려상* | XO — 조시미. 식품 성분과 개인별 질병 관련 위험 정보 제공 | 타이거 인공지능 — 타이거짐. 국민체력100·자세 이미지 기반 AI 자세교정. [XO 카드](https://www.data.go.kr/tcs/eds/ctm/selectContestData.do?contestId=40177) · [타이거짐 카드](https://www.data.go.kr/tcs/eds/ctm/selectContestData.do?contestId=40172) |

\* 2024년 마지막 두 팀은 NIA 결과 게시물에는 모두 우수상으로 기재됐고, 공공데이터포털 개별 카드와 행안부 시상계획에는 장려상으로 표시됐다. 위 표는 개별 수상작 카드의 표기를 따랐다. [NIA 결과](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) · [행안부 시상계획](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1)

### 2023년 제11회 수상작 전체

| 상격 | 아이디어 기획 부문 | 제품·서비스 개발 부문 |
|---|---|---|
| 대통령상 | 유어픽 — 실거래가·보증사고 정보 기반 부동산 사기 방지 RPA 및 안심거래점수 | 탈로스 — ANRISK. 국민건강·건강보험심사 정보 기반 뇌동맥류 위험 예측 AI. [행안부 3~4쪽](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1#page=3) |
| 국무총리상 | eye(i)쇼핑 — 시각장애인 맞춤형 AI 장보기 | 케이알지그룹 — 개런티즈. 금융기관 대출행태·도로명주소를 활용한 청년 대체보증금 서비스. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1#page=3) |
| 행안부장관상 | 굿내비게이션 — 우리, 광주. 지리·교통 데이터 기반 장애인 길 안내 | 팜커넥트 — 농업기상·단기예보 기반 AI 디지털트윈 스마트농업 플랫폼. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1#page=3) |
| 중기부장관상 | 일점사 — 병원 평가정보 기반 AI 협진 매칭 | 제브라 앤 시퀀스 — 과거사진·실종 통계를 이용한 AI 실종자 객체인식. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1#page=3) |
| 원장상 | InnoSafety Dream — 산업재해 현황·생활안전지도 기반 산업재해 종합서비스 | 린솔 — 기상청 단기예보 등을 활용한 정밀 강우 알림. 전국 본상 수상내역에 포함하되 대전시 추천작이라 별도 비교 분석에서 제외했다. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1#page=3) |

### 120분 대회에 특히 참고할 범정부 수상작

**SAFETY365, 돌쇠, Cichl**의 공통 구조는 사용자의 문서나 질문을 받아 관련 공공데이터를 찾고, 사용자가 바로 확인하거나 실행할 수 있는 결과물을 제공하는 것이다. [SAFETY365 작품 카드](https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003576998&fileDetailSn=1) · [돌쇠·Cichl 공식 설명](https://aigov.go.kr/promotion/notice/258)

이 구조는 데이터 범위를 한 기관이나 한 문서로 제한하면 120분짜리 시제품으로 축소해 볼 수 있다. **추정**이며, 해당 수상팀들이 120분 안에 완성했다는 의미는 아니다. [2026 범정부 수상내역](https://aigov.go.kr/promotion/notice/258)

---

## 1-6. 전국민 AI 경진대회·교육부·보건복지부

### 2026 전국민 AI 경진대회

여러 분야와 참가자 유형을 묶은 대회이므로 실제 AI 서비스 구현에 가까운 루키와 챔피언 부문을 중심으로 조사했다. [정부 공식 결과](https://www.korea.kr/news/policyNewsView.do?newsId=148977806)

| 부문 | 대상 수상팀·작품 | 구현 내용 |
|---|---|---|
| AI 루키 일반 | 벳츄원 | 입원 동물의 이상행동을 AI 에이전트가 감지·기록하고 수의사에게 알린다. [정부 발표](https://www.korea.kr/news/policyNewsView.do?newsId=148977806) |
| AI 루키 국내 AI | 동방의 소음 | 외국인 노동자의 행정서류 작성과 공공기관 상담을 지원한다. [정부 발표](https://www.korea.kr/news/policyNewsView.do?newsId=148977806) |
| AI 챔피언 일반 | SPOTCUE AI — AI 음악 연출 도우미 | 영상 장면에 어울리는 음악을 추천한다. [정부 발표](https://www.korea.kr/news/policyNewsView.do?newsId=148977806) |
| AI 챔피언 국내 AI | zkCohort — 보안 AI 공동 연구 플랫폼 | 민감한 원자료를 공유하지 않고 공동연구를 수행하는 플랫폼이다. [정부 발표](https://www.korea.kr/news/policyNewsView.do?newsId=148977806) |

루키 대회의 평가 항목은 도전성(창의성, 혁신성), 팀역량(추진성, 성장성), 실용성(실효성, 가치성)이다. 세부 점수는 미확인이다. [루키 대회 공식 설명자료 12쪽](https://file.aichallenge4all.or.kr/notices/1775442115263_인공지능_루키_대회_사업설명회_발표_자료.pdf#page=12)

**챔피언 대회 결선 심사 항목 원문**

| 대분류 | 세부 항목과 배점 |
|---|---|
| 타당성 | 구체성 10점, 논리성 10점. [결선설명회 7쪽](https://file.aichallenge4all.or.kr/notices/1787538750888_1._2026_인공지능_챔피언_대회_결선설명회_발표_자료.pdf#page=7) |
| 기술성 | 탁월성 20점, 혁신성 20점. [결선설명회 7쪽](https://file.aichallenge4all.or.kr/notices/1787538750888_1._2026_인공지능_챔피언_대회_결선설명회_발표_자료.pdf#page=7) |
| 시장성 | 실용성 20점, 성장성 10점. [결선설명회 7쪽](https://file.aichallenge4all.or.kr/notices/1787538750888_1._2026_인공지능_챔피언_대회_결선설명회_발표_자료.pdf#page=7) |
| 신뢰성 | 윤리성 5점, 안정성 5점. [결선설명회 7쪽](https://file.aichallenge4all.or.kr/notices/1787538750888_1._2026_인공지능_챔피언_대회_결선설명회_발표_자료.pdf#page=7) |

### 2026 AI 활용 전국 대학생 창업 해커톤

교육부·KERIS·한림대 등이 11월 19~20일 춘천에서 공동 개최했으며, 주제는 ‘AI(에듀테크)를 활용해 창업 아이디어를 발굴하라’였다. 교육, 관광·교통, 고령화, 골목상권, 재난·안전·환경 등 다섯 분야를 다뤘다. [대회 공고](https://cuee.snu.ac.kr/bbs/board.php?bo_table=sub5_1&wr_id=4782) · [결과 보도](https://www.thehallym.com/news/articleView.html?idxno=6591)

| 상격 | 팀과 분야 |
|---|---|
| 대상·한국교육학술정보원장상 | 우아한오리너구리 — 골목상권. [대회 결과](https://www.thehallym.com/news/articleView.html?idxno=6591) |
| 최우수상 | 손지들 — 고령화 분야. [대회 결과](https://www.thehallym.com/news/articleView.html?idxno=6591) |
| 우수상 | m-M-m — 고령화, 바통랩 — 교육. [대회 결과](https://www.thehallym.com/news/articleView.html?idxno=6591) |
| 특별상 | 살길, 링커스 — 재난·안전·환경, 됐어요!! 쌤 저도 닭됐어요!! — 교육. [대회 결과](https://www.thehallym.com/news/articleView.html?idxno=6591) |

개별 작품명·사용 데이터·AI 기술과 평가표 배점은 미확인이다.

### 2026 보건복지부 제1회 AI 해커톤 경진대회

12월 14일 개최된 부내 직원 대상 바이브코딩 행사다. 공개 시민 해커톤과 참가 조건이 달라 공공업무 자동화 및 심사표 참고 사례로 분리했다. [보건복지부 보도자료](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156793839&pWise=mSub&pWiseSub=C3)

| 심사 기준 원문 | 배점 |
|---|---:|
| 문제정의·혜택·실효성 | 30점. [복지부 공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |
| AI 혁신성 | 30점. [복지부 공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |
| 발표·시연 명료성 | 15점. [복지부 공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |
| 완성도 | 15점. [복지부 공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |
| 온라인 사전투표 점수 | 10점. [복지부 공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |

| 상격 | 팀·작품 |
|---|---|
| 대상 | 지침연구소 — 복지 지침 검색·안내와 지침 개정안 사이의 충돌 탐색. [공식 결과](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156793839&pWise=mSub&pWiseSub=C3) |
| 최우수상 | 레거시제거 — QR코드 당직 점검·실시간 상황 보고. [공식 결과](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156793839&pWise=mSub&pWiseSub=C3) |
| 우수상 | 칼퇴 비서, ALL IN, 삐용삐용 국감구조대 — 파일명 변경, 문서 내용 검색, 국정감사 관련 질의·답변 정리. [공식 결과](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156793839&pWise=mSub&pWiseSub=C3) |

### 추론

**추정 1. 지역 문제의 구체성이 강력한 차별점이 된다.**

제주 전통직종, 울산의 버스 운행, 부산 두리발, 대구 심야 퇴근자처럼 대상 지역의 실제 상황이 서비스 설계에 들어간 수상작이 반복적으로 확인된다. [제주](https://9oormthon.goorm.io/3484e699-7fb0-80b1-abad-d8414b6f656e) · [울산](https://dhnews.co.kr/news/view/1065589922169091) · [부산](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) · [대구](https://biz.heraldcorp.com/article/10951321)

**추정 2. 지역의 서로 다른 두 정보를 연결하는 것만으로도 충분히 좋은 아이디어가 될 수 있다.**

두리발 수요와 무장애시설, 선박 운항과 조류, 공공기관 지침과 사용자 문서를 결합한 사례가 근거다. [DIVE 2026](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) · [범정부 수상작](https://aigov.go.kr/promotion/notice/258)

**추정 3. AI가 생성한 결과를 사용자가 바로 행동으로 옮길 수 있을수록 짧은 시연에 유리하다.**

일정표, 체크리스트, 서류 초안, 신청서, 지도 위 개선 우선순위처럼 결과물의 쓰임새가 명확한 서비스가 여러 대회에서 수상했다. [청도](https://sports.donga.com/region/article/all/20261106/134978492/1) · [제주](https://9oormthon.goorm.io/3484e699-7fb0-8067-9df6-c27c5a292d3b) · [서울관광](https://sto.or.kr/press/16911_/16911)

### 확인 못 한 것

- 대구 드래프톤의 최종 적용 배점과 전체 수상팀.
- 2026 서울 야간경제 해커톤 최종 수상작 및 본선 배점.
- 2025 새싹 해커톤 대상 외 모든 수상팀의 작품명과 기술.
- 구름톤 및 구름톤 유니브의 기수별 공식 평가표 전체.
- Junction Asia, DIVE, 해커그라운드의 모든 세부 심사 배점.
- 전국민 AI 경진대회의 모든 세부 트랙 수상작.
- 교육부·KERIS 수상팀의 개별 서비스명과 실제 사용 모델.
- 보건복지부 직원 해커톤의 정확한 물리적 개최 장소.

---

# 2. 2~6시간 초단기·바이브코딩 해커톤에서는 무엇을 만들고 무엇이 수상했나?

### 요약

**가장 직접적으로 참고할 사례는 서울의 루트임팩트 AI 임팩트 프로젝트 해커톤이다.**

참가자가 두 명인 팀이 2시간 동안 Replit으로 지역 돌봄 서비스를 만들었으며, 실제 봉사 경험에서 발견한 문제로 최우수상을 받았다. [루트임팩트 공식 발표](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640)

해외에서는 2시간 안에 AI 기반 걸음 수 게임, 다국어 정신건강 대화 서비스, 자율주행 시뮬레이션, 협업형 스무고개 등이 수상했다. [유타 참가 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) · [버클리 수상작](https://claude-hackathon-berkeley.devpost.com/project-gallery) · [NVIDIA·Vercel 우승자](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi)

### 근거(출처 포함)

## 2-1. 실제 2~6시간 안팎으로 확인된 사례

### ★ 서울 루트임팩트 AI 임팩트 프로젝트 해커톤 — 2시간

2026년 서울 성수동 헤이그라운드에서 33명, 16팀이 돌봄·환경·로컬을 주제로 Replit 기반 바이브코딩을 진행했다. [주최 측 발표](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640)

**심사 기준 원문**

- 사회 문제 정의의 구체성
- AI 활용 기술 구현 완성도
- 지속 및 확장 가능성

세부 배점은 미확인이다. [공식 결과](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640)

| 순위 | 팀·서비스 | 해결 대상 |
|---|---|---|
| 최우수 | **마실** | 장기요양제도의 사각지대에 놓인 어르신을 장보기·약국 방문·전구 교체 등을 도울 동네 청년과 연결한다. [주최 측 발표](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 2위 | 메디심 | 교통약자 관점에서 의료·복지 인프라 사각지대를 지도에 표시하는 대시보드. [더버터](https://slv.thebutter.org/news/articleView.html?idxno=3133) |
| 3위 | 그린 캠퍼스 | 주말 대학가에 쌓이는 쓰레기 문제를 대학생 단기 아르바이트 매칭으로 해결. [더버터](https://slv.thebutter.org/news/articleView.html?idxno=3133) |

마실팀은 성동구·광진구 일대에서 3년간 폐지 수거 어르신을 도왔던 청년 두 명이 구성했다. 제도 밖 돌봄 공백을 지역 공동체로 채운 아이디어가 심사위원의 높은 평가를 받았다. [공식 심사평](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640)

**주의할 차이점**은 Replit이라는 AI 제작 도구를 사용했다는 사실까지 확인되며, 돌봄 서비스 내부에 AI 추천 모델이 실제 탑재됐는지는 미확인이라는 점이다. [서비스 제작 방식](https://slv.thebutter.org/news/articleView.html?idxno=3133)

### Build with TRAE — 3시간 30분

| 항목 | 확인 내용 |
|---|---|
| 우승작 | 3인 팀의 **Wigent**. 사용자가 주제를 입력하면 PM 에이전트가 전문가 에이전트를 구성해 실시간 토론을 진행한다. [우승팀 후기](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) |
| 시간 사용 | 210분 중 약 90분을 요구사항·구조 설계에 쓰고 실제 코딩은 약 120분 진행했다. [우승팀 기록](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 심사 | 수상자 후기에 따르면 AI가 공개 URL을 심사한 뒤 전체 코드 제출과 사람 심사가 진행됐다. 공식 세부 배점은 미확인. [우승팀 후기](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 구현 기술 | 동적 AI 에이전트 생성, 역할별 참여·퇴장, 실시간 SSE 출력, 병렬 개발. [공동 개발자 후기](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) |

### 2026 서울 토이톤 — 5시간

피지컬 AI를 주제로 42개 팀이 참가했으며, 41개 실물 결과물이 제작됐다. 첫 심사는 데모 영상과 발표자료를 활용했고, 본선은 팀당 3분 실물 시연이었다. [벤처스퀘어](https://www.venturesquare.net/1111537/)

| 상격 | 팀·작품 | 기능 |
|---|---|---|
| 1위 | 지구를 지켜라 — 댕댕이 블래스터 | 자이로 센서를 이용한 실물 스마트건과 화면 속 게임의 실시간 연동. [결과 기사](https://www.venturesquare.net/1111537/) |
| 2위 | 안티터틀 | 목과 머리 각도를 감지해 거북목 자세가 지속되면 알림을 보내는 웨어러블. [결과 기사](https://www.venturesquare.net/1111537/) |
| 3위 | DEVICENET | 온열질환·낙상·위험구역 이탈 등을 감지하는 스마트 헬멧. [결과 기사](https://www.venturesquare.net/1111537/) |

심사 항목 원문은 **창의성, 완성도, 디자인, 사업성**이며 개별 배점은 미확인이다. [심사 과정](https://www.venturesquare.net/1111537/)

### 미국 Utah’s Shortest Hackathon — 2시간

2025년 유타 행사에는 개인 또는 2인 팀이 참가할 수 있었고, 16시에 시작해 18시부터 데모를 진행했다. [참가자 전체 회고](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon)

평가 기준 원문은 **“innovation, functionality, and presentation”**이다. [참가 후기의 대회 규칙](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon)

| 순위 | 참가자 | 구현 내용 |
|---|---|---|
| 1위 | Jake | 걸음 수 목표를 달성하면 AI가 새로운 사건과 미션을 생성하고 캐릭터를 보여주는 게임. [후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 2위 | Beric | 두 개의 마이크로컨트롤러에서 실행되는 채팅 앱. [후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 3위 | Nate | 참가자가 단서를 제출하면 AI가 힌트를 생성하고 모두가 정답을 맞히는 스무고개. 실제 다중 사용자 데모에 성공했다. [후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |

### 미국 UC Berkeley Claude Speedrun Hackathon — 2시간

2025년 4월 30일 개최됐고, 새 프로젝트 제작과 Claude 사용, GitHub 저장소 및 데모 영상 제출을 요구했다. [공식 Devpost](https://claude-hackathon-berkeley.devpost.com/)

심사 기준 원문은 **“Creativity & Novelty”**다. Claude를 얼마나 잘 통합했는지도 평가에 반영한다고 공지했다. [공식 심사 기준](https://claude-hackathon-berkeley.devpost.com/)

| 순위 | 팀원·작품 | 구현 내용 |
|---|---|---|
| 1위 | Shan Vijay — **Saathi** | 인도 문화적 배경을 반영해 여러 인도 언어와 혼합 언어로 대화할 수 있는 정신건강 동반자 서비스. Claude, Lovable, SarvamAI 사용. [수상작 페이지](https://devpost.com/software/saathi-aj0137) |
| 2위 | Sanjay Amirthraj — APInspect | 바이브코딩 서비스의 API 보안 문제를 확인하도록 돕는 AI 도구. [수상작 페이지](https://devpost.com/software/apinspect) |
| 3위 | 미확인 | 공개 수상작 갤러리에서는 수상 표시가 있는 두 작품을 확인했다. [전체 갤러리](https://claude-hackathon-berkeley.devpost.com/project-gallery) |

### 미국 Bitcoin++ AI Turbo Hackathon — 2시간

2025년 3월 11일 미국 오스틴에서 14시 개발 시작, 16시 제출, 16시 15분부터 팀당 최대 3분 동안 전시 방식으로 심사했다. [공식 시간표](https://turbo.devpost.com/)

심사 기준의 원문 대분류는 **Routine Difficulty, Routine Execution, General Effect**였다. 아이디어의 난도와 영향력, 실제 구현·작동 여부, 발표와 주제 적합성을 살폈다. [공식 기준](https://turbo.devpost.com/)

| 상격 | 작품 | 내용 |
|---|---|---|
| 종합 1위 | BitDoom | 비트코인 요소를 결합한 멀티플레이 게임. [수상작](https://devpost.com/software/bitdoom) |
| 종합 2위 | Core Explorer | Bitcoin Core 저장소의 변경 검토 과정을 보여주는 서비스. [수상작](https://devpost.com/software/core-explorer) |
| 종합 3위 | Credbitscore.com | 비트코인 주소를 대상으로 점수를 산출하는 서비스. [수상작](https://devpost.com/software/bitscore) |
| Best use of AI | Code Controller | AI 개발 에이전트를 활용하는 도구. [수상작](https://devpost.com/software/code-controller) |

### 미국 NVIDIA × Vercel — 2시간

Jerry Jiang과 Georg von Manstein 두 명이 CARLA 기반 자율주행 학습 시뮬레이션을 iPad에서 작동하도록 구현해 1위를 차지했다고 밝혔다. 사용자가 속도와 차간거리 등의 값을 변경하면 차량의 행동 변화가 나타나는 방식이었다. [우승 당사자 후기](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi)

공식 심사표와 다른 순위는 미확인이다.

---

## 2-2. 요청한 행사 가운데 실제 개발 시간이 더 길거나 정확한 시간이 미확인인 사례

### 랄프톤(Ralphthon) 서울

2026년 3월 29일 서울 제2회 대회의 우승자 이선민은 1인 팀으로 **Polysona**를 만들었다. 명세 작성 2시간과 자동 구현 5시간 동안 수작업 개입 없이 우승했다고 밝혔다. [대회 페이지](https://luma.com/v68q8un9) · [우승자 후기](https://kr.linkedin.com/posts/lilmgenius_천하제일-ai-다룸겨루기-대회-우승한-ssultxt-2026년-3월-activity-7445243631172739072-wTGx) · [GitHub](https://github.com/LilMGenius/polysona)

Polysona는 AI 에이전트의 페르소나를 추출·활용하는 프로젝트다. [프로젝트 저장소](https://github.com/LilMGenius/polysona)

앞선 서울 랄프톤 공식 페이지의 평가 항목에는 다음 문구가 있었다. [제1회 평가 기준](https://luma.com/vacarl0x)

- “코딩 에이전트를 얼마나 잘 사용했는가”
- “AI가 빠르게 발전하고 있는 이 트렌드를 잘 활용했는가.”
- 비즈니스 임팩트

제2회에 같은 평가표가 그대로 적용됐는지는 미확인이다.

### 패스트캠퍼스 Fast Builderthon 2026

공식 보도에서 심사를 **기술, 제품, 시장** 세 부문으로 나눠 진행한다고 설명했다. [지디넷코리아](https://zdnet.co.kr/view/?no=20260113082719)

| 상격 | 팀·작품 | 내용 |
|---|---|---|
| 대상 | 스톤즈랩 — **Trust** | 바이브코딩을 사용하는 개발자에게 보안 점검 결과를 제공하는 서비스. [대상팀 상세 후기](https://imjaden.tistory.com/79) |
| 2위 | 이류인생 — Parallel | 작가의 시나리오 구성을 돕는 멀티에이전트 서사 제작 도구. [대상팀이 기록한 수상 결과](https://imjaden.tistory.com/79) |
| 3위 | 코사이언티스트 — 오마카쌤 | 개발자의 GitHub 프로젝트를 분석하고 맞춤형 학습과 실습을 제안한다. [현장 후기](https://imjaden.tistory.com/79) |

대상팀은 본선 27팀이 약 18시간 동안 서비스를 출시했다고 회고했다. 따라서 2시간 대회의 구현 범위를 산정할 때는 보조 사례로 활용해야 한다. [대상팀 후기](https://imjaden.tistory.com/79)

### AWS Community Hackathon Seoul 2026

2026년 10월 9일 AWS Korea에서 열린 행사로, 개발은 오전 10시부터 오후 5시까지였고 점심시간에도 개발할 수 있었다. 1차 발표·데모는 4분이었다. [공식 행사 안내 및 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10)

**공식 심사 항목 원문**

1. 문제 정의와 필요성
2. AI 판단과 해결 방식
3. 작동하는 결과물
4. 검증과 개선
5. 사업성 및 도입 가능성
6. Codex 활용 과정

세부 배점은 행사 페이지에서 미확인이다. [공식 평가 안내](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10)

| 트랙·순위 | 팀·작품 | 핵심 기능 |
|---|---|---|
| 안전 1위 | 삐뽀삐뽀 — 전조(JEONJO) | 참가자·운영자·응급구조사 역할을 수행하는 AI 에이전트로 현장 운영 조건을 비교하는 3D 시뮬레이션. [운영자 결과 발표](https://kr.linkedin.com/posts/junho-kong_10월-9일-aws-korea에서-진행한-community-hackathon-activity-7514724532536999936-ryQX) |
| 안전 2위 | 짚불 — Zipbul | LiDAR 공간지도와 현장 영상을 연결해 위험 후보의 위치와 원본 근거를 확인한다. [수상 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 안전 3위 | 글로벌SF똑똑이개발자 | 응급실 수용 가능 여부를 확인하는 음성 에이전트 제안. [수상 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 일상 1위 | 생일파티 — VIDEX | 시각장애인·저시력자를 위한 장애물·제품·글자 인식 AI 안경 시제품. [수상 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 일상 2위 | Hani — HaniSOAP | 진료 대화를 차트 초안으로 정리하고 원문을 확인하는 기능. [수상 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 일상 3위 | LocalLens | 일정과 생활패턴, 교통, 주거비를 결합해 개인에게 맞는 동네를 찾는다. [수상 결과](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |

### ‘166명이 모여 하루 만에 AI 서비스 29개’ 행사

해당 기사는 2026년 **7월 14일 보도**됐으며 실제 행사는 **6월 27일** 서울 AI 허브에서 열린 커서 해커톤 서울 Vol.3이다. [머니투데이 원문](https://www.mt.co.kr/future/2026/07/14/2026071411070261121)

| 항목 | 조사 결과 |
|---|---|
| 결과물 | 166명이 참여해 29개 서비스 시제품을 개발했다. 5팀이 우수 프로젝트로 선정됐다. [머니투데이](https://www.mt.co.kr/future/2026/07/14/2026071411070261121) |
| 확인된 수상작 | 서울 AI 허브 특별상 **받을지도** — AI 기반 복지 추천 서비스. [머니투데이](https://www.mt.co.kr/future/2026/07/14/2026071411070261121) |
| 특별상 평가 | 공공성과 성장 가능성. 세부 배점 미확인. [머니투데이](https://www.mt.co.kr/future/2026/07/14/2026071411070261121) |
| 기타 프로젝트 | 이거가요?, 골든라우트 등 발표 프로젝트를 확인했다. 개별 상격 미확인. [행사 기록](https://welaunch.kr/post/welaunch/RyHDZcmBsO1rao5ocoNw) |

### 동명대 120분 개러지 해커톤

동명대가 2026년 7월 공개한 창업 몰입 캠프의 개러지 해커톤은 120분 동안 사업 문제를 정의하고 비즈니스 모델을 구체화한 뒤 모의투자를 진행하는 프로그램이었다. [동명대 공식 발표](https://ms.tu.ac.kr/s-tartup/sub05_08.do?articleNo=155824&mode=view)

실제 120분 안에 AI 애플리케이션을 개발·배포한 수상 사례는 미확인이다. [동명대 공식 발표](https://ms.tu.ac.kr/s-tartup/sub05_08.do?articleNo=155824&mode=view)

---

## 2-3. 프롬프톤과 원티드·인프런·당근·토스 관련 사례

### 2026 서울관광 프롬프톤

**대전 방문객 대상 서비스를 만든다면 가장 추천하는 참고 대회다.**

개인 또는 1~3인 팀으로 참가해 24시간 안에 라이브 시연 가능한 웹·앱·에이전트를 완성하는 행사였으며, 발표와 라이브 시연에 팀당 3분을 부여했다. [공식 홈페이지](https://prompt2026.sto.or.kr/)

| 본선 심사 항목 원문 | 배점 |
|---|---:|
| 실제 구동 및 완성도 | 35점. [공식 평가표](https://prompt2026.sto.or.kr/) |
| 인수 적합성 | 30점. [공식 평가표](https://prompt2026.sto.or.kr/) |
| 기술 활용도 | 20점. [공식 평가표](https://prompt2026.sto.or.kr/) |
| 보안 및 안정성 | 15점. [공식 평가표](https://prompt2026.sto.or.kr/) |

| 상격 | 팀·작품 | 기능 |
|---|---|---|
| 최우수상 | 외국인전략팀 — **Seoul Ready** | 국적, 카드, 도착 일시, 숙소, 방문지를 받아 개인별 준비 체크리스트를 만들고 공식 근거와 기준 날짜를 표시한다. [서울관광재단](https://sto.or.kr/press/16911_/16911) |
| 우수상 | 9생활관 — 까치발 | 공식 출처와 비짓서울·관광 MCP 데이터를 비교해 오래되거나 잘못된 관광정보를 찾아낸다. [서울관광재단](https://sto.or.kr/press/16911_/16911) |
| 우수상 | Synerge-Lab — 서울스텝 | 수상 및 작품명 확인. 세부 기능 미확인. [서울관광재단](https://sto.or.kr/press/16911_/16911) |
| 장려상 | 플랜비 — 서울스토리, Elipair — Re:Seoul, 흑마 — Seoul EventFlow AI | 마지막 작품은 명소·행사 정보를 연계해 시간과 공간 조건에 맞는 여행 코스를 생성한다. [서울관광재단](https://sto.or.kr/press/16911_/16911) |

### 2024 서울 프롬프톤

| 상격 | 수상 내용 |
|---|---|
| 대상 | 목소리로 GO팀의 **디지털 소외 계층을 위한 버스 예매 서비스**. 음성 인식으로 고령자의 버스 예매를 돕고 가독성 높은 화면을 제공한 점이 좋은 평가를 받았다. [전자신문](https://www.etnews.com/20240712000185) |
| 최우수상 | 정책 비전 AI 서비스, 제안요청서 프롬프트. 각각 맞춤 정책 검색·신청 지원과 행정문서 작성·평가 지원에 활용됐다. [전자신문](https://www.etnews.com/20240712000185) |

공모 주제는 프롬프트 템플릿 제작과 LLM 기반 공공서비스 개발이었다. 정확한 현장 코딩 시간 및 항목별 배점은 미확인이다. [서울시 공고](https://news.seoul.go.kr/gov/archives/557340)

### 2026 원티드랩·숙명여대 빅데이터 프롬프톤

원티드 LaaS의 샌드박스에서 프롬프트 설계, 데이터 연동, 테스트를 활용했으며, 평가 기준은 **기획력, 완성도, 확장성**이었다. [지디넷코리아](https://zdnet.co.kr/view/?no=20260211085119)

| 상격 | 팀·수상작 |
|---|---|
| MVP READY상 | 다 아라쓰 — 실시간 경기 데이터 기반 야구 입문용 AI 해설위원. [결과 기사](https://zdnet.co.kr/view/?no=20260211085119) |
| 데이터 활용 우수상 | 일석삼조 — 외부 API 기반 맞춤형 콘텐츠 매니저. [결과 기사](https://zdnet.co.kr/view/?no=20260211085119) |
| AI 활용 우수상 | 프롬프톤즈 — RAG 기반 사회과학 답안 채점 튜터. [결과 기사](https://zdnet.co.kr/view/?no=20260211085119) |
| 인사이트상 | 트리플J — 데이터 기반 역할 추천 서비스 팀플링. [결과 기사](https://zdnet.co.kr/view/?no=20260211085119) |

다른 기업 관련 공개 자료의 확인 범위는 다음과 같다.

| 기업 | 확인 결과 |
|---|---|
| 원티드 | 2023년 공개 프롬프톤의 하이어뷰 AI 맞춤 면접 사례가 있지만 3주 과정이었다. [원티드 공식 발표](https://blog.wantedlab.com/news/230821) |
| 인프런 | 외부 기업 해커톤 관련 콘텐츠는 확인했다. 자체 주최 공개 2~6시간 수상작은 미확인. [관련 게시물](https://biz.inflearn.com/blogs/10386) |
| 당근 | 관련 공개 교육·워크숍 자료는 확인했다. 요청 조건을 만족하는 외부 공개 초단기 수상작은 미확인. [관련 행사 자료](https://www.sbvacorp.com/ko/press/29?page=1) |
| 토스 | 2026 앱인토스 바이브코딩 챌린지는 8월 3~26일 진행된 장기 형식이었다. 공개 2~6시간 수상작은 미확인. [공식 안내](https://toss.im/apps-in-toss/blog/2608_vibecoding_challenge) |

### 추론

실제 2시간 수상 사례에서 특히 참고할 점은 **입력과 결과의 관계가 즉시 보이는 기능**이다.

| 사례 | 입력 | 화면에서 확인되는 변화 |
|---|---|---|
| 마실 | 일상 도움 요청 | 지역 청년과 연결. [공식 결과](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 유타 1위 | 걸음 수 | 새로운 AI 미션과 캐릭터. [참가 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 유타 3위 | 참가자 단서 | AI 힌트, 정답, 점수. [참가 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| NVIDIA·Vercel 1위 | 차량 속도·거리 설정 | 시뮬레이션 차량 움직임의 변화. [우승 후기](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi) |
| Berkeley 1위 | 언어와 상황 | 문화와 언어에 맞춘 대화 결과. [Devpost](https://devpost.com/software/saathi-aj0137) |

**추정.** 대전에서도 심사위원이 직접 조건 하나를 바꾸고 다른 결과를 확인할 수 있도록 설계하면 작동 완성도와 전달력을 동시에 증명하는 데 유리하다. [유타 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) · [토이톤 심사 방식](https://www.venturesquare.net/1111537/)

### 확인 못 한 것

- 국내 공개 행사에서 120분 개발·영상·설명 작성까지 전 과정을 분 단위로 기록한 수상 후기.
- 커서 해커톤 서울 Vol.3의 실제 순수 개발 시간과 전체 5개 우수팀 명단.
- 동명대 개러지 해커톤의 작동 시제품 수상작.
- 인프런·당근·토스의 조건에 맞는 공개 미니 해커톤 수상작.
- 일부 해외 수상작은 공식 결과 대신 당사자 후기를 통해 확인했으므로 공식 심사표와 심사위원별 점수는 미확인이다.

---

# 3. 심사에서 통하는 요소는 무엇인가?

### 요약

대전 대회의 네 평가 항목에 가장 잘 대응하는 전략은 다음과 같다.

| 대전 평가 항목 | 배점 | 제안하는 핵심 증거 |
|---|---:|---|
| 대전 문제 적합성 | 30 | 대전에서 실제 문제가 발생했다는 공식 자료와 해당 조건이 반영된 실행 결과. [대구 대상 사례](https://biz.heraldcorp.com/article/10951321) |
| 작동 완성도 | 30 | 입력부터 결과까지 끊김 없는 실행, 다른 입력의 재실행, 예외 처리. [청도](https://hackersground.kr/hackathon/) · [서울관광](https://prompt2026.sto.or.kr/) |
| AI 활용 창의성 | 25 | AI가 어떤 정보를 이해·판단·생성하며 그 결과가 사용자에게 어떤 가치를 주는지 설명. [구름톤 16기](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| 전달력 | 15 | 한 문장 문제 정의, 실제 화면 중심의 짧은 시연, 명확한 결과 비교. [새싹 해커톤](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks) |

대전의 배점은 질문에서 제공한 공식 자료를 사용했고, 세 번째 열은 다른 대회에 근거한 제안이다.

### 근거(출처 포함)

## 3-1. 대전 문제 적합성 30점

| 사례 | 실제로 평가받은 요소 |
|---|---|
| 서울 마실 | 장기간 봉사활동으로 발견한 구체적 생활 문제와 제도 밖 돌봄 공백을 동네 청년으로 연결한 아이디어가 호평받았다. [주최 측 심사평](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 부산 DIVE | 공공·민간 자료를 연결해 실제 교통약자 접근성을 개선할 지역과 순서를 보여준 점이 높게 평가됐다. [심사평 보도](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) |
| 울산 U-로드 | 교통약자의 이동 단절 문제를 해결한다는 공공성과 구현 가능성이 좋은 평가를 받았다. [울산테크노파크](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) |
| 인천대·울산대 물범고래 | 기존 울산 버스 서비스와 연계하고 이용 접근성을 개선할 수 있다는 점이 평가받았다. [인천대 심사 결과](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |

**대전 적용 제안**

발표 첫 문장에 지역, 사용자, 문제가 발생하는 순간을 포함한다.

> 대전역에 밤 11시 40분에 도착한 방문객이 유성온천역까지 지하철을 탈 수 있는지 바로 판단하기 어렵습니다.

이 예시의 지역적 배경은 대전시의회의 심야 교통 관련 문제 제기와 대전교통공사 운행 자료로 뒷받침할 수 있다. [대전시의회](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=) · [교통공사 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx)

## 3-2. 작동 완성도 30점

청도 해커톤은 배포된 서비스를 필수 제출물에 포함했고, 서울관광 프롬프톤은 실제 구동 및 완성도에 35점을 부여했으며, 새싹 해커톤은 구현 완성도와 시연역량에 합계 40점을 부여했다. [청도](https://hackersground.kr/hackathon/) · [서울관광](https://prompt2026.sto.or.kr/) · [새싹 평가표](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png)

구름톤 16기 대상팀은 외부 API 지연이 발생했을 때도 시연이 이어지도록 대체 동작을 구현했다. [삼춘한수 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)

또한 2026년 cmux × AIM 해커톤에 심사위원으로 참여한 이선민은 자신의 예선 평가에서 유일하게 만점을 준 팀이 최종 우승했고, 해당 서비스가 상용 제품에 가까울 만큼 바로 사용할 수 있어 높은 점수를 줬다고 밝혔다. 개인 심사위원의 평가 경험이라는 한계가 있다. [심사위원 직접 후기](https://kr.linkedin.com/posts/lilmgenius_해커톤-우승자를-점친-랄프톤-1위의-심사-썰-약-300명미참-activity-7459538632295714816-bXQD)

**대전 적용 제안**

다음 네 가지가 실행되는 상태를 완성의 기준으로 삼는다.

- 정상 입력에서 정상 결과가 나온다.
- 조건을 바꾸면 계산 결과도 바뀐다.
- 잘못된 입력에는 수정 안내가 나온다.
- AI나 인터넷 연결 실패 시에도 확인 가능한 정보와 오류 원인이 표시된다.

## 3-3. AI 활용 창의성 25점

| 수상작 | AI의 구체적인 역할 |
|---|---|
| 삼춘한수 | 간단한 시니어 경험 설명을 제주 현지 체험 자료와 결합해 강의계획으로 변환한다. [공식 전시관](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| 소랑소랑 | 어르신 음성을 텍스트로 변환하고 어린이가 읽을 수 있는 동화로 각색한다. [공식 전시관](https://9oormthon.goorm.io/1754e699-7fb0-8099-93d7-c3dfd4cd591e) |
| 돌쇠 | 학교 사업계획서와 법령을 비교해 누락·보완 사항을 확인한다. [행안부 결과](https://aigov.go.kr/promotion/notice/258) |
| Seoul Ready | 외국인 여행객의 조건별로 실제 필요한 준비 항목을 골라 근거와 날짜를 제공한다. [서울관광재단](https://sto.or.kr/press/16911_/16911) |
| 비서실 | 흩어진 메일과 메시지를 해석하고 할 일과 답장 초안을 원문 근거와 함께 제시한다. [청도 수상 보도](https://sports.donga.com/region/article/all/20261106/134978492/1) |

**대전 적용 제안**

AI와 일반 프로그램의 역할을 구체적으로 분리하면 심사위원에게 설명하기 쉽다.

| 처리 과정 | 적절한 담당 |
|---|---|
| “기차가 15분 늦었고 유성 쪽 호텔로 가고 싶어요” 해석 | AI 자연어 이해. 유사 사례는 개인 조건을 해석하는 [Seoul Ready](https://sto.or.kr/press/16911_/16911) |
| 목적지와 예상 도착 시각 추출 | AI 구조화 출력. 유사 사례는 문서에서 업무를 추출하는 [비서실](https://sports.donga.com/region/article/all/20261106/134978492/1) |
| 막차와 환승 가능 시간 비교 | 검증 가능한 일반 프로그램 계산. [공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| 이용자 언어에 맞는 이유·대안 설명 | AI 생성과 원본 근거 표시. [공공데이터 AI 에이전트 수상 사례](https://aigov.go.kr/promotion/notice/258) |

## 3-4. 전달력 15점

새싹 해커톤 본선 현장에서는 심사위원이 포스터와 실행 화면을 가까이에서 비교하며 질의했다. 대상팀도 첫 시연의 문제를 개선한 경험을 별도로 언급했다. [현장 기록](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks) · [대상팀 인터뷰](https://dacon.io/competitions/official/236642/talkboard/415987)

토이톤의 경우 예선에서 데모 영상과 발표자료를 평가하고 본선에서 실제 3분 시연을 진행했다. [결과 기사](https://www.venturesquare.net/1111537/)

**대전 적용 제안**

시연을 다음 순서로 구성한다.

1. 누가 어떤 상황에서 불편한지 설명한다.
2. 실제 입력을 한다.
3. AI가 이해한 조건을 보여준다.
4. 결과가 나온다.
5. 조건 하나를 바꿔 결과가 달라지는 것을 보여준다.
6. 데이터 출처와 한계를 보여준다.

### 추론

대전 문제 적합성과 작동 완성도의 합계가 60점이라는 사용자 제공 배점을 고려하면, 구현 시간이 부족할 때는 **지역 데이터의 정확성과 핵심 기능의 작동을 가장 먼저 확보하는 전략**을 추천한다.

수상자 후기를 보면 대상 사용자 범위를 무조건 좁히는 접근에도 한계가 있다. 구름톤 16기 비수상팀은 도보 여행자에 한정한 대상 설정을 넓히고 서비스를 더 다양하게 활용할 수 있었으면 좋겠다는 심사 피드백을 받았다고 기록했다. [참가팀 후기](https://www.parksol.store/entry/제주-구름톤-16기-후기)

따라서 **구현 기능은 좁게 유지하고, 해당 문제가 다른 사용자에게도 확장될 수 있다는 점은 설명에서 보여주는 방식**이 합리적이라고 판단한다. [대상팀 범위 축소 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) · [비수상팀 심사 피드백](https://www.parksol.store/entry/제주-구름톤-16기-후기)

### 확인 못 한 것

- 수상작과 비수상작 전체의 점수 및 항목별 평균 차이.
- 심사위원이 실제 평가에서 각 요소에 부여한 비공개 점수.
- 대전 대회 심사위원 개개인의 선호도.

위 분석은 공개 심사표, 수상 결과, 심사평과 당사자 후기에서 도출한 정성적 추론이다.

---

# 4. 1~3인이 120분 안에 끝내려면 범위를 어떻게 설정해야 하나?

### 요약

**추천 구현 범위는 사용자 유형 1개, 입력 화면 1개, 핵심 AI 처리 1개, 결과 화면 1개다.**

대전 대회에서는 15시 45분까지 최초 실행 결과를 확보하고, 16시 20분부터 새로운 기능 추가를 중단하는 일정을 권한다. 이는 아래 실제 사례를 기반으로 설계한 **권장안**이다. [유타 2시간 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) · [구름톤 대상 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)

### 근거(출처 포함)

## 4-1. 실제 참가팀의 시간 사용

| 행사 | 실제 시간 기록 | 결과 |
|---|---|---|
| 루트임팩트 | 2인 팀, 전체 120분. 문제 정의·개발에 사용한 세부 시간은 미확인. | 마실 최우수상. [공식 발표](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 유타 | 개인 참가자가 약 15분 만에 React 앱을 실행하고 약 5분 뒤 Supabase 입출력을 연결했다. 30분을 남기고 추가 지표와 작동본 저장에 집중했다. | 편두통 기록 앱 완성. 수상작은 아님. [참가 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| TRAE | 3인 팀, 총 210분. 요구사항 설계 약 90분, 실제 구현 약 120분. | Wigent 우승. [수상팀 회고](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| NVIDIA·Vercel | 2인 팀, 전체 120분. iPad 시뮬레이션과 v0 데모 사이트 제작. | 1위. [우승자 후기](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi) |
| 청도 | 집중 개발 120분, 60분, 70분으로 분할하고 최종 개발 전에 1차 제출·검수. | 23개 팀 결과물 제출. [시간표](https://hackersground.kr/hackathon/) · [결과](https://sports.donga.com/region/article/all/20261106/134978492/1) |
| 토이톤 | 참가자 후기에 따르면 11시 30분~16시 30분 사이 구현·발표자료·영상을 모두 제작했다. | Photo to IP 구현에 성공했으나 예선 탈락. [참가 후기](https://datapopcorn.ai/blog/toython-physical-ai-hackathon-review) |

## 4-2. 성공 패턴

| 성공 패턴 | 실제 근거 | 대전 적용 |
|---|---|---|
| 먼저 출력 형태 결정 | TRAE 우승팀은 요구사항과 API 구조를 먼저 합의하고 병렬 개발했다. [후기](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) | 어떤 결과 카드가 나오면 성공인지 시작 직후 결정한다. |
| 핵심 동작 우선 | 삼춘한수팀은 양방향 플랫폼·음성인식·탐색 기능을 줄이고 등록 화면에 집중했다. [후기](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) | 로그인, 회원관리, 관리자 페이지는 제외한다. |
| 초반부터 실행 확인 | 유타 참가자는 약 20분에 데이터 입출력을 연결했다. [후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) | 기본 디자인보다 첫 AI 응답과 화면 연결을 우선 확인한다. |
| 시연 가능한 버전 보존 | 유타 참가자는 진행 중 계속 작동 버전을 저장했다고 밝혔다. [후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) | 핵심 기능 완성 시점과 제출 직전에 복구할 수 있는 버전을 남긴다. |
| 빠른 배포 시도 | 구름톤 17기 대상팀은 초반 배포와 현장 검증 경험을 공유했다. [개발자 회고](https://www.minyeongkim.dev/posts/goormthon-jeju-17) | 배포가 필요하다면 기본 화면 단계에서 배포 경로부터 확인한다. |
| 필요 없는 기능 제거 | 패스트 빌더톤 대상팀은 해당 기능을 빼더라도 시연할 수 있는지를 판단 기준으로 삼았다. [대상팀 후속 회고](https://imjaden.tistory.com/88) | 시연에 등장하지 않는 기능은 구현 목록에서 제외한다. |

## 4-3. 실패·위험 패턴

| 위험 | 실제 발생 사례 | 예방 제안 |
|---|---|---|
| 막판 빌드 실패 | Fast Builderthon 대상팀은 오전 8시 마감 전 새벽 6시에 빌드 오류를 발견했고 7시 10분에 복구했다. [후기](https://imjaden.tistory.com/79) | 120분 행사에서는 마지막 30분 이전에 실행 환경을 검증한다. |
| 외부 API 지연 | 삼춘한수는 시연 당일 외부 API 지연을 겪었다. [회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) | 제한 시간, 재시도, 원본 데이터 표시 기능을 둔다. |
| 현장 데모 오류 | 유타 대회에서 여러 참가자의 시연이 작동하지 않았고 한 팀은 약 30초 동안 로딩을 기다렸다. [현장 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) | 사전에 해당 장소에서 정상 입력과 재실행을 확인하고 실제 작동 영상을 확보한다. |
| 시연과 질의응답 미숙 | 새싹 대상팀도 첫 발표에서 시연과 답변이 매끄럽지 않았다고 밝혔다. [인터뷰](https://dacon.io/competitions/official/236642/talkboard/415987) | 발표자가 직접 입력하고 결과를 설명하는 연습을 한다. |
| 결과물 제출 실패 | 청도 행사에서는 31팀 중 23팀이 결과물을 제출했다. 미제출 8팀의 개별 사유는 미확인이다. [결과 보도](https://sports.donga.com/region/article/all/20261106/134978492/1) | 마감 10분 전에 제출 가능한 버전을 확보한다. |
| 구현에 성공했으나 예선 탈락 | 토이톤 Photo to IP팀은 카메라 촬영 이미지를 변환해 Slack 프로필로 적용하는 기능을 완성했지만 예선을 통과하지 못했다. [참가 후기](https://datapopcorn.ai/blog/toython-physical-ai-hackathon-review) | 구현 끝에 사용자 가치와 차별점을 설명할 시간을 남긴다. 탈락의 직접 원인은 미확인이다. |

### 추론

## 4-4. 대전 120분 권장 시간표

아래는 실제 대회 기록에서 도출한 **제안 일정**이다. 120분 수상팀이 그대로 사용한 실측 일정은 아니다.

| 시각 | 소요 | 작업 | 완료 기준·설계 근거 |
|---|---:|---|---|
| 15:00~15:10 | 10분 | 문제와 사용자 확정 | 문제 한 문장, 시연 상황 하나, 성공 조건 하나. [TRAE 설계 사례](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 15:10~15:25 | 15분 | 데이터와 기본 화면 구축 | 공식 데이터 일부와 입력·출력 화면 연결. [유타 초기 구현 사례](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 15:25~15:45 | 20분 | AI 핵심 처리 구현 | 실제 입력에서 첫 정상 결과가 나온다. [청도 제출 기준](https://hackersground.kr/hackathon/) |
| 15:45~16:05 | 20분 | 결과 개선·예외 처리 | 다른 입력, 잘못된 입력, 출처 표시 확인. [서울관광 수상 사례](https://sto.or.kr/press/16911_/16911) |
| 16:05~16:20 | 15분 | 통합 테스트·시연 검증 | 실제 기기에서 연속 3회 성공, 필요한 경우 배포 확인. [배포 실패 사례](https://imjaden.tistory.com/79) |
| 16:20~16:35 | 15분 | 실행 영상 녹화 | 첫 번째 완전한 영상 확보. [Devpost 영상 지침](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |
| 16:35~16:50 | 15분 | 한 장 설명·출처 정리 | 문제, 결과 화면, AI 역할, 근거, 한계 포함. [수상작 카드 예시](https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003576998&fileDetailSn=1) |
| 16:50~17:00 | 10분 | 제출·최종 검수 | 영상 재생, 링크 권한, 실행 상태, 키 노출 확인. [제출 체크리스트 사례](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |

**합계 120분이다.** 문제 정의 10분, 구현·검증 70분, 영상·한 장 설명·제출 40분으로 배정했다.

### 팀 인원별 역할 권장안

| 인원 | 역할 구성 | 추천 범위 |
|---|---|---|
| 1인 | AI 코딩, 데이터, 발표를 순차 처리 | 입력 1개, AI 처리 1개, 결과 카드 1개. [유타 개인 완주 사례](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 2인 | A는 UI·통합, B는 데이터·AI·설명·영상 | 가장 균형 잡힌 구성으로 추정한다. [2인 마실 최우수 사례](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 3인 | A는 화면, B는 AI와 데이터, C는 지역 근거·테스트·영상·발표 | 역할을 시작 직후 정하고 하나의 입출력 형식을 공동 사용한다. [TRAE 3인 우승 사례](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) |

### 확인 못 한 것

루트임팩트 최우수팀이나 NVIDIA·Vercel 1위 팀이 문제 정의와 영상 촬영에 각각 정확히 몇 분을 사용했는지는 공개 자료에서 확인하지 못했다. 위 시간표는 해당 자료의 공백을 임의의 실측치로 채운 것이 아니라 대전 대회에 맞춘 권장안이다.

---

# 5. 한 장 설명과 짧은 실행 영상을 어떻게 만들어야 하나?

### 요약

추천하는 산출물 구성은 **한 장 설명에 실제 실행 화면을 크게 배치하고, 45~60초 영상에서 조건이 달라지는 실제 실행을 두 번 보여주는 것**이다.

이 분량은 대전 대회의 영상 길이 제한이 별도로 없다는 가정에서 제안한다. 실제 제출 규격은 질문에 제공된 내용 외에 미확인이다.

### 근거(출처 포함)

| 자료 | 참고할 내용 |
|---|---|
| Devpost 공식 데모 영상 가이드 | 문제와 사용자를 짧게 설명하고 영상 대부분을 실제 앱 시연에 사용하라고 권한다. 영상 시작 후 10초가 지나도록 제품이 등장하지 않는 경우 도입부를 줄이라고 설명한다. [Devpost 가이드](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |
| 서울관광 프롬프톤 | 1~3인 팀이 만든 결과물을 발표·라이브 시연 3분 안에 전달하도록 했다. [공식 일정](https://prompt2026.sto.or.kr/) |
| 새싹 해커톤 | 심사위원이 실제 서비스와 포스터, 참가자의 설명을 함께 확인했다. [현장 기록](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks) |
| Berkeley Claude Speedrun | 2시간 대회에서 새 GitHub 저장소와 YouTube 데모 영상을 요구했다. [제출 규칙](https://claude-hackathon-berkeley.devpost.com/) |
| 구름톤 16기 참가 후기 | 발표자료에 시연 영상을 넣어야 했고, 제출 지연에 감점이 있었다고 참가자가 기록했다. [참가 후기](https://www.parksol.store/entry/제주-구름톤-16기-후기) |
| 토이톤 | 1차 심사를 데모 영상과 발표자료로 수행했다. [심사 과정](https://www.venturesquare.net/1111537/) |

## 5-1. 직접 참고할 만한 공개 자료

아래는 실제 수상작의 소개자료, 프로젝트 화면, 시연 영상 링크를 확인할 수 있는 페이지다.

| 수상 사례 | 자료와 살펴볼 부분 |
|---|---|
| 2025 대통령상 SAFETY365 | [공공데이터포털 수상작 카드 원본](https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003576998&fileDetailSn=1). 문제, 데이터, 해결 기능을 한 장에 설명하는 형식을 참고할 수 있다. |
| 제주 구름톤 대상 전허게 | [공식 전시관의 멘티·멘토 시연](https://9oormthon.goorm.io/3484e699-7fb0-80b1-abad-d8414b6f656e). 사용자 역할별 화면과 핵심 행동을 나눠 설명한다. |
| 제주 구름톤 대상 삼춘한수 | [수상작 설명 및 개발 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df). AI가 필요한 이유와 지역 데이터를 도입한 과정을 확인할 수 있다. |
| 새싹 대상 CueCode | [기술 및 서비스 설명](https://dacon.io/competitions/official/236624/codeshare/13329) · [GitHub](https://github.com/kkdo11/CueCode). 입력 동작과 AI 처리의 관계를 참고할 수 있다. |
| Berkeley 1위 Saathi | [수상작 제출 페이지](https://devpost.com/software/saathi-aj0137) · [연결된 YouTube 영상](https://www.youtube.com/watch?v=udQGhrfkeIM). 작품 설명과 기술 스택, 영상 제출 형태를 확인할 수 있다. |
| 루트임팩트 최우수 마실 | [주최 측이 공개한 서비스 화면](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640). 2시간 동안 제작한 서비스의 실제 화면을 참고할 수 있다. |

수상작 소개 페이지와 영상 연결은 확인했으나 모든 YouTube 영상의 전체 재생 내용과 편집 품질까지 검증하지는 못했다.

### 추론

## 5-2. 한 장 설명 권장 구성

다음은 제출물의 구성 원칙이다. 사전 제작 금지 규칙을 고려해 완성된 제출용 파일이나 디자인은 제작하지 않았다.

| 지면 비중 제안 | 내용 | 근거 |
|---|---|---|
| 상단 15% | 서비스명과 사용자에게 주는 가치 한 문장 | 실제 문제를 강조한 [마실](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 20% | 대전에서 발생하는 문제와 공식 근거 하나 | 지역 현안을 바탕으로 수상한 [대구 드래프톤](https://biz.heraldcorp.com/article/10951321) |
| 40% | 실제 입력 화면과 결과 화면을 크게 제시 | 포스터와 작동 화면을 함께 평가한 [새싹 해커톤](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks) |
| 15% | AI가 해석·판단하는 내용과 공공데이터 사용 방법 | AI 적용 이유를 설명한 [삼춘한수](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| 하단 10% | 사용 도구, 공공데이터, 오픈소스, 한계, 실행 방법 | 출처와 작업을 구분한 [AWS Community Hackathon](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |

**한 장 안에서 답해야 할 질문**

- 대전의 누구에게 필요한가?
- 현재 어떤 불편이 있는가?
- 사용자가 무엇을 입력하는가?
- AI가 무엇을 판단하는가?
- 실제 어떤 결과를 얻는가?
- 어느 데이터와 도구를 사용했는가?

## 5-3. 60초 실행 영상 권장 구성

| 시간 | 보여줄 내용 |
|---|---|
| 0~5초 | 서비스와 해결할 문제를 실행 화면 위에 짧게 표시. [Devpost](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |
| 5~15초 | 실제 사용자 조건을 입력하는 과정. [새싹 현장](https://daker.ai/community/2025-sesac-hackathon-final-presentation-ranks) |
| 15~30초 | AI 처리와 결과 카드 표시. [Seoul Ready](https://sto.or.kr/press/16911_/16911) |
| 30~45초 | 조건 하나를 바꾸고 결과가 달라지는 두 번째 실행. [NVIDIA·Vercel 우승 시연 설명](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi) |
| 45~55초 | 공식 데이터 출처와 판단 근거, 확인이 필요한 항목. [서울관광 최우수작](https://sto.or.kr/press/16911_/16911) |
| 55~60초 | 사용자에게 해결된 불편과 기대효과 한 문장. [Devpost](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |

**영상 촬영 시 권장 사항**

- 화면 글자를 크게 하고 마우스를 천천히 움직인다.
- 배경음악·로고 애니메이션 제작보다 실행 화면 확보를 우선한다.
- 로딩 시간을 편집했다면 실제 처리 시간에 관한 오해가 없도록 한다.
- 예시 데이터와 실시간 조회 결과를 구분해 표시한다.
- API 키, 환경변수, 개인 이메일, 실제 개인정보가 화면에 나타나지 않도록 한다.
- 내보낸 영상을 별도로 재생해 화면 잘림과 음소거 문제를 확인한다.

### 확인 못 한 것

대전 대회의 영상 길이·파일 용량·비율·발표 시간 제한, 한 장 설명의 필수 서식은 미확인이다. 60초 구성은 짧은 결과물 전시를 염두에 둔 권장안이다.

---

# 6. 사전 제작 금지 대회에서 무엇까지 준비했으며 무엇이 문제가 됐나?

### 요약

사전 제작 금지와 사전 준비 허용 범위는 대회마다 달랐다. 유타는 프롬프트와 API 키 준비를 명시적으로 허용했고, Berkeley는 기존 프로젝트를 금지했으며, 서울 야간경제 해커톤과 AWS Community Hackathon은 일정 조건에서 기존 작업을 허용했다. [유타](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) · [Berkeley](https://claude-hackathon-berkeley.devpost.com/) · [서울 야간경제](https://aifactory.space/ko/competitions/9320/posts/notice/260) · [AWS Community](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10)

**이번 대전 대회에서는 시제품 제작이 15시 이후에만 허용된다는 사용자 제공 규칙을 우선해야 한다.**

### 근거(출처 포함)

## 6-1. 대회별 사전 준비 허용 범위

| 대회 | 실제 규칙·참가자 준비 |
|---|---|
| Utah’s Shortest Hackathon | 빈 저장소에서 시작하며 기존 코드 복사와 스타터 사용을 금지했다. 프롬프트와 API 키 준비는 허용했고 배포 없이 로컬 시연도 가능했다. [참가자 기록](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| Berkeley Claude Speedrun | “Must be a new build (no previous projects)”라고 명시했다. Claude 사용과 새 저장소·데모 영상이 필요했다. [공식 대회규칙](https://claude-hackathon-berkeley.devpost.com/) |
| Barcelona Hacksprint | 2시간 30분 개발, 1~3인 참가, 아이디어 사전 준비 가능, 코드 작성은 시작 후 진행하는 방식이었다. [공식 안내](https://luma.com/zdqgsiob) |
| 한국 ASCII Hackathon 2026 | 노트북·AI 이용 환경 등은 참가자가 준비하며, 모든 소스 코드는 대회 시작 이후 작성해야 한다고 명시했다. [공식 규정 제5~7조](https://www.asciithon.dev/rules) |
| 서울 야간경제 2026 | 기존 코드와 사전 수집 데이터를 활용할 수 있도록 했으며 출처와 수집 기간 등을 밝히도록 안내했다. [공식 FAQ](https://aifactory.space/ko/competitions/9320/posts/notice/260) |
| AWS Community 2026 | 사전 작업과 당일 구현·개선 내용을 구분해 제출하도록 했다. 이를 숨기거나 허위 기재하면 감점·심사 제외 대상이 될 수 있다. [공식 규칙](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| TRAE 우승팀 | 아이디어를 미리 준비했으나 현장 평가 기준을 듣고 새로 기획했다. 자체 Claude Code 플러그인도 사용했다. [우승 후기](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) |

## 6-2. 실제 규칙 위반과 불이익 사례

### 기존 제품 재활용으로 1위 실격

2026년 11월 20일 공개된 해외 $100K Hackathon 운영자 Marc Lou의 공지에 따르면, 최초 1위 제품이 행사 시작 전부터 개발된 기존 제품의 변형으로 확인돼 실격 처리됐다. [운영자 직접 공지](https://marclou.com/tweets/the-100k-hackathon-now-has-12-winners-after-disqualifying-the-1-product)

이 사례는 2시간 행사와 동일한 형식은 아니지만, 기존 결과물을 활용하는 것이 실제 수상 취소로 이어질 수 있음을 보여준다. [실격 발표](https://marclou.com/tweets/the-100k-hackathon-now-has-12-winners-after-disqualifying-the-1-product)

### AI 생성 코드에 대한 설명 책임

국내 ASCII Hackathon 규정은 생성형 AI 사용을 허용하지만, 참가자가 코드의 논리를 설명하지 못할 때 심사위원 재량으로 감점할 수 있다고 명시한다. [공식 규정 제7조](https://www.asciithon.dev/rules)

### API 승인 대기 문제

대전교통공사 열차시각표 공공데이터 안내에는 API 활용신청 후 인증키가 서버에 반영되기까지 최대 하루가 걸릴 수 있다고 기재돼 있다. [공공데이터포털](https://www.data.go.kr/data/15000960/fileData.do?recommendDataYn=Y)

따라서 이 데이터에 의존한다면 계정 및 인증 절차는 사전에 확인할 가치가 있다. 공개된 공식 시간표 파일을 사용할 수 있는지도 함께 살펴볼 수 있다. [대전교통공사 공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx)

### 추론

## 6-3. 대전 대회에 적용할 사전 준비 판단표

다음은 대전 주최 측이 개별적으로 허용했다고 확인된 목록이 아니다. 질문에서 제공한 사전 제작 금지 규칙을 보수적으로 해석한 제안이다.

| 준비 행위 | 권장 판단 | 근거 및 이유 |
|---|---|---|
| 대전 지역 문제 조사 | 준비 권장 | 문제 자체를 조사하는 활동이다. 실제 현장 경험이 평가받은 [마실 사례](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| 후보 아이디어 2~3개 생각하기 | 준비 권장 | 사전 아이디어를 준비한 [TRAE 우승팀](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 공공데이터 제공처·열람 가능 여부 확인 | 준비 권장 | 인증키 반영 지연 가능성이 실제 안내돼 있다. [공공데이터포털](https://www.data.go.kr/data/15000960/fileData.do?recommendDataYn=Y) |
| AI 도구 로그인·구독·사용량 확인 | 준비 권장 | 개인 개발 환경 준비를 허용한 [ASCII 규정](https://www.asciithon.dev/rules) |
| 공공데이터 API 키 발급 및 계정 준비 | 준비 권장 | 개발 전 계정 준비를 허용한 [유타 사례](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 화면 녹화 도구 사용법 연습 | 준비 권장 | 데모 영상이 필수였던 [Berkeley](https://claude-hackathon-berkeley.devpost.com/) |
| 팀원 역할·시간 관리 원칙 합의 | 준비 권장 | 병렬 개발과 역할 분담 효과를 밝힌 [TRAE 우승팀](https://kr.linkedin.com/posts/hyeonsang-kim-5a7a67260_해커톤-aiagent-멀티에이전트-activity-7443996728212516864-13Si) |
| 대회 전용 상세 프롬프트 작성 | 허용 여부 미확인 | 일부 대회는 명시적으로 허용하지만 대전 규칙에서는 확인되지 않았다. [유타 규칙](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 대회용 데이터 정제·JSON 변환·RAG 인덱스 구축 | 시작 후 진행 권장 | 해당 결과물이 시제품의 핵심 구성요소가 될 수 있다. [사전 작업 구분 사례](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 화면 템플릿·대회 전용 코드·DB·배포본 제작 | 시작 후 진행 | 기존 프로젝트 금지 사례가 존재한다. [Berkeley 규칙](https://claude-hackathon-berkeley.devpost.com/) |
| 미리 작동하는 시제품 제작 후 현장에서 복사 | 금지로 판단 | 질문에서 제공한 대전 대회 규칙과 충돌하며 실제 기존 제품 실격 사례가 있다. [실격 공지](https://marclou.com/tweets/the-100k-hackathon-now-has-12-winners-after-disqualifying-the-1-product) |

### 확인 못 한 것

대전 주최 측이 아이디어 메모, 프롬프트 초안, 원본 데이터 다운로드, 범용 코드 템플릿을 각각 어떻게 판단하는지 공개된 세부 FAQ는 미확인이다.

따라서 사전 준비와 관련해서는 **조사·도구 사용 준비·계정 확인까지 진행하고, 대회 전용 코드·데이터 가공·설명서·시연 영상 제작은 15시 이후 진행하는 방안**을 추천한다.

---

# 7. 대전에 그대로 옮겨 적용할 수 있는 다른 지역 수상작은 무엇인가?

### 요약

다른 지역 수상작의 핵심 구조를 유지하면서 대전의 실제 문제와 공개 데이터로 변경했을 때, 다음 다섯 개가 유력하다.

| 추천 순위 | 대전 적용 아이디어 | 지역성 | 120분 구현 가능성 | 근거 |
|---:|---|---|---|---|
| 1 | 대전역 심야 AI 환승 판단 | 매우 높음 | 높음 | [대구 대상](https://biz.heraldcorp.com/article/10951321) · [대전시의회](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=) |
| 2 | 관광지 휴관·접근 조건 AI 확인 | 높음 | 매우 높음 | [동해 대상](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) · [한밭수목원](https://www.daejeon.go.kr/gar/contentsHtmlView.do?menuSeq=8024) |
| 3 | 외국인 연구자 초기 정착 AI | 매우 높음 | 높음 | [서울관광 최우수](https://sto.or.kr/press/16911_/16911) · [대전시 가이드](https://daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=sci_0002&menuSeq=5683&ntatcSeq=1500156350&pageIndex=1) |
| 4 | 포트홀 사진 기반 민원 작성 지원 | 높음 | 보통 | [전북 대상](https://www.jst.ac.kr/ko/jst/report/view/2156) · [대전 포트홀 현황](https://www.yna.co.kr/view/AKR20260831160400063) |
| 5 | 대전 청년 월세 지원조건 비교 | 높음 | 높음 | [광주 대상](https://www.etnews.com/20261021000431?m=1) · [대전시 사업 안내](https://www.daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=normal_0189&menuSeq=1632&ntatcSeq=1520828741&pageIndex=1) |

순위와 구현 가능성은 조사 결과를 바탕으로 한 **추정**이다. 실제 대회 수상 확률을 계산한 수치는 아니다.

### 근거(출처 포함)

## 7-1. 1순위 — 대전역 심야 AI 환승 판단 서비스

**원형 수상작**

- 대구 AI 드래프톤 대상 ‘막차 다음 버스’. [수상 결과](https://biz.heraldcorp.com/article/10951321)
- 인천대·울산대 AI 해커톤 대상 물범고래의 버스 지연 예측·노선 안내. [수상 결과](https://dhnews.co.kr/news/view/1065589922169091)

**대전의 실제 문제**

2026년 12월 15일 이나영 대전시의원은 자정 이후 대전역에 도착하는 KTX·SRT·일반열차 이용객의 대중교통 연계 문제를 지적하고 유성·둔산·도안·신탄진 등을 연결하는 심야 교통 대책을 제안했다. [시의회 원문](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=) · [뉴시스](https://www.newsis.com/view/NISX20261215_0003910299)

**공식 자료를 열어 확인한 대전역 막차 시각**

| 방향 | 평일 | 휴일 | 원본 |
|---|---:|---:|---|
| 반석행 | 23:46 | 23:46 | [대전교통공사 2026.3.30. 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| 판암행 | 다음 날 00:06 | 다음 날 00:06 | [대전교통공사 2026.3.30. 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |

**120분 구현 제안**

- 사용자는 대전역 도착 시간과 목적지를 자연어로 입력한다.
- AI가 도착 시각, 지연 시간, 목적지, 이동 조건을 추출한다.
- 프로그램이 실제 시간표와 비교한다.
- 결과로 환승 가능 여부, 마지막 탑승 시각, 시간 여유, 판단 근거를 표시한다.
- 환승 소요시간은 사용자가 지정하거나 화면에 가정으로 명시한다.

**시연 예시**

다음은 실제 열차 도착 정보가 아닌 가상의 테스트 입력이다. 환승에 8분을 사용한다고 가정했다.

| 입력 조건 | 예상 결과 | 계산 근거 |
|---|---|---|
| 23:30 대전역 도착, 유성온천역 목적 | 예상 승강장 도착 23:38, 반석행 막차까지 8분 여유 | [공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| 기차가 15분 추가 지연 | 예상 승강장 도착 23:53, 반석행 막차 경과 | [공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| 같은 지연 조건에서 신흥역으로 목적지 변경 | 판암행 막차는 다음 날 00:06이므로 시간표상 탑승 여유 13분 | [공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |

**장점에 대한 추정**

심사위원이 자신의 기차 도착 시각을 말하고 직접 확인하기 쉽다. 지역 문제의 근거, 실제 데이터, AI 해석, 정확한 계산 결과를 한 화면에서 보여줄 수 있다. [대전 교통 현안](https://www.newsis.com/view/NISX20261215_0003910299) · [대구 유사 수상작](https://biz.heraldcorp.com/article/10951321)

**주의점**

운행시간표의 기준일을 표시해야 한다. 실시간 지연·임시 운행·승강장 이동시간이 확인되지 않았다면 실제 탑승을 보장하는 표현은 피한다. [대전교통공사](https://www.djtc.kr/kor/cyberStation.do?menuIdx=28)

---

## 7-2. 2순위 — 대전 관광지의 휴관·시간·접근 조건을 확인하는 AI

**원형 수상작**

동해시 AI 해커톤 대상의 이동약자 여행 설계, 울산 U-로드, 서울관광 프롬프톤 최우수작 Seoul Ready를 결합하는 방식이다. [강원](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) · [울산](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) · [서울](https://sto.or.kr/press/16911_/16911)

**대전의 실제 자료**

| 관광시설 | 공식 자료에서 확인한 조건 |
|---|---|
| 한밭수목원 동원 | 월요일 휴원. 겨울철 입장 18시까지, 관람 19시까지. [대전시](https://www.daejeon.go.kr/gar/contentsHtmlView.do?menuSeq=8024) |
| 한밭수목원 서원 | 화요일 휴원. 휴원일이 공휴일과 겹치면 정상 개원. [대전시](https://www.daejeon.go.kr/gar/contentsHtmlView.do?menuSeq=8024) |
| 서원 맨발걷기 황토길·세족장 | 2026년 11월 19일부터 2027년 3월까지 폐쇄 공지가 있다. [한밭수목원 공식 공지](https://www.daejeon.go.kr/gar/board/boardNormalView.do?boardId=normal_0084&menuSeq=8033&ntatcSeq=1527005723&pageIndex=1) |
| 엑스포과학공원·한빛탑 | 공원 야외공간은 대체로 평지이지만, 한빛탑 전망대 화장실 진입로에는 계단이 있어 휠체어 접근이 어렵다고 안내한다. [한국관광공사 무장애 관광정보](https://access.visitkorea.or.kr/ms/detail.do?cotId=b55fb417-4e5d-4810-bd9f-4e49c0c69e4e) |
| 둔산선사유적지 | 무장애 시설 정보에서 진입 경사로, 대여 관련 조사 여부 등을 확인할 수 있다. [한국관광공사](https://access.visitkorea.or.kr/ms/detail.do?cotId=26e73d84-7814-4d7b-9309-3230dfa5c8c8) |

**권장 시연 조건**

> 월요일 오후 5시, 휠체어를 사용하는 부모님과 한밭수목원에 갈 수 있을까요?

AI가 날짜·시간·이동 조건을 추출하고, 동원과 서원의 휴원일 차이, 겨울 입장 시간, 별도 폐쇄시설, 접근성 미확인 항목을 구분해 보여주는 방식이다. [수목원 이용 안내](https://www.daejeon.go.kr/gar/contentsHtmlView.do?menuSeq=8024) · [시설 폐쇄 공지](https://www.daejeon.go.kr/gar/board/boardNormalView.do?boardId=normal_0084&menuSeq=8033&ntatcSeq=1527005723&pageIndex=1)

**추정.** 외부 API 없이 몇 개 관광시설의 공식 자료만 활용할 수 있어 1인 팀이 선택하기 좋은 문제다. 숙박 예약·길찾기·전체 여행일정 생성은 구현 범위에서 제외하는 것을 권한다.

---

## 7-3. 3순위 — 외국인 연구자의 대전 초기 정착 AI

**원형 수상작**

- 전국민 AI 경진대회 루키 국내 AI 대상 동방의 소음. 외국인 노동자의 행정서류와 상담을 지원했다. [정부 발표](https://www.korea.kr/news/policyNewsView.do?newsId=148977806)
- 서울관광 프롬프톤 최우수상 Seoul Ready. 외국인의 조건에 따라 준비 항목과 공식 근거를 제공했다. [서울관광재단](https://sto.or.kr/press/16911_/16911)

대전시는 2025년 10월 20일 외국인 과학자를 위한 영문·국문 생활 가이드북을 공개했다. 초기 정착, 주거, 은행과 통신, 교통, 연구생활 등으로 나뉘어 있다. [대전시 가이드북 공식 게시물](https://daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=sci_0002&menuSeq=5683&ntatcSeq=1500156350&pageIndex=1)

**120분 구현 제안**

- 외국인 연구자가 영어로 자신의 상황을 입력한다.
- AI가 대전 생활 가이드북의 관련 항목을 찾는다.
- 해야 할 일 세 가지와 관련 기관, 영문·국문 표현, 원본 출처를 제공한다.
- 공식 자료에서 찾지 못하는 요건은 확인 필요로 표시한다.

근거로 대전시의 생활 가이드와 외국인 지원기관 안내를 활용할 수 있다. [대전시 생활 가이드](https://daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=sci_0002&menuSeq=5683&ntatcSeq=1500156350&pageIndex=1) · [Living in Daejeon 지원기관](https://www.livingindaejeon.or.kr/assistanceorganization)

**추정.** 대전의 연구도시 특색과 직접 연결되고 AI의 다국어 이해·정보 검색 기능을 활용하기 좋다. 전체 PDF를 처리하는 데 시간이 많이 든다면 초기 정착·교통·은행 세 항목만 다루는 방식을 추천한다.

---

## 7-4. 4순위 — 대전 포트홀 사진 기반 민원 초안 생성

서울 AI 해커톤 대상 서울 메아리, 전북 JST 대상 셜록홀즈, 제주 구름톤 최우수 포트홀맵 제주는 모두 도로 파손 문제를 다뤘다. [서울](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) · [전북](https://www.jst.ac.kr/ko/jst/report/view/2156) · [제주](https://9oormthon.goorm.io/28d4e699-7fb0-8068-9511-e98796774057)

대전에서는 2026년 8월 29일부터 31일 오전까지 집중호우로 인한 포트홀 신고가 41건 접수됐다. [연합뉴스](https://www.yna.co.kr/view/AKR20260831160400063)

**120분 구현 제안**

사진 한 장과 사용자가 입력한 위치 설명을 받아 멀티모달 AI가 도로 파손 후보를 설명하고, 민원 제목·위치·내용을 구조화해 초안을 만들어준다.

시연에는 개인정보가 포함되지 않은 사용 허가 사진을 사용하고, 실제 신고 전송 여부와 파손 판정의 불확실성을 분명히 표시한다.

**추정.** 시각적인 효과가 크지만 사진 확보, 모델 응답 지연, 오인식 검증에 필요한 시간이 있어 교통·관광 아이디어보다 위험도가 높다. [유사 사진 탐지 수상 사례](https://go.seoul.co.kr/news/newsView.php?id=20251003027008)

---

## 7-5. 5순위 — 대전 청년 월세 지원조건 비교 AI

광주 바이브코딩 해커톤 대상 ‘같은 시민 다른 혜택’은 지역별 복지제도의 차이를 한눈에 파악하도록 만들었다. 커서 해커톤 서울 특별상 ‘받을지도’도 AI 복지 추천 서비스였다. [광주 수상작](https://www.etnews.com/20261021000431?m=1) · [서울 특별상](https://www.mt.co.kr/future/2026/07/14/2026071411070261121)

대전시는 2026년 자체 청년 월세 지원사업을 운영했고, 국토교통부 사업보다 연령과 소득 요건을 완화했다는 점을 공식적으로 설명했다. [대전시 공고](https://www.daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=normal_0189&menuSeq=1632&ntatcSeq=1520828741&pageIndex=1)

**120분 구현 제안**

- 가상의 연령·소득·주거 조건 입력.
- AI가 필요한 조건을 정리한다.
- 두 사업의 공식 조건을 비교한다.
- 충족 가능 조건과 추가 확인사항을 표시한다.

2026년 해당 사업의 신청 기한은 이미 지났으므로 역사적 공고를 활용한 비교 시연임을 명시해야 한다. 현재 신청할 수 있는 지원사업으로 표시하면 안 된다. [대전시 사업 홍보자료](https://tv.daejeon.go.kr/video/listView.do?ccode=001000000000&ocode=20260824040402897)

### 추론

대전의 도시 특색을 살리는 데는 외국인 연구자 서비스가 강하고, 제한 시간 안의 안정적인 구현에는 관광시설 조건 확인이 유리하다고 판단한다.

그중 심야 환승 서비스를 1순위로 선정한 이유는 다음 세 가지다.

1. 대회 직전인 12월 15일에 실제 지역 현안으로 제기됐다. [대전시의회](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=)
2. 대구에서 매우 유사한 심야 교통 아이디어가 이미 대상을 받았다. [대구 수상 결과](https://biz.heraldcorp.com/article/10951321)
3. 대전교통공사 시각표의 실제 값으로 시연 결과를 검증할 수 있다. [공식 시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx)

### 확인 못 한 것

- 대전 심야 열차 이용객 중 실제 환승에 실패하는 인원과 비율.
- 대전 관광객의 휴관일 오인에 따른 헛걸음 발생 건수.
- 외국인 연구자가 정착 과정에서 겪는 불편의 최신 정량 설문.
- 2026년 12월 21일의 임시 교통 운행 변경 및 관광시설의 당일 특별 운영 여부.
- 각 아이디어의 실제 대회 수상 가능성과 경쟁팀의 중복 아이디어 여부.

---

# 최종 정리

## 1. 대회별 수상작·심사기준 표 (출처 포함)

앞에서 조사한 대회 중 실제 전략 수립에 유용한 내용을 한 표로 압축했다.

| 대회 | 시간·형식 | 대표 수상작 | 심사 기준·배점 |
|---|---|---|---|
| 대구 AI 드래프톤 2026 | 48시간 정책 기획 | 막차 다음 버스 | 문제 파악, 차별성, AI 활용 구체성, 실현 가능성, 발표. [기준](https://drafthon.ai.kr/) · [결과](https://biz.heraldcorp.com/article/10951321) |
| 서울 AI 해커톤 2025 | 장기 개발 | 서울 메아리 | 서면 적합성·창의성·실현 가능성, 기술 완성도, 최종 사업성 등. [기준](https://mediahub.seoul.go.kr/competition/downloadFile.do?attachNo=2216337#page=3) · [결과](https://go.seoul.co.kr/news/newsView.php?id=20251003027008) |
| 서울 야간경제 2026 | 무박 2일 | 기준일 미발표 | 예선 타당성 20, 창의성 25, 완성도 25, 사업성 30. [공식](https://aifactory.space/ko/competitions/9320) |
| 새싹 해커톤 2025 | 현장 본선 | CueCode | 혁신성 25, 사업성 25, 구현 완성도 20, 시연역량 20, 주제적합성 10. [평가표](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) · [수상팀](https://dacon.io/competitions/official/236642/talkboard/415987) |
| 제주 구름톤 12·15기 | 지역 서비스 구현 | 소랑소랑, 포트홀맵 제주 | 배점 미확인. [12기](https://9oormthon.goorm.io/1754e699-7fb0-8099-93d7-c3dfd4cd591e) · [15기](https://9oormthon.goorm.io/28d4e699-7fb0-8068-9511-e98796774057) |
| 제주 구름톤 16·17기 | 3박 4일 | 삼춘한수, 전허게 | 배점 미확인. [16기](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) · [17기](https://9oormthon.goorm.io/3484e699-7fb0-80b1-abad-d8414b6f656e) |
| 구름톤 유니브 | 사전 개발과 무박 2일 | 소상공인을 위한 마케팅 AI 파트너 | 배점 미확인. [공식 결과](https://blog.goorm.io/goorm_beotkkotthon/) |
| 청도 바이브코딩 2026 | 집중 개발 250분 | 비서실 | 기획·코드 구현·사용자 경험. [기준](https://hackersground.kr/hackathon/) · [결과](https://sports.donga.com/region/article/all/20261106/134978492/1) |
| 해커그라운드 2023 | 지역문제 해결 | 카센터 잉여자원 활용 전기차 인프라 | 배점 미확인. [결과](https://www.imaeil.com/page/view/2023070314324916579) |
| Junction Asia 부산 2023 | 48시간 | 휘바, Slow Village, Omirekona | 과제별 평가 배점 미확인. [결과](https://view.asiae.co.kr/article/2023082410555976800) |
| 부산 DIVE 2026 | 1박 2일 | SZLL 교통약자 대시보드 | 데이터 결합과 개선 우선순위 시각화 호평. [결과](https://www.joongdo.co.kr/web/view.php?key=20260812010003743) |
| 광주 바이브코딩 2026 | 지역문제 해결 | 같은 시민 다른 혜택 | 완성도·창의성·문제해결 과정. [결과](https://www.etnews.com/20261021000431?m=1) |
| 인천대·울산대 2026 | 지역 AI 서비스 | 물범고래 버스 AI | AI 활용성 및 완성도, 지역문제 해결성, 창의성 및 혁신성, 발표 전달력. [결과](https://design.inu.ac.kr/inu/13580/subview.do?enc=Zm5jdDF8QEB8JTJGYmJzJTJGaW51JTJGMjU5NCUyRjQyOTc3MiUyRmFydGNsVmlldy5kbyUzRg%3D%3D) |
| 인천시 공공데이터 2026 | 창업경진대회 | 온유 하이브리드 케어 | 발표 10, 데이터 20, AI 기술 20, AI 서비스 20, 독창성 15, 발전가능성 10, 사회적가치 5. [공고](https://me.inu.ac.kr/bbs/ime/352/383170/download) · [결과](https://www.incheon.go.kr/IC010205/view?repDt=2026-07-19&repSeq=DOM_0000000015166027) |
| 울산 스마트시티 2026 | 공공데이터 활용 | U-로드 | 공공성 20, 데이터 20, 창의성 25, 실현 가능성 25, 발표 10. [공고](https://www.ulsan.go.kr/u/rep/bbs/view.do?bbsId=BBS_0000000000000003&dataId=181730&mId=001004001000000000) · [결과](https://utp.or.kr/board/board.php?bo_table=sub0503&wr_id=39004) |
| 전북 JST 2026 | 프로토타입 구현 | 셜록홀즈 | 기술 실현가능성, 시장 경쟁력 등. [결과](https://www.jst.ac.kr/ko/jst/report/view/2156) |
| 전북 공공데이터 2026 | 창업경진대회 | Animal-Route | 데이터 20, 독창성 20, 완성도 25, 발전 가능성 25, AI 혁신성 10. [기준](https://stat.jbnu.ac.kr/bbs/stat/834/348329/download.do) · [결과](https://www.kunsan.ac.kr/board/view.kunsan?boardId=BBS_0000446&dataSid=1385429&paging=ok&startPage=1) |
| 동해·한림대 2026 | 1박 2일 | 이동약자 AI 맞춤 여행 | 지역이해도, 창의성, 실현가능성, AI 기술 활용성 등. [기준](https://www.hallym.ac.kr/bbs/ANCHOR/1447/235604/download.do) · [결과](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) |
| 제주·AWS 2026 | 위성 데이터 해커톤 | 하나라봉 | 창의성과 기술 실현 가능성 호평. [결과](https://www.kairnews.com/news/469176) |
| 범정부 2023 | 창업경진대회 | 유어픽·탈로스 | 데이터 활용도, 발전 가능성 등. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00121964KxuaQ0R&fileSn=1) |
| 범정부 2024 | 창업경진대회 | 쉬핑노트·Seedling | 데이터 활용도, 독창성, 사회적 가치, 발전 가능성, 기술성·구체성. [행안부](https://www.mois.go.kr/cmm/fms/FileDown.do?atchFileId=FILE_00131904C-Xs0uW&fileSn=1) · [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=27513&cbIdx=27974&parentSeq=27513) |
| 범정부 2025 | 창업경진대회 | SAFETY365·QLAUDIO | AI 혁신성 신설, 전문가 70%, 국민 30%. [기준](https://itskorea.kr/downloadFile.do?fileId=FILE_000000000099563&fileSn=1) · [NIA](https://www.nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28966&cbIdx=99835) |
| 범정부 2026 | 창업경진대회 | Fearless After Cancer·SMART-NAMs | 전문가 60%, 국민 35%, AI 심사 5%. [행안부](https://aigov.go.kr/promotion/notice/258) |
| 전국민 AI 챔피언 2026 | 서비스 개발 | SPOTCUE AI·zkCohort | 타당성 20, 기술성 40, 시장성 30, 신뢰성 10. [평가표](https://file.aichallenge4all.or.kr/notices/1787538750888_1._2026_인공지능_챔피언_대회_결선설명회_발표_자료.pdf#page=7) · [정부 결과](https://www.korea.kr/news/policyNewsView.do?newsId=148977806) |
| 교육부·KERIS 2026 | 1박 2일 | 우아한오리너구리 | 배점 미확인. [결과](https://www.thehallym.com/news/articleView.html?idxno=6591) |
| 보건복지부 2026 | 직원 대상 공공업무 AI | 지침연구소 | 문제정의·혜택·실효성 30, AI 혁신성 30, 발표 15, 완성도 15, 사전투표 10. [공식 발표](https://www.korea.kr/common/download.do?fileId=198610972&tblKey=GMN) |
| **루트임팩트 2026** | **120분** | **마실** | 문제 정의 구체성, AI 구현 완성도, 지속·확장 가능성. [공식 결과](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| TRAE 2026 | 210분 | Wigent | 에이전트 활용, AI·코드·사람 심사. [우승팀 후기](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 토이톤 2026 | 300분 | 댕댕이 블래스터 | 창의성, 완성도, 디자인, 사업성. [결과](https://www.venturesquare.net/1111537/) |
| 랄프톤 서울 #2 | 명세 2시간·자동구현 5시간 | Polysona | 제2회 세부 배점 미확인. [주최 측](https://luma.com/v68q8un9) · [저장소](https://github.com/LilMGenius/polysona) |
| Fast Builderthon 2026 | 약 18시간 | Trust | 기술, 제품, 시장. [기준](https://zdnet.co.kr/view/?no=20260113082719) · [대상팀 후기](https://imjaden.tistory.com/79) |
| AWS Community 2026 | 7시간 개발 구간 | 전조·VIDEX | 문제 정의, AI 판단, 작동, 검증·개선, 도입 가능성, Codex 활용. [공식](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |
| 커서 해커톤 서울 Vol.3 | 하루 | 받을지도 특별상 | 공공성, 성장 가능성. [머니투데이](https://www.mt.co.kr/future/2026/07/14/2026071411070261121) |
| 서울관광 프롬프톤 2026 | 24시간 | Seoul Ready | 실제 구동 및 완성도 35, 인수 적합성 30, 기술 활용도 20, 보안 및 안정성 15. [기준](https://prompt2026.sto.or.kr/) · [결과](https://sto.or.kr/press/16911_/16911) |
| 원티드·숙명여대 2026 | 시간 미확인 | 야구 입문용 AI 해설위원 | 기획력, 완성도, 확장성. [결과](https://zdnet.co.kr/view/?no=20260211085119) |
| Utah 2025 | **120분** | AI 걸음 수 게임 | innovation, functionality, presentation. [참가 후기](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| Berkeley Claude Speedrun | **120분** | Saathi | Creativity & Novelty. [공식](https://claude-hackathon-berkeley.devpost.com/) · [수상작](https://devpost.com/software/saathi-aj0137) |
| Bitcoin++ Austin | **120분** | BitDoom | Routine Difficulty, Routine Execution, General Effect. [공식](https://turbo.devpost.com/) · [결과](https://turbo.devpost.com/project-gallery) |
| NVIDIA × Vercel | **120분** | 자율주행 iPad 시뮬레이션 | 배점 미확인. [우승자 후기](https://www.linkedin.com/posts/jerrymjiang_we-won-1st-place-at-the-nvidia-x-vercel-hackathon-activity-7385036880561479680-GwZi) |

---

## 2. 심사에서 통하는 요소 — 네 기준별

| 항목 | 대전에서 준비할 증거 | 피할 위험 | 대표 근거 |
|---|---|---|---|
| **대전 문제 적합성 30** | 실제 지역 상황, 이용자, 공식 통계·기사·대전 데이터 | 다른 도시 이름으로 바꿔도 모든 내용이 같은 서비스 | [대구 심야버스](https://biz.heraldcorp.com/article/10951321) · [마실](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640) |
| **작동 완성도 30** | 정상 실행, 재실행, 조건 변경, 오류 처리 | 데모 중 오류, 미구현 버튼, 응답 무한 대기 | [청도 공식 제출 기준](https://hackersground.kr/hackathon/) · [삼춘한수 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| **AI 활용 창의성 25** | 자연어 이해, 지역 정보 결합, 조건별 결과 생성, 원본 근거 | AI가 어떤 역할을 했는지 불분명하거나 사실을 임의 생성하는 구조 | [Seoul Ready](https://sto.or.kr/press/16911_/16911) · [범정부 수상작](https://aigov.go.kr/promotion/notice/258) |
| **전달력 15** | 사용자 문제 한 문장, 60초 안팎의 실제 시연, 결과 전후 비교 | 긴 배경 설명, 기술 용어 나열, 결과 화면이 작은 영상 | [새싹 평가표](https://dacon.s3.ap-northeast-2.amazonaws.com/competition/236642/editor-image/fmi8k8ulzri2mn4yw84t37xab.png) · [Devpost](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |

**종합 추론:** 대전 대회에서는 사용자의 문제 하나를 구체적으로 선정하고, 그 문제를 해결하는 핵심 AI 기능의 실제 실행을 확실하게 보여주는 것이 가장 합리적인 전략이다.

---

## 3. 120분 형식 범위 설정 원칙

### 반드시 확보할 것

1. **사용자 한 유형**과 한 가지 문제 상황. [마실 수상 사례](https://www.newswire.co.kr/newsRead.php?no=1041412&picno=604640)
2. 대전 공식 데이터나 검증 가능한 지역 근거 한두 개. [DIVE 수상 사례](https://www.joongdo.co.kr/web/view.php?key=20260812010003743)
3. AI가 수행하는 핵심 작업 한 개. [삼춘한수](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df)
4. 실제로 달라지는 결과 두 가지. [유타 시연 사례](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon)
5. 정상 실행 영상과 근거가 표시된 설명 한 장. [Devpost 영상 가이드](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video)

### 시간 부족 시 제외할 기능

로그인, 회원가입, 결제, 관리자 페이지, 전체 지역 실시간 지도, 사용자 커뮤니티, 자체 AI 모델 학습, 불필요한 외부 API 연동을 우선적으로 제외하는 것을 권한다. 시연에 필요하지 않은 기능을 줄인 수상팀들의 회고에 근거한 제안이다. [구름톤 대상팀](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) · [패스트 빌더톤 대상팀](https://imjaden.tistory.com/88)

### 권장 마감선

| 시각 | 목표 |
|---|---|
| 15:10 | 문제·사용자·범위 확정. [TRAE 회고](https://kr.linkedin.com/posts/sangwooson_buildwithtrae-해커톤-aiagent-activity-7444617231629725697-ij0J) |
| 15:45 | 실제 입력에서 AI 결과가 나오는 첫 버전 확보. [유타 회고](https://makingproducts.substack.com/p/i-competed-in-utahs-shortest-hackathon) |
| 16:05 | 데이터 출처와 예외 처리 완성. [삼춘한수 회고](https://9oormthon.goorm.io/3484e699-7fb0-80e2-a7d7-c5ffad5f47df) |
| **16:20** | **기능 추가 중단. 작동 버전 확정.** [빌드 실패 사례](https://imjaden.tistory.com/79) |
| 16:35 | 실행 영상 확보. [Devpost](https://info.devpost.com/blog/6-tips-for-making-a-hackathon-demo-video) |
| 16:50 | 설명 한 장과 출처 완성. [수상작 카드](https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId=FILE_000000003576998&fileDetailSn=1) |
| 17:00 | 제출·영상 재생·실행 확인 완료. [제출 관리 사례](https://codex-community-korea.skysplit.chatgpt.site/hackathon/seoul-2026-10) |

---

## 4. 대전에 옮겨 올 만한 아이디어

| 순위 | 아이디어 | 원형 수상작 | 두 시간 동안 구현할 핵심 |
|---:|---|---|---|
| **1** | **대전역 심야 AI 환승 판단** | 대구 막차 다음 버스·울산 물범고래 | 도착시간·목적지 입력 → AI 조건 추출 → 실제 막차 비교 → 근거 포함 결과. [대전시의회](https://council.daejeon.go.kr/svc/cns/BodoView.do?bbsSn=64109&pageNo=3&schKey=&schWrd=) · [시간표](https://www.djtc.kr/kor/resources/hwp/열차운행시각표(2026.3.30.).xlsx) |
| **2** | **대전 관광지 방문 가능 여부 AI** | 동해 이동약자 여행·서울 Seoul Ready | 날짜·시간·이동조건 입력 → 휴관·입장·접근 가능 여부 확인. [한밭수목원](https://www.daejeon.go.kr/gar/contentsHtmlView.do?menuSeq=8024) · [무장애 관광](https://access.visitkorea.or.kr/ms/detail.do?cotId=b55fb417-4e5d-4810-bd9f-4e49c0c69e4e) |
| **3** | **외국인 연구자 대전 정착 AI** | 동방의 소음·Seoul Ready | 영어 상황 입력 → 대전 공식 가이드 기반 정착 체크리스트 및 기관 안내. [대전 생활 가이드](https://daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=sci_0002&menuSeq=5683&ntatcSeq=1500156350&pageIndex=1) |
| **4** | 포트홀 민원 AI | 서울 메아리·전북 셜록홀즈·포트홀맵 제주 | 도로 사진 → 파손 후보 설명 → 위치·신고 문구 초안 작성. [대전 현황](https://www.yna.co.kr/view/AKR20260831160400063) · [제주 전시관](https://9oormthon.goorm.io/28d4e699-7fb0-8068-9511-e98796774057) |
| **5** | 대전 청년 지원조건 비교 AI | 광주 같은 시민 다른 혜택·서울 받을지도 | 가상 사용자 조건 → 지자체와 중앙정부 지원요건 비교 → 확인사항 표시. [대전시 공고](https://www.daejeon.go.kr/drh/depart/board/boardNormalView.do?boardId=normal_0189&menuSeq=1632&ntatcSeq=1520828741&pageIndex=1) |

**최종 추천은 2인 팀 기준으로 대전역 심야 환승 판단 서비스다.** 1인 참가라면 관광시설 방문 가능 여부 확인 서비스를 우선 고려하겠다. 연구도시의 정체성과 다국어 AI 활용을 강조하려는 팀이라면 외국인 연구자 정착 안내가 유력하다.

세 아이디어 모두 이미 확인된 다른 지역의 수상작과 대전의 공식 자료를 연결할 수 있으며, 구현 범위를 한 가지 사용자 행동으로 제한할 수 있다는 판단에 따른 추천이다. [대구 수상작](https://biz.heraldcorp.com/article/10951321) · [동해 수상작](https://www.hallym.ac.kr/bbs/pr/876/392892/artclView.do) · [서울관광 수상작](https://sto.or.kr/press/16911_/16911)

이번 조사는 공개 자료 열람과 분석만 진행했다. 요청에 따라 파일 생성·수정과 사전 시제품 제작은 하지 않았다.
