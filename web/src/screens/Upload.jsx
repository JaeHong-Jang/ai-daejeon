import { useRef, useState } from 'react'
import { ArrowRight, FileText, Lock, Search, Upload as UploadIcon, UserRound, X } from 'lucide-react'
import { api } from '../api.js'
import { Failed, PrefPicker, SectionHead, won } from '../parts.jsx'

const TYPES = ['pdf', 'docx', 'txt', 'md']

export default function Upload({ options, health, cfg, setCfg, start }) {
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
    <form onSubmit={submit} className="stack" noValidate>
      <section className="board hero">
        <h1>남아도 돼유?</h1>
        <p>이력서 한 장으로 보는 대전 회사 모의지원</p>
        {health && <small>대전 회사 {won(health.companies)}곳 · {health.base_month.replace('-', '년 ')}월 자료</small>}
      </section>

      <div className="split even">
        <section className="card pad" aria-labelledby="h-cv">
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
          <div className="row">
            <button type="button" className="link" onClick={() => { setPasting(!pasting); setError('') }}>{pasting ? '파일로 올리기' : '글로 붙여 넣기'}</button>
            </div>
          <p className="muted lock"><Lock size={14} aria-hidden />이력서는 저장하지 않습니다. 분석할 때 글이 Claude API로 전달됩니다.</p>
          <h3>예시 이력서로 먼저 보기</h3>
          <div className="samples">
            {options.samples.map(s => (
              <button type="button" key={s.id} className="sample" aria-pressed={!pasting && input?.sample === s.id} onClick={() => sample(s)}>
                <UserRound size={18} aria-hidden /><span>{s.title}</span>
              </button>
            ))}
          </div>
        </section>

        <section className="card pad column" aria-labelledby="h-job">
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
          <SectionHead no="03" title="원하는 회사 조건" note={`${cfg.prefs.length} / 3`} />
          <PrefPicker {...{ options, cfg, setCfg }} />
          <div className="submit">
            {error && <Failed error={error} />}
            <button className="primary" disabled={finding}>모의지원 시작<ArrowRight size={18} aria-hidden /></button>
          </div>
        </section>
      </div>
    </form>
  )
}
