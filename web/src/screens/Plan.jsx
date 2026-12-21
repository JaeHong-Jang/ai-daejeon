import { Check, Plus } from 'lucide-react'
import { useCounts } from '../api.js'
import { SourceLink } from '../parts.jsx'

export default function Plan({ body, analysis, matches, added, toggle, go }) {
  const { missing } = analysis
  const counts = useCounts({ ...body, added: [] }, [{}, ...missing.map(m => ({ added: [m.name] }))])
  const now = counts?.[0].good
  const bands = matches.data?.bands
  const filled = bands ? bands['안정'] + bands['적정'] : null
  const list = missing.map((m, i) => ({ ...m, to: counts?.[i + 1].good })).sort((a, b) => (b.to ?? 0) - (a.to ?? 0) || (b.group === 'required') - (a.group === 'required') || b.weight - a.weight)
  const top = Math.max(1, ...list.map(m => m.to ?? 0))
  if (!missing.length) return <p className="card pad">이 직무에서 요구하는 역량이 모두 이력서에 있습니다.</p>
  return (
    <div className="stack">
      <section className="kpis three" aria-label="채웠을 때">
        <div className="kpi main"><h3>채웠다면 안정·적정 회사</h3><p className="big"><b>{filled ?? ''}</b>곳</p><p>{added.length ? added.join(', ') : '아래에서 채울 역량을 눌러 보세요'}</p></div>
        <div className="kpi"><h3>지금</h3><p className="big"><b>{now ?? ''}</b>곳</p><p>이력서에 있는 역량만으로</p></div>
        <div className="kpi"><h3>비어 있는 역량</h3><p className="big"><b>{missing.length}</b>개</p><button className="link" onClick={() => go('results')}>채운 상태로 회사 보기</button></div>
      </section>
      <section className="card pad" aria-labelledby="h-plan">
        <div className="section-head"><h2 id="h-plan">하나만 채웠을 때</h2><span className="note">안정·적정 회사가 많이 늘어나는 순</span></div>
        <ul className="plan">
          {list.map(m => {
            const on = added.includes(m.name)
            return (
              <li key={m.name} className={on ? 'on' : ''}>
                <div><h3>{m.name} <span className="tag miss">{m.group === 'required' ? '필수' : '우대'}</span></h3><p>{m.source_url ? <>{m.requirement} <SourceLink url={m.source_url} /></> : '공고에서 자주 보이지만 아직 원문을 확인하지 못한 요건입니다.'}</p></div>
                <div className="plan-gain"><span className="track two gainbar">{counts && <><i style={{ width: `${100 * m.to / top}%` }} /><i style={{ width: `${100 * now / top}%` }} /></>}</span><p>{counts && (m.to > now ? <>{now}곳 → <b>{m.to}곳</b></> : '하나만으로는 그대로')}</p></div>
                <button className={on ? 'filled' : 'outline'} aria-pressed={on} onClick={() => toggle(m.name)}>{on ? <Check size={16} aria-hidden /> : <Plus size={16} aria-hidden />}{on ? '채웠다면' : '채워 보기'}</button>
              </li>
            )
          })}
        </ul>
      </section>
    </div>
  )
}
