import { useEffect, useState } from 'react'
import { api, useCounts } from '../api.js'
import { BandTag, Failed, Loading, PAY, tidy, won } from '../parts.jsx'

const LO = 2000, HI = 6000
const at = v => `${Math.min(100, Math.max(0, (v - LO) / (HI - LO) * 100))}%`

export default function Pay({ body, cfg, setCfg, open }) {
  const [list, setList] = useState(null)
  const [error, setError] = useState('')
  const wish = cfg.min_salary
  const steps = PAY.filter(Boolean)
  const counts = useCounts(body, steps.map(v => ({ min_salary: v })))
  const key = JSON.stringify(body)
  useEffect(() => {
    let live = true
    // 한 번에 60곳까지만 오므로 안정과 적정을 따로 받아 합친다
    Promise.all(['', '안정', '적정'].map(band => api('matches', { ...body, sort: 'salary', q: '', band }))).then(
      ([d, a, b]) => live && setList({ ...d, good: [...a.companies, ...b.companies].sort((x, y) => (y.salary.high ?? 0) - (x.salary.high ?? 0)) }),
      e => live && setError(e.message))
    return () => { live = false }
  }, [key])
  if (!list) return error ? <Failed error={error} /> : <Loading>연봉을 모으는 중입니다</Loading>
  const good = list.bands['안정'] + list.bands['적정']
  const shown = list.good.slice(0, 12)
  const rows = shown.length ? shown : list.companies.slice(0, 12)
  return (
    <div className="stack">
      <section className="kpis three" aria-label="희망 연봉">
        <div className="kpi">
          <h3><label htmlFor="wish">희망 연봉</label></h3>
          <select id="wish" value={wish} onChange={e => setCfg({ ...cfg, min_salary: +e.target.value })}>
            {[...new Set([...PAY, wish])].sort((a, b) => a - b).map(v => <option key={v} value={v}>{v ? `${won(v)}만 원 이상` : '상관없음'}</option>)}
          </select>
          <p>{wish ? `한 달 약 ${won(Math.round(wish / 12))}만 원, 세금 떼기 전` : '고르면 모든 화면에 함께 적용됩니다'}</p>
        </div>
        <div className="kpi"><h3>{wish ? '희망 연봉에 닿는 회사' : '이 직무의 회사'}</h3><p className="num">{list.total}<small>곳</small></p><p>이 직무의 대전 회사 {list.pool}곳 가운데</p></div>
        <div className="kpi"><h3>그중 안정·적정</h3><p className="num">{good}<small>곳</small></p><p>지금 이력서로 6칸 이상</p></div>
      </section>
      {!list.total && list.relax.length > 0 && (
        <div className="no-match"><h2>조건에 맞는 회사가 없습니다</h2><div className="chips">{list.relax.map(w => <button key={w.label} className="chip-btn" onClick={() => setCfg({ ...cfg, ...w.patch })}>{w.label}<b>{w.count}곳</b></button>)}</div></div>
      )}
      <div className="split pay-split">
        <section className="card pad" aria-labelledby="h-range">
          <div className="section-head"><h2 id="h-range">{shown.length ? '안정·적정 회사의 예상 신입 연봉' : '예상 신입 연봉'}</h2><span className="tag">추정</span></div>
          <p className="pay-axis"><span>{won(LO)}만</span><span>{won(HI)}만 원</span></p>
          <ul className="ranges">
            {rows.map(c => (
              <li key={c.id}>
                <button onClick={() => open(c.id)}>{tidy(c.name)}</button>
                <BandTag band={c.band} />
                {c.salary.low == null ? <span className="note-only">{c.salary.note}</span> : (
                  <>
                    <span className="pay-bar" aria-hidden><i style={{ left: at(c.salary.low), width: `calc(${at(c.salary.high)} - ${at(c.salary.low)})` }} />{wish > 0 && <em style={{ left: at(wish) }} />}</span>
                    <b>{won(c.salary.low)}만~{won(c.salary.high)}만<small>전 직원 평균 {won(c.salary.avg)}만</small></b>
                  </>
                )}
              </li>
            ))}
          </ul>
          <p className="muted">회사 평균 연봉과 같은 규모 신입 평균으로 추정했습니다. 공공기관은 공시된 초임입니다.</p>
        </section>
        <section className="card pad" aria-labelledby="h-steps">
          <div className="section-head"><h2 id="h-steps">희망 연봉을 바꾸면</h2></div>
          <table className="plain-table pick">
            <thead><tr><th scope="col">희망 연봉</th><th scope="col">닿는 회사</th><th scope="col">안정·적정</th></tr></thead>
            <tbody>{steps.map((v, i) => <tr key={v} className={wish === v ? 'on' : ''}><th scope="row"><button onClick={() => setCfg({ ...cfg, min_salary: v })}>{won(v)}만 원 이상</button></th><td>{counts ? `${counts[i].total}곳` : ''}</td><td><b>{counts ? `${counts[i].good}곳` : ''}</b></td></tr>)}</tbody>
          </table>
        </section>
      </div>
    </div>
  )
}
