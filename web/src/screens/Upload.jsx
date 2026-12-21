import { useEffect, useRef, useState } from 'react'
import { ArrowRight, FileText, Lock, Search, Upload as UploadIcon, UserRound, X } from 'lucide-react'
import { api } from '../api.js'
import { BandTag, Failed, Meter, PrefPicker, Salary, SectionHead, tidy } from '../parts.jsx'

const TYPES = ['pdf', 'docx', 'txt', 'md']

// 첫 화면의 승차권은 예시 이력서로 서버가 계산한 값을 그대로 보여 준다.
const DEMO = {
  job_id: 'backend_web', have: ['프로그래밍 언어', '백엔드 프레임워크', 'REST API', 'Git', '프론트엔드 개발', '정보처리기사'],
  experience: { projects: 2, interns: 1, certs: ['정보처리기사'], awards: 1 }, prefs: [], sort: 'cells', q: '플랜아이',
}

function DemoTicket() {
  const [co, setCo] = useState(null)
  const [on, setOn] = useState(false)
  const [auto, setAuto] = useState(true)
  useEffect(() => {
    Promise.all([[], ['SQL']].map(added => api('matches', { ...DEMO, added }))).then(r => setCo(r.map(d => d.companies[0])), () => {})
  }, [])
  useEffect(() => {
    if (!co || !auto) return
    const t = setTimeout(() => setOn(v => !v), on ? 3600 : 1800)
    return () => clearTimeout(t)
  }, [co, on, auto])
  if (!co?.[0]) return <div className="demo" />
  const c = co[on ? 1 : 0]
  return (
    <div className="demo">
      <div className="demo-main">
        <p className="demo-label">예시 이력서로 넣어 본 결과</p>
        <h2>{tidy(c.name)}</h2>
        <p className="demo-meta">{c.gu} · 백엔드·웹 개발</p>
        <p className="demo-cells"><b>{c.cells}</b>칸 <BandTag band={c.band} /></p>
        <Meter cells={c.cells} before={c.cells_before} band={c.band} size="mid" />
      </div>
      <div className="demo-stub">
        <p>예상 신입 연봉</p>
        <Salary salary={c.salary} />
        <button type="button" aria-pressed={on} onClick={() => { setAuto(false); setOn(!on) }}>{on ? 'SQL을 채웠습니다' : 'SQL을 채우면?'}</button>
      </div>
    </div>
  )
}

const HOW = [
  ['근거를 찾습니다', 'AI가 이력서에서 역량을 찾고 근거 문장을 그대로 보여 줍니다. 원문에 없는 문장은 버립니다.'],
  ['칸을 셉니다', '필수·우대 역량, 경험, 자격으로 낸 점수를 회사 규모와 평균 연봉으로 정한 기준선과 비교합니다. 칸은 AI가 아니라 정해 둔 식이 계산합니다.'],
  ['채워 봅니다', '부족한 역량을 체크하면 몇 칸이 되는지 바로 다시 계산합니다. 무엇부터 준비할지 정할 수 있습니다.'],
]

