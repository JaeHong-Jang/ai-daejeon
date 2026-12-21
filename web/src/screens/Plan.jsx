import { Check, Plus } from 'lucide-react'
import { useCounts } from '../api.js'
import { Courses, SourceLink } from '../parts.jsx'

export default function Plan({ body, analysis, matches, added, toggle, go }) {
  const { missing } = analysis
  const counts = useCounts({ ...body, added: [] }, [{}, ...missing.map(m => ({ added: [m.name] }))])
  const now = counts?.[0].good
  const bands = matches.data?.bands
  const filled = bands ? bands['안정'] + bands['적정'] : null
  const list = missing.map((m, i) => ({ ...m, to: counts?.[i + 1].good })).sort((a, b) => (b.to ?? 0) - (a.to ?? 0) || (b.group === 'required') - (a.group === 'required') || b.weight - a.weight)
  const then = added.length ? filled : list[0]?.to
  if (!missing.length) return <p className="card pad">이 직무에서 요구하는 역량이 모두 이력서에 있습니다.</p>
  return (
    <div className="stack">
      <section className="kpis three now-next" aria-label="채웠을 때">
        <div className="kpi"><h3>지금 안정·적정 회사</h3><p className="num">{now ?? ''}<small>곳</small></p><p>이력서에 있는 역량만으로</p></div>
        <div className="kpi"><h3>{added.length ? '고른 역량을 채우면' : `${list[0].name}부터 채우면`}</h3><p className="num">{then ?? ''}<small>곳</small></p><p>{then > now ? `지금보다 ${then - now}곳 늘어납니다` : '안정·적정 회사 수는 그대로입니다'}</p></div>
        <div className="kpi"><h3>비어 있는 역량</h3><p className="num">{missing.length}<small>개</small></p><button className="link" onClick={() => go('results')}>{added.length ? '채운 상태로 회사 보기' : '회사 찾기'}</button></div>
      </section>
      <section className="card pad" aria-labelledby="h-plan">
        <div className="section-head"><h2 id="h-plan">하나만 채웠을 때</h2><span className="note">안정·적정 회사가 많이 늘어나는 순</span></div>
        <ul className="plan">
          {list.map(m => {
            const on = added.includes(m.name)
            return (
              <li key={m.name} className={on ? 'on' : ''}>
                <div><h3>{m.name} <span className="tag miss">{m.group === 'required' ? '필수' : '우대'}</span></h3><p>{m.source_url ? <>{m.requirement} <SourceLink url={m.source_url} /></> : '공고에서 자주 보이지만 아직 원문을 확인하지 못한 요건입니다.'}</p><Courses of={m} /></div>
                <div className="plan-gain"><p>{counts && (m.to > now ? <>안정·적정 {now}곳 → <b>{m.to}곳</b></> : '하나만으로는 그대로')}</p></div>
                <button className={on ? 'filled' : 'outline'} aria-pressed={on} onClick={() => toggle(m.name)}>{on ? <Check size={16} aria-hidden /> : <Plus size={16} aria-hidden />}{on ? '채웠다면' : '채워 보기'}</button>
              </li>
            )
          })}
        </ul>
      </section>
    </div>
  )
}
