# 화면과 서버가 주고받는 형식

서버는 이력서를 저장하지 않는다. 화면이 분석 결과(`have`, `experience`)를 들고 있다가 매번 보낸다. 오류는 `{"detail": "사람이 읽을 문장"}`과 4xx.

## GET /api/health
`{"ok":true,"companies":3307,"base_month":"2026-10","ai":true,"model":"claude-sonnet-5-5"}`

## GET /api/options
```json
{"jobs":[{"id":"backend_web","name":"백엔드·웹 개발"}],
 "prefs":[{"id":"balance","label":"칼퇴·워라밸"},{"id":"mood","label":"분위기"},{"id":"salary","label":"연봉"},{"id":"growth","label":"성장 중"},{"id":"stable","label":"안정"},{"id":"near","label":"집 가까움"}],
 "gus":["유성구","서구","대덕구","중구","동구"],
 "samples":[{"id":"backend","title":"컴퓨터공학과 4학년 (가상 인물)","job_id":"backend_web"},{"id":"mechanical","title":"기계공학과 4학년 (가상 인물)","job_id":"mechanical_robot"}]}
```
`samples`의 `maker`(만든 사람 이력서, 이름과 연락처를 가린 글)는 저장소에 없다. 파일 `sample_cvs/maker.md`나 환경변수 `MAKER_CV_B64`(gzip한 뒤 base64)가 있으면 `backend` 자리에 나온다. `sample=backend` 요청은 목록에 없을 때도 된다.

## POST /api/cv  (multipart/form-data: `file` 또는 `text` 또는 `sample` 중 하나)
```json
{"title":"예시 학생 A","sample":true,"lines":[{"n":1,"page":1,"text":"예시 학생 A","kind":"h1"},{"n":9,"page":1,"text":"주력: Java, Spring Boot, JPA","kind":"li"}]}
```
`kind`: h1 | h2 | h3 | li | p. PDF·DOCX·MD·TXT, 5MB까지.

## POST /api/job  `{"text":"서버 개발하고 싶어요"}` → `{"jobs":[{"id":"backend_web","name":"백엔드·웹 개발","why":"REST API"}]}` (맞는 순 최대 3개, 맞는 직무가 없으면 빈 목록)

## POST /api/analyze  `{"lines":[...], "job_id":"backend_web"}`
```json
{"mode":"ai","model":"claude-sonnet-5-5","job":{"id":"backend_web","name":"백엔드·웹 개발"},
 "skills":[{"name":"REST API","group":"required","weight":2,"evidence":[{"n":14,"quote":"REST API 18개를 설계하고 구현했습니다"}]}],
 "missing":[{"name":"SQL","group":"required","weight":3,"requirement":"데이터베이스 기본 및 SQL 활용기술","source_url":"https://...","course":{"title":"데이터베이스 구축- SQL 활용","by":"한국공학대학교","url":"http://...","kind":"강의"}}],
 "dropped":[{"name":"Docker","quote":"Docker 배포 경험","reason":"이력서에 없는 문장이라 뺐습니다"}],
 "experience":{"projects":2,"interns":1,"certs":["정보처리기사"],"awards":1,"papers":0}}
```
`course`: 그 역량을 배울 곳 하나(`kind`는 강의 | 시험 | 누리집), 없으면 null. 링크는 `courses.json`에 있는 것만 쓴다. `papers`: 본인이 쓴 논문, 학회 발표, 특허의 수.
`mode`: ai | rule. `group`: required | preferred. `have` = `skills[].name`.

