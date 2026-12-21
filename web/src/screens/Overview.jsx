import { ArrowRight } from 'lucide-react'
import { useCounts } from '../api.js'
import { BANDS, CompanyRow, Failed, Loading } from '../parts.jsx'

const SCORE = [['required', '필수 역량'], ['preferred', '우대 역량'], ['experience', '경험'], ['certs', '자격·성과']]

export default function Overview({ options, body, analysis, matches, jobTotal, toggle, go, open, showBand, showGu }) {
  const { data, error } = matches
  const gu = useCounts(body, options.gus.map(g => ({ gus: [g] })))
  if (!data) return error ? <Failed error={error} /> : <Loading>대전 회사를 맞추는 중입니다</Loading>
  const { score, bands, boost, companies, total } = data
  const good = bands['안정'] + bands['적정']
  const most = Math.max(1, ...BANDS.map(b => bands[b])), mostGu = Math.max(1, ...(gu ?? []).map(g => g.total))
  return (
    <div className="stack">
      <section className="kpis" aria-label="요약">
        <div className="kpi main">
          <h3>{analysis.job.name} 점수</h3>
          <p className="big"><b>{Math.round(score.total)}</b>점</p>
          <p>{score.gate ? '필수 역량이 절반이 안 돼 최대 4칸입니다' : `대전 회사 ${jobTotal}곳에 넣어 봤습니다`}</p>
        </div>
        <div className="kpi">
          <h3>안정·적정 회사</h3>
          <p className="big"><b>{good}</b>곳</p>
          <button className="link" onClick={() => go('results')}>회사 찾기<ArrowRight size={15} aria-hidden /></button>
        </div>
        <div className="kpi">
          <h3>먼저 채울 역량</h3>
          {boost ? <><p className="boost">{boost.name}</p><p>{boost.to > boost.from && boost.from === good ? <>{boost.from}곳 → <b>{boost.to}곳</b></> : '점수가 가장 많이 오릅니다'}</p></> : <p>모두 있습니다</p>}
          {boost && <button className="link" onClick={() => go('plan')}>채울 역량<ArrowRight size={15} aria-hidden /></button>}
        </div>
        <div className="kpi">
          <h3>점수 구성</h3>
          <div className="bars">
            {SCORE.map(([id, label]) => (
              <div className="bar-row" key={id}><span>{label}</span><span className="track"><i style={{ width: `${score[id]}%` }} /></span><b>{Math.round(score[id])}</b></div>
            ))}
          </div>
        </div>
      </section>

      <div className="split">
        <section className="card top-list" aria-labelledby="h-top">
          <div className="section-head"><h2 id="h-top">지금 넣어 볼 회사</h2><button className="link" onClick={() => go('results')}>{total}곳 모두 보기<ArrowRight size={15} aria-hidden /></button></div>
          <ul className="companies compact">{companies.slice(0, 5).map(c => <CompanyRow key={c.id} c={c} open={open} />)}</ul>
        </section>
        <div className="stack">
          <section className="card pad" aria-labelledby="h-band">
            <div className="section-head"><h2 id="h-band">구간별 회사</h2></div>
            <div className="picks">
              {BANDS.map(b => (
                <button key={b} data-band={b} disabled={!bands[b]} onClick={() => showBand(b)}><span>{b}</span><span className="track"><i style={{ width: `${100 * bands[b] / most}%` }} /></span><b>{bands[b]}곳</b></button>
              ))}
            </div>
          </section>
          <section className="card pad" aria-labelledby="h-gu">
            <div className="section-head"><h2 id="h-gu">위치별 회사</h2><span className="note">진한 색은 안정·적정</span></div>
            <div className="picks">
              {options.gus.map((g, i) => (
                <button key={g} disabled={!gu?.[i].total} onClick={() => showGu(g)}><span>{g}</span><span className="track two">{gu && <><i style={{ width: `${100 * gu[i].total / mostGu}%` }} /><i style={{ width: `${100 * gu[i].good / mostGu}%` }} /></>}</span><b>{gu ? `${gu[i].total}곳` : ''}</b></button>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  )
}
