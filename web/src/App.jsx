import { useCallback, useEffect, useRef, useState } from 'react'
import { X } from 'lucide-react'
import { api } from './api.js'
import { Failed, Loading } from './parts.jsx'
import Side, { LABEL, MENU } from './Side.jsx'
import About from './screens/About.jsx'
import Overview from './screens/Overview.jsx'
import Pay from './screens/Pay.jsx'
import Plan from './screens/Plan.jsx'
import Upload from './screens/Upload.jsx'
import Working from './screens/Working.jsx'
import Skills from './screens/Skills.jsx'
import Results from './screens/Results.jsx'
import Company from './screens/Company.jsx'
import Counsel from './screens/Counsel.jsx'

const wants = ({ prefs, gus, min_salary, must }) => ({ prefs, gus, min_salary, must })

// 메뉴마다 화면 제목 아래에 붙는 한 줄
const HEAD = {
  upload: 'AI가 이력서에서 근거를 찾고, 대전 회사마다 합격 기준선과 비교해 드립니다.',
  overview: '지금 이력서로 대전 회사에 넣으면 어떤지 모았습니다.',
  results: '위치, 연봉, 조건으로 거르고 회사를 누르면 이유와 보완할 점이 나옵니다.',
  pay: '희망 연봉에 닿는 대전 회사가 몇 곳인지, 회사마다 얼마쯤인지 봅니다.',
  plan: '무엇부터 채우면 넣을 수 있는 회사가 많이 늘어나는지 봅니다.',
  about: '칸과 연봉을 어떻게 계산했는지, 어떤 자료를 썼는지 적었습니다.',
}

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

  // 주소는 그대로 두고 방문 기록에만 화면 이름을 남겨 뒤로 가기가 화면 안에서 움직이게 한다.
  useEffect(() => {
    history.replaceState({ name: 'upload' }, '')
    const back = e => { run.current++; setWork(null); setView(e.state ?? { name: 'upload' }) }
    addEventListener('popstate', back)
    return () => removeEventListener('popstate', back)
  }, [])
  const last = useRef(null) // 다시 분석할 때 쓴다. 이 화면을 닫으면 사라진다
  const working = Boolean(work)
  useEffect(() => { scrollTo(0, 0) }, [view, working])
  // 이름 검색과 구간은 회사 찾기 안에서만 쓴다. 다른 메뉴의 숫자까지 줄이지 않는다
  useEffect(() => { if (view.name !== 'results' && view.name !== 'company') { setBand(''); setQ('') } }, [view.name])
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
    last.current = [input, job_id]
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
      if (id !== run.current) return
      setCv(read); setTotal(first.pool); setAdded([]); setSort('prefs'); setBand(''); setQ('')
      setMatches({ data: first, error: '', busy: false })
      live({ finish: () => { setAnalysis(found); setWork(null); go('overview') } })
    } catch (e) {
      live({ error: e.message })
    }
  }

  const toggle = name => setAdded(a => a.includes(name) ? a.filter(x => x !== name) : [...a, name])
  const name = analysis || view.name === 'about' ? view.name : 'upload'
  const page = name === 'company' ? 'results' : name

  return (
    <div className="app">
      <Side {...{ page, go, analysis, total, health }} boost={matches.data?.boost} busy={working} />
      <div className="main">
        <header className="bar">
          <p>{MENU.find(([, items]) => items.some(([id]) => id === page))[0]} <span aria-hidden>/</span> <b>{LABEL[page]}</b></p>
          {analysis && cfg.gus.map(g => <button key={g} className="tag up" aria-label={`${g} 조건 빼기`} onClick={() => setCfg({ ...cfg, gus: cfg.gus.filter(x => x !== g) })}>{g}<X size={13} aria-hidden /></button>)}
          {analysis && cfg.min_salary > 0 && <button className="tag up" aria-label="희망 연봉 조건 빼기" onClick={() => setCfg({ ...cfg, min_salary: 0 })}>{cfg.min_salary.toLocaleString()}만 원 이상<X size={13} aria-hidden /></button>}
          {analysis && <span className="tag green">{analysis.job.name}</span>}
          {health && <span className="tag">기준 {health.base_month.replace('-', '.')}</span>}
        </header>
        <main>
          {!work && HEAD[name] && <div className="page-head"><h1>{LABEL[name]}</h1><p>{HEAD[name]}</p></div>}
          {bootError ? <Failed error={bootError} retry={boot} />
            : !options ? <Loading>불러오는 중입니다</Loading>
            : work ? <Working work={work} finish={work.finish} cancel={() => { run.current++; setWork(null) }} />
            : name === 'about' ? <About />
            : name === 'upload' ? <Upload {...{ options, cfg, setCfg, start }} />
            : name === 'skills' ? <Skills {...{ cv, analysis }} total={total} next={() => go('results')} again={() => start(...last.current)} />
            : name === 'overview' ? <Overview {...{ options, body, analysis, matches, toggle, go }} open={id => go('company', id)} showBand={b => { setBand(b); go('results') }} showGu={g => { setCfg({ ...cfg, gus: [g] }); go('results') }} />
            : name === 'pay' ? <Pay {...{ body, cfg, setCfg }} open={id => go('company', id)} />
            : name === 'plan' ? <Plan {...{ body, analysis, matches, added, toggle, go }} />
            : name === 'counsel' ? <Counsel {...{ cv, analysis }} companies={matches.data?.companies.slice(0, 5) ?? []} back={() => go('results')} />
            : name === 'results' ? <Results {...{ options, matches, cfg, setCfg, sort, setSort, band, setBand, q, setQ, added, toggle }} retry={() => setTick(t => t + 1)} open={id => go('company', id)} />
            : <Company key={view.id} id={view.id} {...{ body, analysis, added, toggle }} back={() => go('results')} />}
        </main>
        <footer>
          <p>칸과 연봉은 추정이며 실제 채용 결과와 다를 수 있습니다. 합격자 자료는 예시 표본입니다. 회사 자료: 국민연금 가입 사업장 2026년 10월, KRX 상장법인, 공개 직무기술서·공고</p>
        </footer>
      </div>
    </div>
  )
}
