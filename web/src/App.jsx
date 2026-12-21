import { useCallback, useEffect, useRef, useState } from 'react'
import { api } from './api.js'
import { Failed, Loading } from './parts.jsx'
import Upload from './screens/Upload.jsx'
import Working from './screens/Working.jsx'
import Skills from './screens/Skills.jsx'
import Results from './screens/Results.jsx'
import Company from './screens/Company.jsx'
import Counsel from './screens/Counsel.jsx'

const wants = ({ prefs, gus, min_salary, must }) => ({ prefs, gus, min_salary, must })

export default function App() {
  const [options, setOptions] = useState(null)
  const [health, setHealth] = useState(null)
  const [bootError, setBootError] = useState('')
  const [view, setView] = useState({ name: 'upload' })
  const [cfg, setCfg] = useState({ job_id: '', prefs: [], gus: [], min_salary: 0, must: false })
  const [work, setWork] = useState(null) // { step, cv, analysis, total, error, retry }
  const [cv, setCv] = useState(null)
  const [analysis, setAnalysis] = useState(null)
  const [added, setAdded] = useState([])
  const [sort, setSort] = useState('prefs')
  const [band, setBand] = useState('')
  const [q, setQ] = useState('')
  const [matches, setMatches] = useState({ data: null, error: '', busy: false })
  const [total, setTotal] = useState(null) // 검색과 상관없는 이 직무의 회사 수
  const [tick, setTick] = useState(0)
  const seq = useRef(0)
  const run = useRef(0)

  const boot = useCallback(() => {
    setBootError('')
    api('options').then(setOptions, e => setBootError(e.message))
    api('health').then(setHealth, () => {})
  }, [])
  useEffect(boot, [boot])

  // 주소는 그대로 두고 방문 기록에만 화면 이름을 남겨 뒤로 가기가 앱 안에서 움직이게 한다.
  useEffect(() => {
    history.replaceState({ name: 'upload' }, '')
    const back = e => { run.current++; setWork(null); setView(e.state ?? { name: 'upload' }) }
    addEventListener('popstate', back)
    return () => removeEventListener('popstate', back)
  }, [])
  const working = Boolean(work)
  useEffect(() => { scrollTo(0, 0) }, [view, working])
  const go = (name, id) => {
    const next = { name, id }
    history.pushState(next, '')
    setView(next)
  }

  const body = analysis && {
    job_id: analysis.job.id, have: analysis.skills.map(s => s.name), experience: analysis.experience,
    ...wants(cfg), added, sort, q, ...(band && { band }),
  }
  const key = JSON.stringify(body)

  useEffect(() => {
    if (!body) return
    const id = ++seq.current
    setMatches(m => ({ ...m, busy: true }))
    const timer = setTimeout(() => {
      api('matches', body).then(
        data => id === seq.current && setMatches({ data, error: '', busy: false }),
        e => id === seq.current && setMatches(m => ({ ...m, error: e.message, busy: false })),
      )
    }, q ? 200 : 0)
    return () => clearTimeout(timer)
  }, [key, tick])

  async function start(input, job_id) {
    const id = ++run.current
    const live = patch => id === run.current && setWork(w => ({ ...w, ...patch }))
    setWork({ step: 0, error: '', retry: () => start(input, job_id) })
    try {
      const form = new FormData()
      Object.entries(input).forEach(([k, v]) => form.append(k, v))
      const read = await api('cv', form)
      live({ step: 1, cv: read })
      const found = await api('analyze', { lines: read.lines, job_id })
      live({ step: 3, analysis: found })
      const first = await api('matches', {
        job_id: found.job.id, have: found.skills.map(s => s.name), experience: found.experience,
        ...wants(cfg), added: [], sort: 'prefs', q: '',
      })
      live({ step: 4, total: first.pool })
      await new Promise(r => setTimeout(r, 700)) // 마지막 단계의 결과를 읽을 틈
      if (id !== run.current) return
      setCv(read); setAnalysis(found); setTotal(first.pool); setAdded([]); setSort('prefs'); setBand(''); setQ('')
      setMatches({ data: first, error: '', busy: false })
      setWork(null)
      go('skills')
    } catch (e) {
      live({ error: e.message })
    }
  }

  const toggle = name => setAdded(a => a.includes(name) ? a.filter(x => x !== name) : [...a, name])
  const name = !analysis ? 'upload' : view.name
  const tabs = [['upload', '올리기'], ['skills', '내 역량'], ['results', '결과']]

  return (
    <>
      <header className="top">
        <div className="wrap">
          <button className="brand" onClick={() => name !== 'upload' && go('upload')}>
            <img src="/mark.svg" alt="" width="34" height="34" />대전 모의지원
          </button>
          <span className="product">남아도 돼유?</span>
          {!work && !analysis && health && <span className="count">대전 회사 <b>{health.companies.toLocaleString()}</b>곳 · 2026년 10월 자료</span>}
          {!work && analysis && (
            <nav aria-label="화면">
              {tabs.map(([id, label], i) => (
                <button key={id} aria-current={name === id || (id === 'results' && ['company', 'counsel'].includes(name)) ? 'page' : undefined} onClick={() => name !== id && go(id)}>
                  <small aria-hidden>{i + 1}</small>{label}
                </button>
              ))}
            </nav>
          )}
        </div>
      </header>
      <main className={!work && name === 'upload' ? 'home' : 'wrap'}>
        {bootError ? <div className="wrap"><Failed error={bootError} retry={boot} /></div>
          : !options ? <Loading>불러오는 중입니다</Loading>
          : work ? <Working work={work} cancel={() => { run.current++; setWork(null) }} />
          : name === 'upload' ? <Upload {...{ options, cfg, setCfg, start }} />
          : name === 'skills' ? <Skills {...{ cv, analysis }} total={total} next={() => go('results')} />
          : name === 'counsel' ? <Counsel {...{ cv, analysis }} companies={matches.data?.companies.slice(0, 5) ?? []} back={() => go('results')} />
          : name === 'results' ? <Results {...{ options, analysis, matches, jobTotal: total, cfg, setCfg, sort, setSort, band, setBand, q, setQ, added, toggle }} retry={() => setTick(t => t + 1)} open={id => go('company', id)} print={() => go('counsel')} />
          : <Company key={view.id} id={view.id} {...{ body, analysis, added, toggle }} back={() => go('results')} />}
      </main>
      <footer>
        <div className="wrap">
          <p>회사 자료: 국민연금 가입 사업장 내역 2026년 10월, KRX 상장법인 목록, 공개 직무기술서·공고</p>
          <p>합격자 자료는 예시 표본입니다. 칸과 연봉은 추정이며 실제 채용 결과와 다를 수 있습니다.</p>
        </div>
      </footer>
    </>
  )
}
