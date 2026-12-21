import { useEffect, useMemo, useRef } from 'react'
import { ChevronRight, CircleAlert, ExternalLink, LoaderCircle, Moon, ShieldCheck, Smile, TrendingDown, TrendingUp, Wallet } from 'lucide-react'

export const won = n => n.toLocaleString('ko-KR')
export const tidy = name => name.normalize('NFKC') // 원자료의 （주）, ㈜를 (주)로
export const BANDS = ['안정', '적정', '소신', '도전']
const PREF_ICON = { balance: Moon, mood: Smile, salary: Wallet, growth: TrendingUp, stable: ShieldCheck }

// before 다음 칸부터 cells까지는 "채웠다면"으로 오른 칸이라 다른 색으로 칠한다.
export function Meter({ cells, before = cells, band, size = '' }) {
  return (
    <span className={`meter ${size}`} data-band={band} role="img" aria-label={`10칸 중 ${cells}칸, ${band}`}>
      {Array.from({ length: 10 }, (_, i) => (
        <i key={i} className={i >= cells ? '' : i >= before ? 'on up' : 'on'} style={{ '--i': Math.max(0, i - before) }} />
      ))}
    </span>
  )
}

export const BandTag = ({ band }) => <span className="band" data-band={band}>{band}</span>

export function SectionHead({ no, title, note, id }) {
  return (
    <div className="section-head">
      <h2 id={id}>{no && <b>{no}</b>}{title}</h2>
      {note && <span className="note">{note}</span>}
    </div>
  )
}

export const Loading = ({ children }) => (
  <p className="loading" role="status"><LoaderCircle className="spin" size={18} aria-hidden />{children}</p>
)

export const Failed = ({ error, retry }) => (
  <div className="failed" role="alert">
    <CircleAlert size={18} aria-hidden /><span>{error}</span>
    {retry && <button className="link" onClick={retry}>다시 시도</button>}
  </div>
)

export const SourceLink = ({ url, children = '요건 원문' }) => url
  ? <a className="link" href={url} target="_blank" rel="noreferrer">{children}<ExternalLink size={13} aria-hidden /><span className="sr">(새 창)</span></a>
  : <span className="muted">원문 확인 필요</span>

export const PAY = [0, 2600, 2800, 3000, 3200, 3500, 4000]

export function PrefPicker({ options, cfg, setCfg }) {
  const { prefs, gus, min_salary, must } = cfg
  const flip = (key, v) => setCfg({ ...cfg, [key]: cfg[key].includes(v) ? cfg[key].filter(x => x !== v) : [...cfg[key], v] })
  const pays = PAY.includes(min_salary) ? PAY : [...PAY, min_salary].sort((a, b) => a - b)
  return (
    <div className="prefs">
      <div>
        <h3>위치</h3>
        <div className="chips" role="group" aria-label="회사 위치">
          <button type="button" className="chip-btn" aria-pressed={!gus.length} onClick={() => setCfg({ ...cfg, gus: [] })}>대전 전체</button>
          {options.gus.map(g => <button key={g} type="button" className="chip-btn" aria-pressed={gus.includes(g)} onClick={() => flip('gus', g)}>{g}</button>)}
        </div>
      </div>
      <label className="field pay-pick">희망 연봉
        <select value={min_salary} onChange={e => setCfg({ ...cfg, min_salary: +e.target.value })}>
          {pays.map(v => <option key={v} value={v}>{v ? `${won(v)}만 원 이상` : '상관없음'}</option>)}
        </select>
        <small>예상 범위의 위쪽 기준</small>
      </label>
      <div>
        <h3>회사 조건 <small>{prefs.length} / 3</small></h3>
        <div className="chips" role="group" aria-label="원하는 회사 조건, 3개까지">
          {options.prefs.filter(p => p.id !== 'near').map(({ id, label }) => {
            const Icon = PREF_ICON[id] ?? ShieldCheck
            const on = prefs.includes(id)
            return (
              <button key={id} type="button" className="chip-btn" aria-pressed={on} disabled={!on && prefs.length >= 3} onClick={() => flip('prefs', id)}>
                <Icon size={15} aria-hidden />{label}
              </button>
            )
          })}
        </div>
        {prefs.length > 0 && (
          <label className="must"><input type="checkbox" checked={must} onChange={e => setCfg({ ...cfg, must: e.target.checked })} />고른 조건을 모두 갖춘 회사만</label>
        )}
      </div>
    </div>
  )
}

