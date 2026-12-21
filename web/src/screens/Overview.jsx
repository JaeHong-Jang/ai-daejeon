import { ArrowRight } from 'lucide-react'
import { useCounts } from '../api.js'
import { GU, VIEW } from '../daejeon.js'
import { BANDS, CompanyTable, Failed, Loading } from '../parts.jsx'

export default function Overview({ options, body, analysis, matches, jobTotal, go, open, showBand, showGu }) {
  const { data, error } = matches
  const gu = useCounts(body, options.gus.map(g => ({ gus: [g] })))
  if (!data) return error ? <Failed error={error} /> : <Loading>대전 회사를 맞추는 중입니다</Loading>
  const { score, bands, boost, companies, total } = data
  const good = bands['안정'] + bands['적정']
  const added = body.added.length > 0
  const most = Math.max(1, ...(gu ?? []).map(g => g.good))
  return (
    <div className="stack">
      <div className="page-head">
        <h1>{score.gate ? '필수 역량을 절반 이상 채우면 넣어 볼 회사가 생깁니다' : `${added ? '채웠다면 ' : ''}대전 회사 ${total}곳 중 ${good}곳의 기준선을 넘었습니다`}</h1>
        <p>{score.gate ? '필수 역량이 절반이 안 되면 어느 회사든 4칸까지만 나옵니다.' : '기준선을 넘은 회사가 안정·적정, 못 넘은 회사가 소신·도전·위험입니다. 기준선은 회사마다 다른 추정 점수입니다.'}</p>
      </div>
      <section className="kpis" aria-label="요약">
        <button className="kpi" onClick={() => go('about')}><h3>내 점수</h3><p className="num">{Math.round(score.total)}<small>점</small></p><p>{score.gate ? '필수 역량이 절반이 안 돼 최대 4칸' : `${analysis.job.name}, 100점 만점`}</p></button>
        <button className="kpi" onClick={() => go('results')}><h3>안정·적정 회사</h3><p className="num">{good}<small>곳</small></p><p>기준선을 넘은 회사</p></button>
        <button className="kpi" onClick={() => go('skills')}><h3>근거가 있는 역량</h3><p className="num">{analysis.skills.length}<small>개</small></p><p>직무 역량 {analysis.skills.length + analysis.missing.length}개 가운데</p></button>
        <button className="kpi" onClick={() => go('plan')}><h3>먼저 채울 역량</h3><p className="num word">{boost?.name ?? '없음'}</p><p>{!boost ? '모두 갖췄습니다' : boost.to > boost.from && boost.from === good ? `안정·적정이 ${boost.to}곳으로 늘어납니다` : '점수가 가장 많이 오릅니다'}</p></button>
      </section>
      <div className="split wide">
        <section className="card" aria-labelledby="h-top">
          <div className="section-head in"><h2 id="h-top">지금 넣어 볼 회사</h2><button className="link" onClick={() => go('results')}>{total}곳 모두 보기<ArrowRight size={15} aria-hidden /></button></div>
          <CompanyTable list={companies.slice(0, 7)} open={open} short />
        </section>
        <section className="card pad" aria-labelledby="h-gu">
          <div className="section-head"><h2 id="h-gu">위치별 안정·적정 회사</h2></div>
          <svg className="map" viewBox={VIEW} role="group" aria-label="대전 지도">
            {options.gus.map((g, i) => {
              const n = gu?.[i].good ?? 0, share = n / most
              return (
                <g key={g} role="button" tabIndex={0} aria-label={`${g} ${n}곳 보기`} className={share > .45 ? 'dark' : ''} onClick={() => showGu(g)} onKeyDown={e => e.key === 'Enter' && showGu(g)}>
                  <path d={GU[g].d} style={{ fillOpacity: gu ? .1 + share * .9 : .08 }} />
                  <text x={GU[g].x} y={GU[g].y - 2}>{g}</text>
                  <text x={GU[g].x} y={GU[g].y + 17} className="n">{gu ? `${n}곳` : ''}</text>
                </g>
              )
            })}
          </svg>
          <div className="band-legend" role="group" aria-label="구간별 회사 보기">
            {BANDS.map(b => <button key={b} disabled={!bands[b]} onClick={() => showBand(b)}><i data-band={b} aria-hidden />{b}<b>{bands[b] ?? 0}</b></button>)}
          </div>
        </section>
      </div>
    </div>
  )
}
