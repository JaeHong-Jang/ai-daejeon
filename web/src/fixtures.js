// 서버 없이 화면을 볼 때만 쓰는 예시 응답. VITE_FIXTURES=1 일 때만 불러온다.
const text = `# 예시 학생 A|- 희망 직무: 백엔드·웹 개발|- 희망 근무지: 대전|## 학력|- 대전가상대학교(가상 학교) 컴퓨터공학과 4학년 재학, 2027년 2월 졸업 예정|- 주요 이수 과목: 자료구조, 알고리즘, 운영체제, 컴퓨터네트워크, 소프트웨어공학, 웹프로그래밍|## 기술|- 주력: Java, Spring Boot, JPA|- 사용 경험: JavaScript, React, Python|- 도구: Git, GitHub, IntelliJ, Postman, Notion|## 프로젝트|### 1. 캠퍼스 분실물 찾기 웹 서비스 (2026.03 ~ 2026.06, 4인 팀, 백엔드 담당)|- Spring Boot로 분실물 등록·검색·알림 REST API 18개를 설계하고 구현했습니다.|- JWT 로그인과 권한 확인을 넣어 작성자만 글을 고칠 수 있게 했습니다.|- JUnit 단위 테스트 42개를 작성해 배포 전 오류 7건을 찾았습니다.|- GitHub에서 브랜치를 나누고 풀 리퀘스트 63건을 팀원과 서로 검토했습니다.|### 2. 스터디룸 예약 시스템 (2025.09 ~ 2025.12, 3인 팀, 백엔드 담당)|- 동시 요청 200건 시험에서 중복 예약이 12건에서 0건으로 줄었습니다.|- React로 예약 화면 3개를 만들어 API와 연결했습니다.@@## 경험|### 가상소프트(가상 회사) 웹개발팀 인턴 (2026.07 ~ 2026.08, 8주)|- 사내 공지 관리 화면에 쓰는 API 5개를 Java와 Spring으로 개발했습니다.|- 매주 진행 상황을 문서로 정리해 팀 회의에서 공유했습니다.|## 자격증|- 정보처리기사 (2026.06)|- TOEIC 790점 (2026.02)`
let n = 0
const lines = text.split('@@').flatMap((page, p) => page.split('|').map(raw => {
  const [, mark, body] = raw.match(/^(#{1,3}|-) (.*)$/)
  return { n: ++n, page: p + 1, text: body, kind: mark === '-' ? 'li' : `h${mark.length}` }
}))
const url = 'https://www.ncs.go.kr/'
const R = 'required', P = 'preferred'
const skills = [
  ['프로그래밍 언어', R, 3, [[8, 'Java, Spring Boot, JPA'], [22, 'API 5개를 Java와 Spring으로 개발했습니다']]],
  ['백엔드 프레임워크', R, 3, [[13, 'Spring Boot로 분실물 등록·검색·알림 REST API 18개를 설계하고 구현했습니다']]],
  ['REST API', R, 2, [[13, 'REST API 18개를 설계하고 구현했습니다'], [22, 'API 5개를 Java와 Spring으로 개발했습니다']]],
  ['Git', P, 2, [[16, 'GitHub에서 브랜치를 나누고 풀 리퀘스트 63건을 팀원과 서로 검토했습니다']]],
  ['프론트엔드 개발', P, 1, [[19, 'React로 예약 화면 3개를 만들어 API와 연결했습니다']]],
  ['네트워크', P, 1, [[6, '컴퓨터네트워크']]],
  ['정보처리기사', P, 2, [[25, '정보처리기사 (2026.06)']]],
].map(([name, group, weight, ev]) => ({ name, group, weight, evidence: ev.map(([n, quote]) => ({ n, quote })) }))
const missing = [
  { name: 'SQL', group: R, weight: 3, requirement: '데이터베이스 기본 및 SQL 활용기술', source_url: url },
  { name: '데이터베이스 설계', group: R, weight: 2, requirement: 'E-R 모델링 도구 활용 능력, DBMS 구성 및 관리 기술', source_url: url },
  { name: '클라우드', group: P, weight: 2, requirement: '클라우드 환경 및 빅데이터 플랫폼 이해', source_url: url },
  { name: 'Docker', group: P, weight: 1, requirement: '확인 필요', source_url: '' },
]
const names = ['예시소프트', '예시데이터랩', '예시시스템즈', '예시네트웍스', '예시테크', '예시정보', '예시클라우드', '예시모빌리티소프트웨어연구소', '예시웍스', '예시랩스', '예시솔루션', '예시플랫폼']
const gus = ['유성구', '서구', '대덕구', '중구', '동구']
const base = names.map((name, i) => {
  const members = [128, 42, 512, 77, 23, 340, 61, 1204, 18, 95, 210, 33][i]
  const net = [4, 2, 11, 0, 1, -3, 3, 25, 0, -1, 6, 2][i]
  const mid = Math.round(3100 + members ** 0.5 * 32)
  return {
    id: i + 1, name: `(주)${name}`, industry: i % 3 ? '응용 소프트웨어 개발 및 공급업' : '컴퓨터 시스템 통합 자문 및 구축 서비스업',
    gu: gus[i % 5], dong: '관평동', members, size: members >= 300 ? '300명 이상' : members >= 50 ? '50~299명' : '10~49명',
    hires: Math.max(net, 0) + 2, leaves: Math.max(net, 0) + 2 - net, net, line: 50 + members ** 0.5,
    salary: i === 7 ? { low: null, high: null, avg: 7900, capped: true, note: '상한 도달 · 이보다 높을 수 있음' } : { low: mid * 0.88 | 0, high: mid * 1.12 | 0, avg: mid + 260, capped: false, note: '' },
    badges: [i % 4 === 2 && '코스닥 상장', i % 3 === 0 && '가족친화인증', i % 5 === 1 && '연구소기업'].filter(Boolean),
  }
})
const all = [...skills, ...missing]
const scoreOf = have => {
  const rate = g => { const s = all.filter(x => x.group === g); return s.filter(x => have.includes(x.name)).reduce((a, x) => a + x.weight, 0) / s.reduce((a, x) => a + x.weight, 0) * 100 }
  const required = rate(R), preferred = rate(P)
  return { total: +(required * 0.5 + preferred * 0.2 + 28).toFixed(1), required: +required.toFixed(1), preferred: +preferred.toFixed(1), experience: 100, certs: 80, gate: required < 50 }
}
const bandOf = c => c >= 8 ? '안정' : c >= 6 ? '적정' : c >= 4 ? '소신' : '도전'
const cellsOf = (score, line) => Math.max(1, Math.min(score.gate ? 4 : 10, Math.round(5.5 + (score.total - line) / 5)))
const why = { balance: '가족친화인증을 받았습니다', mood: '10월 퇴사 1.2%, 업종 평균보다 낮습니다', salary: '같은 업종 상위 30%입니다', growth: '10월에 사람이 늘었습니다', stable: '업력 12년입니다', near: '고른 구에 있습니다' }
const labels = { balance: '칼퇴·워라밸', mood: '분위기', salary: '연봉', growth: '성장 중', stable: '안정', near: '집 가까움' }
const rate = (c, body) => {
  const now = scoreOf([...body.have, ...(body.added || [])]), before = scoreOf(body.have)
  const cells = cellsOf(now, c.line)
  const prefs = (body.prefs || []).map(id => {
    const hit = id === 'near' ? c.gu === body.gu : id === 'growth' ? c.net > 0 : id === 'balance' ? c.badges.includes('가족친화인증') : c.id % 2 === 0
    return { id, label: labels[id], hit, why: hit ? why[id] : '확인된 신호가 없습니다' }
  })
  return { ...c, cells, band: bandOf(cells), cells_before: cellsOf(before, c.line), prefs, prefs_hit: prefs.filter(p => p.hit).length }
}
const routes = {
  health: () => ({ ok: true, companies: 2921, base_month: '2026-10', ai: true, model: 'claude-opus-5-5' }),
  options: () => ({
    jobs: [['backend_web', '백엔드·웹 개발'], ['data_ai', '데이터 분석·AI'], ['mechanical_robot', '기계·로봇 설계']].map(([id, name]) => ({ id, name })),
    prefs: Object.entries(labels).map(([id, label]) => ({ id, label })), gus,
    samples: [{ id: 'backend', title: '컴퓨터공학과 4학년 (가상 인물)', job_id: 'backend_web' }, { id: 'mechanical', title: '기계공학과 4학년 (가상 인물)', job_id: 'mechanical_robot' }],
  }),
  cv: () => ({ title: '예시 학생 A', sample: true, lines }),
  job: () => ({ jobs: [{ id: 'backend_web', name: '백엔드·웹 개발', why: 'REST API' }, { id: 'data_ai', name: '데이터 분석·AI', why: 'Python' }] }),
  analyze: () => ({
    mode: 'ai', model: 'claude-opus-5-5', job: { id: 'backend_web', name: '백엔드·웹 개발' }, skills, missing,
    dropped: [{ name: 'Docker', quote: 'Docker 배포 경험', reason: '이력서에 없는 문장이라 뺐습니다' }],
    experience: { projects: 2, interns: 1, certs: ['정보처리기사'], awards: 1 },
  }),
  matches: b => {
    const list = base.map(c => rate(c, b)).filter(c => c.name.includes(b.q || ''))
    const key = { cells: c => c.cells, salary: c => c.salary.high ?? 9999, prefs: c => c.prefs_hit, growth: c => c.net }[b.sort || 'cells']
    list.sort((x, y) => key(y) - key(x))
    const bands = { 안정: 0, 적정: 0, 소신: 0, 도전: 0 }
    list.forEach(c => bands[c.band]++)
    return { score: scoreOf([...b.have, ...(b.added || [])]), total: list.length, bands, companies: list.filter(c => !b.band || c.band === b.band) }
  },
  company: b => {
    const c = rate(base.find(x => x.id === b.id), b), have = [...b.have, ...(b.added || [])]
    return {
      ...c,
      cut: { line: +c.line.toFixed(1), mine: scoreOf(have).total, factors: [
        { label: '회사 규모', level: 0.62, text: `${c.members}명, 대전 같은 직무 회사 중 상위 12%` },
        { label: '추정 연봉', level: 0.48, text: '같은 업종에서 가운데쯤입니다' },
        { label: '채용 문', level: 0.3, text: `${c.hires}명 입사, 전체 인원의 ${(c.hires / c.members * 100).toFixed(1)}%` }] },
      salary_basis: { text: `회사 평균 ${c.salary.avg.toLocaleString()}만 원(추정)을 대전 같은 규모 회사와 비교해 신입 기준값에 반영했습니다.`, formula: '고지금액 ÷ 가입자 ÷ 9.5% × 12', baseline: 3595, baseline_label: '30~299명 신입 평균(2023년 전국, 경총)' },
      signals: [{ label: '2026년 10월 입사', value: `${c.hires}명` }, { label: '2026년 10월 퇴사', value: `${c.leaves}명` }, { label: '업력', value: '12.4년' }, { label: '전체 인원', value: `${c.members}명` }],
      passers: { sample: true, n: 24, group: '백엔드·웹 개발 예시 표본', bars: all.slice(0, 9).map((s, i) => ({ name: s.name, rate: [0.96, 0.88, 0.83, 0.79, 0.46, 0.42, 0.54, 0.83, 0.58][i], mine: have.includes(s.name) })) },
      search_url: 'https://www.saramin.co.kr/', sources: [{ label: '국민연금 가입 사업장 내역 2026년 10월', url: 'https://www.data.go.kr/data/15083277/fileData.do' }, { label: 'KRX 상장법인목록', url: 'https://kind.krx.co.kr/' }],
    }
  },
  gap: b => {
    const c = rate(base.find(x => x.id === b.id), { ...b, added: [] })
    const action = { SQL: '예약 시스템의 조회 쿼리를 직접 쓰고, 느린 쿼리를 고친 기록을 README에 남겨 보세요.', '데이터베이스 설계': '분실물 서비스의 테이블 관계도를 그려 이력서에 한 줄로 적어 보세요.', '클라우드': '만든 API를 클라우드에 올리고 주소를 이력서에 넣어 보세요.' }
    return {
      mode: 'ai', cells: c.cells, band: c.band, summary: '필수 역량 다섯 개 중 세 개가 이력서에서 확인됩니다. 데이터베이스 쪽 근거가 비어 있습니다.',
      strengths: skills.slice(0, 3).map(s => ({ name: s.name, quote: s.evidence[0].quote, text: '개수와 결과가 함께 적혀 있어 근거가 분명합니다.' })),
      gaps: missing.slice(0, 3).map(m => { const to = cellsOf(scoreOf([...b.have, m.name]), base.find(x => x.id === b.id).line); return { name: m.name, group: m.group, gain: to - c.cells, to_cells: to, to_band: bandOf(to), requirement: m.requirement, source_url: m.source_url, action: action[m.name] } }),
    }
  },
}
const delay = { analyze: 1600, gap: 1200, cv: 500 }
export async function reply(path, body) {
  await new Promise(r => setTimeout(r, delay[path] ?? 120))
  return structuredClone(routes[path](body))
}