export function Salary({ salary }) {
  if (salary.low == null) return <span className="salary note-only">{salary.note}</span>
  return <span className="salary"><b>{won(salary.low)}만~{won(salary.high)}만 원</b><em className="tag est">추정</em></span>
}

// 인용문을 공백 없이 이력서 전체와 맞춰 글자마다 0(없음) 1(근거) 2(지금 고른 근거)를 매긴다.
function markLines(lines, quotes) {
  const marks = lines.map(l => new Uint8Array(l.text.length))
  let flat = ''
  const at = [], start = new Map()
  lines.forEach((l, li) => {
    start.set(l.n, flat.length)
    for (let c = 0; c < l.text.length; c++) if (l.text[c].trim()) { flat += l.text[c]; at.push([li, c]) }
  })
  for (const { n, quote, on } of quotes) {
    const q = quote.replace(/\s+/g, ''), level = on ? 2 : 1
    const found = q ? flat.indexOf(q, start.get(n) ?? 0) : -1
    if (found < 0) {
      const li = lines.findIndex(l => l.n === n)
      if (li >= 0) marks[li] = marks[li].map(v => Math.max(v, level))
      continue
    }
    for (let k = found; k < found + q.length; k++) {
      const [li, c] = at[k]
      const from = k > found && at[k - 1][0] === li ? at[k - 1][1] + 1 : c
      for (let x = from; x <= c; x++) marks[li][x] = Math.max(marks[li][x], level)
    }
  }
  return marks
}

export function CvPaper({ lines, quotes = [], focus }) {
  const box = useRef(null)
  const marks = useMemo(() => markLines(lines, quotes), [lines, quotes])
  useEffect(() => {
    const row = focus && box.current.querySelector(`[data-n="${focus.n}"]`)
    if (!row) return
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
    const top = row.offsetTop - box.current.clientHeight / 2 + row.offsetHeight / 2
    box.current.scrollTo({ top, behavior: calm ? 'auto' : 'smooth' })
  }, [focus])
  return (
    <div className="cv" ref={box} tabIndex={0} role="region" aria-label="이력서 원문">
      {lines.map((l, li) => {
        const parts = []
        for (let c = 0; c < l.text.length; c++) {
          const last = parts.at(-1), v = marks[li][c]
          if (last?.v === v) last.t += l.text[c]
          else parts.push({ v, t: l.text[c] })
        }
        return (
          <div key={l.n}>
            {(li === 0 || lines[li - 1].page !== l.page) && <div className="page-label">{l.page}쪽</div>}
            <div className={`ln ${l.kind}`} data-n={l.n}>
              <span className="no" aria-hidden>{l.n}</span>
              <p>{parts.map((p, i) => p.v ? <mark key={`${i}-${p.v}`} className={p.v === 2 ? 'on' : ''}>{p.t}</mark> : p.t)}</p>
            </div>
          </div>
        )
      })}
    </div>
  )
}

export function CompanyRow({ c, open }) {
  return (
    <li className="company">
      <div className="who">
        <h3><button onClick={() => open(c.id)}>{tidy(c.name)}</button></h3>
        <p>{c.industry}</p>
        <p className="tags"><span className="tag">{c.gu}</span>{c.badges.map(b => <span key={b} className="tag green">{b}</span>)}</p>
      </div>
      <div className="cells">
        <p><b>{c.cells}<small>칸</small></b><BandTag band={c.band} />{c.cells > c.cells_before && <span className="tag up">{c.cells_before}칸에서</span>}{c.line != null && <span className="line">기준선 {c.line}점</span>}</p>
        <Meter cells={c.cells} before={c.cells_before} band={c.band} />
        {c.missed ? <p className="missed">{c.missed.map(m => <span key={m} className="tag miss">{m}</span>)}</p> : c.prefs.length > 0 && <p className="hits">{c.prefs.map(p => <span key={p.id} className={p.hit ? 'hit' : ''} title={p.why}>{p.label}<span className="sr">{p.hit ? ' 맞음' : ' 확인 안 됨'}</span></span>)}</p>}
      </div>
      <div className="money">
        <Salary salary={c.salary} />
        <p className={c.net > 0 ? 'net plus' : 'net'}>
          {c.net > 0 ? <TrendingUp size={15} aria-hidden /> : c.net < 0 ? <TrendingDown size={15} aria-hidden /> : null}
          10월 {c.net === 0 ? '변동 없음' : `${c.net > 0 ? '+' : '−'}${Math.abs(c.net)}명`}
        </p>
      </div>
      <ChevronRight className="go" size={18} aria-hidden />
    </li>
  )
}
