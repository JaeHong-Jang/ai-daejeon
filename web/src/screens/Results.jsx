import { useState } from 'react'
import { ArrowRight, Search, X } from 'lucide-react'
import { BANDS, CompanyTable, Failed, Loading, PrefPicker } from '../parts.jsx'

const SORTS = [['prefs', '조건 맞는 순'], ['cells', '칸 높은 순'], ['salary', '연봉 높은 순'], ['growth', '인원 늘어난 순']]
export default function Results({ options, matches, cfg, setCfg, sort, setSort, band, setBand, q, setQ, added, toggle, retry, open }) {
  const [more, setMore] = useState(false)
  const { data, error, busy } = matches
  if (!data) return error ? <Failed error={error} retry={retry} /> : <Loading>대전 회사를 맞추는 중입니다</Loading>
  const { bands, total, companies, relax, near } = data
  const score = data.score.total
  const count = q ? companies.length : band ? bands[band] : total
  const shown = more ? companies : companies.slice(0, 20)

  return (
    <div className="stack">
      <section className="card filters" aria-label="조건">
        <PrefPicker {...{ options, cfg, setCfg }} />
      </section>
      {added.length > 0 && (
        <p className="applied">채웠다면 적용 중 {added.map(a => <button key={a} className="tag up" onClick={() => toggle(a)} aria-label={`${a} 빼기`}>{a}<X size={13} aria-hidden /></button>)}</p>
      )}

      <section aria-labelledby="h-list">
        <div className="tools">
          <h2 id="h-list">{band || '대전'} 회사 <span>{companies.length < count ? `${count}곳 중 ${companies.length}곳` : `${count}곳`}</span></h2>
          <label className="search"><Search size={17} aria-hidden /><span className="sr">회사 이름</span><input type="search" value={q} placeholder="회사 이름" onChange={e => setQ(e.target.value)} /></label>
          <div className="band-legend" role="group" aria-label="구간만 보기">
            <button aria-pressed={!band} onClick={() => setBand('')}>전체<b>{total}</b></button>
            {BANDS.map(b => (
              <button key={b} data-band={b} aria-pressed={band === b} disabled={!bands[b] && band !== b} onClick={() => setBand(band === b ? '' : b)}><i data-band={b} aria-hidden />{b}<b>{bands[b] ?? 0}</b></button>
            ))}
          </div>
          <div className="seg" role="group" aria-label="정렬">
            {SORTS.map(([id, label]) => <button key={id} aria-pressed={sort === id} onClick={() => setSort(id)}>{label}</button>)}
          </div>
        </div>
        {error && <Failed error={error} retry={retry} />}
        {relax.length > 0 && (
          <div className="no-match" role="status">
            <h2>{total ? `조건에 맞는 회사가 ${total}곳뿐입니다` : '조건에 모두 맞는 회사가 없습니다'}</h2>
            <p>이렇게 바꾸면 더 볼 수 있습니다.</p>
            <div className="chips">
              {relax.map(w => <button key={w.label} className="chip-btn" onClick={() => setCfg({ ...cfg, ...w.patch })}>{w.label}<b>{w.count}곳</b><ArrowRight size={15} aria-hidden /></button>)}
            </div>
          </div>
        )}
        {!companies.length && !relax.length && <p className="empty">{q ? `‘${q}’에 맞는 회사가 없습니다. 이름을 줄여서 다시 찾아보세요.` : '이 구간에는 맞는 회사가 없습니다.'}</p>}
        {companies.length > 0 && <div className={`card ${busy ? 'busy' : ''}`} aria-busy={busy}><CompanyTable list={shown} open={open} score={score} /></div>}
        {near.length > 0 && (
          <>
            <h2 className="near-title">조건에 가장 가까운 회사</h2>
            <div className="card"><CompanyTable list={near} open={open} score={score} /></div>
          </>
        )}
        {shown.length < companies.length && <button className="outline more" onClick={() => setMore(true)}>{companies.length - shown.length}곳 더 보기</button>}
      </section>
    </div>
  )
}