## POST /api/matches
요청: `{"job_id":"backend_web","have":["REST API"],"experience":{...},"prefs":["growth","near"],"gu":"유성구","added":["SQL"],"sort":"cells","q":""}`
`prefs`: 개수 제한 없음, 비워도 된다. `sort`: cells(칸 높은 순) | salary | prefs | growth. `added`: "채웠다면" 체크한 역량. `q`: 회사 이름 검색. `band`: "안정" 등을 주면 그 구간만(건수 `bands`는 전체 기준).
거르기: `gus`(["유성구","서구"], 비우면 대전 전체), `min_salary`(희망 연봉, 만 원. 공시 초임이나 추정 범위의 위쪽이 이 값 이상인 회사만), `must`(true면 `prefs`를 모두 만족하는 회사만).
```json
{"score":{"total":67.8,"required":61.5,"preferred":55.6,"experience":100,"certs":80,"gate":false},
 "total":288,"bands":{"안정":40,"적정":90,"소신":120,"도전":30,"위험":8},
 "companies":[{"id":15,"name":"(주)예시","industry":"응용 소프트웨어 개발 및 공급업","gu":"유성구","dong":"관평동","members":120,"size":"50~299명",
   "hires":6,"leaves":2,"net":4,"cells":7,"band":"적정","line":63.4,"cells_before":5,
   "salary":{"low":3200,"high":4070,"avg":4100,"capped":false,"note":""},
   "badges":["코스닥 상장","가족친화인증"],
   "prefs":[{"id":"growth","label":"성장 중","hit":true,"why":"10월에 4명 늘었습니다"}],"prefs_hit":1}]}
```
금액은 만 원/년. low/high가 null이면 범위 대신 `note`를 보여 준다(초임을 공시한 공공기관, 상한에 닿은 회사, 시간제가 많은 회사). `line`은 이 회사의 합격선(50~100)이다. 내 점수(`score.total`)와의 차이로 같은 칸끼리도 여유를 견줄 수 있다. `cells_before`는 `added` 없이 계산한 칸(없으면 cells와 같음). `gate:true`는 필수 역량이 절반 미만이라 최대 4칸이라는 뜻. 회사는 최대 60개.
`pool`: 거르기 전 이 직무의 회사 수. `boost`: 하나만 더 채웠을 때 안정·적정 회사가 가장 많이 늘어나는 역량 `{"name":"SQL","from":202,"to":260}`. 늘지 않으면(`from`과 `to`가 같음) 점수가 가장 많이 오르는 역량. 빈 역량이 없으면 null. 회사 이름(`q`)으로 찾는 중에도 이름과 상관없이 조건에 맞는 전체 회사로 센다.
맞는 회사가 5곳보다 적으면 `relax`(무엇을 풀면 몇 곳이 되는지 `[{"label":"대전 전체로 넓히기","patch":{"gus":[]},"count":12}]`, `patch`를 요청에 덮어쓰면 된다)와 `near`(조건에 가장 가까운 회사 최대 5곳, 회사 항목에 `missed:["서구에 있음"]`이 더 붙는다)를 채운다. 그 밖에는 빈 목록.
구간: 8~10 안정, 6~7 적정, 4~5 소신, 2~3 도전, 1 위험.

## POST /api/company  요청: matches와 같은 몸통 + `"id":15`
matches의 회사 항목 전체에 더해:
```json
{"cut":{"line":58.2,"mine":67.8,"factors":[{"label":"회사 규모","level":0.62,"text":"120명, 대전 같은 직무 회사 중 상위 12%"}]},
 "salary_basis":{"text":"회사 평균 4,100만 원(추정) ...","formula":"고지금액 ÷ 가입자 ÷ 9.5% × 12","baseline":3595,"baseline_label":"30~299명 신입 평균(2023년 전국, 경총)"},
 "signals":[{"label":"2026년 10월 입사","value":"6명"},{"label":"업력","value":"12.4년"}],
 "passers":{"sample":true,"n":24,"group":"백엔드·웹 개발 예시 표본","bars":[{"name":"SQL","rate":0.83,"mine":false}]},
 "search_url":"https://...","sources":[{"label":"국민연금 가입 사업장 내역 2026년 10월","url":"https://www.data.go.kr/data/15083277/fileData.do"}]}
```

## POST /api/gap  요청: matches와 같은 몸통 + `"id":15`
```json
{"mode":"ai","cells":5,"band":"소신","summary":"필수 역량 다섯 개 중 세 개가 이력서에서 확인됩니다. ...",
 "strengths":[{"name":"REST API","quote":"REST API 18개를 설계하고 구현했습니다","text":"..."}],
 "gaps":[{"name":"SQL","group":"required","gain":2,"to_cells":7,"to_band":"적정","requirement":"데이터베이스 기본 및 SQL 활용기술","source_url":"https://...","course":{...},"action":"..."}]}
```
`strengths` 최대 3, `gaps` 최대 3(많이 오르는 순). 보완점 체크는 `added`를 바꿔 matches/company를 다시 부르면 된다(AI 호출 없음, 즉시).
요청에 `"evidence":{"REST API":"REST API 18개를 ..."}`(분석 결과의 첫 인용)를 함께 보낸다.