export default function Upload({ options, cfg, setCfg, start }) {
  const [input, setInput] = useState(null) // { file } | { sample }
  const [pasting, setPasting] = useState(false)
  const [text, setText] = useState('')
  const [over, setOver] = useState(false)
  const [error, setError] = useState('')
  const [wish, setWish] = useState('')
  const [asked, setAsked] = useState('')
  const [found, setFound] = useState([])
  const [finding, setFinding] = useState(false)
  const picker = useRef(null)

  const take = file => {
    if (!file) return
    if (!TYPES.includes(file.name.split('.').pop().toLowerCase())) return setError('PDF, DOCX, TXT, MD 파일만 읽을 수 있습니다.')
    if (file.size > 5 * 1024 * 1024) return setError('5MB보다 작은 파일을 올려 주세요.')
    setError(''); setPasting(false); setInput({ file })
  }
  const sample = s => {
    setError(''); setPasting(false); setFound([]); setWish(''); setAsked('')
    setInput({ sample: s.id }); setCfg({ ...cfg, job_id: s.job_id })
  }
  async function findJob() {
    if (!wish.trim()) return cfg.job_id
    setFinding(true); setError('')
    try {
      const { jobs } = await api('job', { text: wish.trim() })
      setFound(jobs); setAsked(wish)
      if (!jobs.length) throw new Error('가까운 직무를 찾지 못했습니다. 목록에서 골라 주세요.')
      setCfg({ ...cfg, job_id: jobs[0].id })
      return jobs[0].id
    } catch (e) {
      setError(e.message)
    } finally {
      setFinding(false)
    }
  }
  async function submit(e) {
    e.preventDefault()
    const cv = pasting ? (text.trim() && { text: text.trim() }) : input
    if (!cv) return setError(pasting ? '이력서 글을 붙여 넣어 주세요.' : '이력서를 올리거나 예시 이력서를 골라 주세요.')
    const job = wish !== asked ? await findJob() : cfg.job_id
    if (!job) return !wish && setError('희망 직무를 골라 주세요.')
    start(cv, job)
  }

  return (
    <>
    <section className="hero">
      <div className="wrap">
        <div className="hero-copy">
          <h1>남아도 돼유?</h1>
          <p>서울로 가기 전에, 대전 회사부터 넣어 보세요. 이력서 한 장이면 회사마다 몇 칸인지, 무엇을 채우면 되는지 보여 줍니다.</p>
        </div>
        <DemoTicket />
      </div>
    </section>

    <form onSubmit={submit} className="wrap apply" noValidate>
      <div className="card sheet">
        <section aria-labelledby="h-cv">
          <SectionHead no="01" id="h-cv" title="이력서" note="PDF, DOCX, TXT, MD · 5MB까지" />
          {pasting ? (
            <div className="paste">
              <label htmlFor="cv-text">이력서나 포트폴리오 글을 붙여 넣어 주세요</label>
              <textarea id="cv-text" value={text} onChange={e => setText(e.target.value)} autoFocus />
            </div>
          ) : input?.file ? (
            <div className="picked-file">
              <FileText size={22} aria-hidden />
              <span><b>{input.file.name}</b><small>{Math.max(1, Math.round(input.file.size / 1024)).toLocaleString()}KB</small></span>
              <button type="button" className="icon" aria-label="파일 빼기" onClick={() => setInput(null)}><X size={18} /></button>
            </div>
          ) : (
            <button type="button" className={`drop ${over ? 'over' : ''}`} onClick={() => picker.current.click()}
              onDragOver={e => { e.preventDefault(); setOver(true) }} onDragLeave={() => setOver(false)}
              onDrop={e => { e.preventDefault(); setOver(false); take(e.dataTransfer.files[0]) }}>
              <UploadIcon size={26} aria-hidden />
              <b>파일을 끌어 놓거나 눌러서 고르기</b>
              <span>이력서, 자기소개서, 포트폴리오</span>
            </button>
          )}
          <input ref={picker} type="file" hidden accept=".pdf,.docx,.txt,.md" onChange={e => { take(e.target.files[0]); e.target.value = '' }} />
          <button type="button" className="link paste-toggle" onClick={() => { setPasting(!pasting); setError('') }}>{pasting ? '파일로 올리기' : '글로 붙여 넣기'}</button>
          <h3>이력서가 없다면 예시로 보기</h3>
          <div className="samples">
            {options.samples.map(s => (
              <button type="button" key={s.id} className="sample" aria-pressed={!pasting && input?.sample === s.id} onClick={() => sample(s)}>
                <UserRound size={18} aria-hidden /><span>{s.title}</span>
              </button>
            ))}
          </div>
        </section>

        <section aria-labelledby="h-job">
          <SectionHead no="02" id="h-job" title="희망 직무" />
          <label className="field">하고 싶은 일
            <span className="with-btn">
              <input value={wish} placeholder="예: 서버 개발하고 싶어요" onChange={e => setWish(e.target.value)}
                onKeyDown={e => { if (e.key === 'Enter' && !e.nativeEvent.isComposing) { e.preventDefault(); findJob() } }} />
              <button type="button" className="outline" disabled={finding || !wish.trim()} onClick={findJob}><Search size={15} aria-hidden />{finding ? '찾는 중' : '직무 찾기'}</button>
            </span>
          </label>
          {found.length > 0 && (
            <div className="found" aria-live="polite">
              {found.map(j => (
                <button type="button" key={j.id} className="chip-btn" aria-pressed={cfg.job_id === j.id} onClick={() => setCfg({ ...cfg, job_id: j.id })}>
                  {j.name}{j.why && j.why !== j.name && <small>{j.why}</small>}
                </button>
              ))}
            </div>
          )}
          <label className="field">직무
            <select value={cfg.job_id} onChange={e => setCfg({ ...cfg, job_id: e.target.value })}>
              <option value="" disabled>직무를 골라 주세요</option>
              {options.jobs.map(j => <option key={j.id} value={j.id}>{j.name}</option>)}
            </select>
          </label>
          <SectionHead no="03" title="원하는 회사" />
          <PrefPicker {...{ options, cfg, setCfg }} />
        </section>
        <div className="submit">
          <p className="lock"><Lock size={15} aria-hidden />이력서는 저장하지 않습니다. 분석할 때 글이 Claude API로 전달됩니다.</p>
          {error && <Failed error={error} />}
          <button className="primary big-btn" disabled={finding}>모의지원 시작<ArrowRight size={20} aria-hidden /></button>
        </div>
      </div>
    </form>

    <section className="wrap why" aria-labelledby="h-why">
      <div className="scene">
      <img src="/platform.webp" alt="" width="1600" height="900" />
      <div>
      <h2 id="h-why">이번 역은 ‘쉬었음’,<br />다음 역은 대전입니다</h2>
      <p className="why-text">구직을 쉬던 청년은 해 온 일이 어느 회사에 쓰이는지 알기 어렵고, 일자리를 찾아 주는 상담사는 서류에 시간을 뺏깁니다. 이력서 한 장을 넣으면 지금 맞는 대전 회사와 다음에 채울 역량이 한 화면에 나옵니다.</p>
      </div>
      </div>
      <ul className="why-nums">
        <li><b>35만 6천<small>명</small></b><span>‘쉬었음’이라고 답한 15~29세</span><small>국가데이터처 2026년 11월 고용동향</small></li>
        <li><b>48.1<small>%</small></b><span>취업 희망 1순위가 대전인 대학생</span><small>HRD4U 2022년, 대전 7개 대학 873명</small></li>
        <li><b>5.3<small>%</small></b><span>마음에 둔 대전 중소기업이 있는 대학생</span><small>같은 조사</small></li>
        <li><b>18<small>분</small> → 73.8<small>분</small></b><span>서류를 AI에 맡기자 늘어난 1인당 상담 시간</span><small>대전고용센터 2026년 시범사업 결과. 이 서비스의 효과가 아닙니다</small></li>
      </ul>
    </section>

    <section className="wrap how" aria-labelledby="h-how">
      <h2 id="h-how">이렇게 계산합니다</h2>
      <ol>{HOW.map(([t, d], i) => <li key={t}><b>{i + 1}</b><h3>{t}</h3><p>{d}</p></li>)}</ol>
    </section>
    </>
  )
}
