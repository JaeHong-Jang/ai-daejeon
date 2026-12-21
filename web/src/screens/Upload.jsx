import { useRef, useState } from 'react'
import { ArrowRight, FileText, Lock, Play, Search, Upload as UploadIcon, X } from 'lucide-react'
import { api } from '../api.js'
import { Failed, PrefPicker, SectionHead } from '../parts.jsx'

const TYPES = ['pdf', 'docx', 'txt', 'md']

export default function Upload({ options, cfg, setCfg, start }) {
  const [input, setInput] = useState(null) // { file }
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
  // 예시는 누르면 바로 시작한다. 고른 위치, 연봉, 조건은 함께 적용된다
  const sample = s => { setCfg({ ...cfg, job_id: s.job_id }); start({ sample: s.id }, s.job_id) }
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
    if (!cv) return setError(pasting ? '이력서 글을 붙여 넣어 주세요.' : '이력서를 올려 주세요. 없으면 위의 예시로 바로 해 볼 수 있습니다.')
    const job = wish !== asked ? await findJob() : cfg.job_id
    if (!job) return !wish && setError('희망 직무를 골라 주세요.')
    start(cv, job)
  }

  return (
    <form onSubmit={submit} className="upload" noValidate>
        <section className="card try" aria-labelledby="h-try">
          <div><h2 id="h-try">이력서가 없어도 바로 해 볼 수 있습니다</h2><p>누르면 그 이력서로 모의지원이 시작됩니다.</p></div>
          <div className="samples">
            {options.samples.map(s => s.id === 'maker'
              ? <button type="button" key={s.id} className="sample maker" onClick={() => sample(s)}><Play size={17} aria-hidden /><span>{s.title}로 테스트 해보기<small>실제 이력서, 이름과 연락처는 가렸습니다</small></span></button>
              : <button type="button" key={s.id} className="sample" onClick={() => sample(s)}><Play size={17} aria-hidden /><span>{s.title.replace(/ \(.*/, '')}<small>가상 인물</small></span></button>)}
          </div>
        </section>
        <section className="card pad cv-in" aria-labelledby="h-cv">
          <SectionHead id="h-cv" title="1. 이력서" />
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
              <span>PDF, DOCX, TXT, MD · 5MB까지</span>
            </button>
          )}
          <input ref={picker} type="file" hidden accept=".pdf,.docx,.txt,.md" onChange={e => { take(e.target.files[0]); e.target.value = '' }} />
          <button type="button" className="link paste-toggle" onClick={() => { setPasting(!pasting); setError('') }}>{pasting ? '파일로 올리기' : '글로 붙여 넣기'}</button>
        </section>

        <div className="stack">
        <section className="card pad" aria-labelledby="h-job">
          <SectionHead id="h-job" title="2. 희망 직무" />
          <div className="job-fields">
          <label className="field">하고 싶은 일을 적으면 직무를 찾아 드립니다
            <span className="with-btn">
              <input value={wish} placeholder="예: 서버 개발하고 싶어요" onChange={e => setWish(e.target.value)}
                onKeyDown={e => { if (e.key === 'Enter' && !e.nativeEvent.isComposing) { e.preventDefault(); findJob() } }} />
              <button type="button" className="outline" disabled={finding || !wish.trim()} onClick={findJob}><Search size={15} aria-hidden />{finding ? '찾는 중' : '직무 찾기'}</button>
            </span>
          </label>
          <label className="field">직접 고르기
            <select value={cfg.job_id} onChange={e => setCfg({ ...cfg, job_id: e.target.value })}>
              <option value="" disabled>직무를 골라 주세요</option>
              {options.jobs.map(j => <option key={j.id} value={j.id}>{j.name}</option>)}
            </select>
          </label>
          </div>
          {found.length > 0 && (
            <div className="found" aria-live="polite">
              {found.map(j => (
                <button type="button" key={j.id} className="chip-btn" aria-pressed={cfg.job_id === j.id} onClick={() => setCfg({ ...cfg, job_id: j.id })}>
                  {j.name}{j.why && j.why !== j.name && <small>{j.why}</small>}
                </button>
              ))}
            </div>
          )}
        </section>

        <section className="card pad" aria-labelledby="h-want">
          <SectionHead id="h-want" title="3. 원하는 회사" note="건너뛰어도 됩니다" />
          <PrefPicker {...{ options, cfg, setCfg }} />
        </section>
        </div>
        <div className="submit">
          <p className="lock"><Lock size={15} aria-hidden />이력서는 저장하지 않습니다. 이름, 연락처, 개인 링크는 찾아서 가린 뒤 글을 Claude API로 보냅니다.</p>
          {error && <Failed error={error} />}
          <button className="primary" disabled={finding}>모의지원 시작<ArrowRight size={20} aria-hidden /></button>
        </div>
    </form>
  )
}
