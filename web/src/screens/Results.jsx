import { useState } from 'react'
import { ChevronRight, Search, TrendingDown, TrendingUp, X } from 'lucide-react'
import { BANDS, BandTag, Failed, Loading, Meter, PrefPicker, Salary, SectionHead, tidy } from '../parts.jsx'

const SORTS = [['prefs', '조건 맞는 순'], ['cells', '칸 높은 순'], ['salary', '연봉 높은 순'], ['growth', '인원 늘어난 순']]
const SCORE = [['required', '필수 역량'], ['preferred', '우대 역량'], ['experience', '경험'], ['certs', '자격·성과']]

export default function Results({ options, analysis, matches, jobTotal, cfg, setCfg, sort, setSort, band, setBand, q, setQ, added, toggle, retry, open }) {
  const [more, setMore] = useState(false)
  const { data, error, busy } = matches
  if (!data) return error ? <Failed error={error} retry={retry} /> : <Loading>대전 회사를 맞추는 중입니다</Loading>
  const { score, bands, total, companies } = data
  const count = q ? companies.length : band ? bands[band] : total
  const shown = more ? companies : companies.slice(0, 20)
  const sum = BANDS.reduce((a, b) => a + (bands[b] ?? 0), 0) || 1

  return (
    <div className="stack">
      <div className="split even">
        <section className="board score">
          <p className="board-label">{analysis.job.name} 모의지원 점수</p>
          <p className="big"><b>{Math.round(score.total)}</b>점 <span>/ 100점</span></p>
          <p className="board-note">{score.gate ? '필수 역량이 절반이 안 돼 최대 4칸까지만 나옵니다' : `대전 회사 ${jobTotal}곳과 맞췄습니다`}</p>
        </section>
        <section className="card pad column" aria-label="점수와 구간">
          <div className="bars">
            {SCORE.map(([id, label]) => (
              <div className="bar-row" key={id}><span>{label}</span><span className="track"><i style={{ width: `${score[id]}%` }} /></span><b>{Math.round(score[id])}</b></div>
            ))}
          </div>
          <div className="band-bar" aria-hidden>{BANDS.map(b => bands[b] > 0 && <i key={b} data-band={b} style={{ flexGrow: bands[b] / sum }} />)}</div>
          <div className="band-legend" role="group" aria-label="구간만 보기">
            {BANDS.map(b => (
              <button key={b} data-band={b} aria-pressed={band === b} disabled={!bands[b] && band !== b} onClick={() => setBand(band === b ? '' : b)}><i aria-hidden />{b} <b>{bands[b] ?? 0}곳</b></button>
            ))}
          </div>
        </section>
      </div>

      <section className="card pad" aria-labelledby="h-list">
        <SectionHead no="01" id="h-list" title="대전 회사" note={`${band} ${companies.length < count ? `${count}곳 중 ${companies.length}곳` : `${count}곳`}`} />
        <PrefPicker {...{ options, cfg, setCfg }} />
        <div className="tools">
          <div className="seg" role="group" aria-label="정렬">
            {SORTS.map(([id, label]) => <button key={id} aria-pressed={sort === id} onClick={() => setSort(id)}>{label}</button>)}
          </div>
          <label className="search"><Search size={16} aria-hidden /><span className="sr">회사 이름</span><input type="search" value={q} placeholder="회사 이름" onChange={e => setQ(e.target.value)} /></label>
        </div>
        <p className="muted as-of">입사·퇴사 인원은 2026년 10월 국민연금 자료입니다</p>
        {added.length > 0 && (
          <p className="applied">채웠다면 적용 중
            {added.map(a => <button key={a} className="tag est" onClick={() => toggle(a)} aria-label={`${a} 빼기`}>{a}<X size={13} aria-hidden /></button>)}
          </p>
        )}
        {error && <Failed error={error} retry={retry} />}
        {!companies.length && <p className="empty">{q ? `‘${q}’에 맞는 회사가 없습니다.` : '맞는 회사가 없습니다.'}</p>}
        <ul className={`companies ${busy ? 'busy' : ''}`} aria-busy={busy}>
          {shown.map(c => (
            <li key={c.id} className="company">
              <div className="who">
                <h3><button onClick={() => open(c.id)}>{tidy(c.name)}</button></h3>
                <p>{c.industry}</p>
                <p className="tags"><span className="tag">{c.gu}</span>{c.badges.map(b => <span key={b} className="tag green">{b}</span>)}</p>
              </div>
              <div className="cells">
                <p><b>{c.cells}칸</b><BandTag band={c.band} />{c.cells > c.cells_before && <span className="tag est">{c.cells_before}칸에서</span>}</p>
                <Meter cells={c.cells} before={c.cells_before} band={c.band} />
                {c.prefs.length > 0 && <p className="hits">{c.prefs.map(p => <span key={p.id} className={p.hit ? 'hit' : ''} title={p.why}>{p.label}<span className="sr">{p.hit ? ' 맞음' : ' 확인 안 됨'}</span></span>)}</p>}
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
          ))}
        </ul>
        {shown.length < companies.length && <button className="outline more" onClick={() => setMore(true)}>{companies.length - shown.length}곳 더 보기</button>}
      </section>
    </div>
  )
}
