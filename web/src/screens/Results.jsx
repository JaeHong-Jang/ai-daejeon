import { useState } from 'react'
import { ArrowRight, ChevronRight, Printer, Search, TrendingDown, TrendingUp, X } from 'lucide-react'
import { BANDS, BandTag, Failed, Loading, Meter, PrefPicker, Salary, tidy } from '../parts.jsx'

const SORTS = [['prefs', '조건 맞는 순'], ['cells', '칸 높은 순'], ['salary', '연봉 높은 순'], ['growth', '인원 늘어난 순']]
const SCORE = [['required', '필수 역량'], ['preferred', '우대 역량'], ['experience', '경험'], ['certs', '자격·성과']]

export default function Results({ options, analysis, matches, jobTotal, cfg, setCfg, sort, setSort, band, setBand, q, setQ, added, toggle, retry, open, print }) {
  const [more, setMore] = useState(false)
  const { data, error, busy } = matches
  if (!data) return error ? <Failed error={error} retry={retry} /> : <Loading>대전 회사를 맞추는 중입니다</Loading>
  const { score, bands, total, companies, relax, near, boost } = data
  const count = q ? companies.length : band ? bands[band] : total
  const shown = more ? companies : companies.slice(0, 20)
  const good = (bands['안정'] ?? 0) + (bands['적정'] ?? 0)
  const sum = BANDS.reduce((a, b) => a + (bands[b] ?? 0), 0) || 1

  return (
    <div className="stack">
      <section className="kpis" aria-label="요약">
        <div className="kpi main">
          <h1>{analysis.job.name}</h1>
          <p className="big"><b>{Math.round(score.total)}</b>점</p>
          <p>{score.gate ? '필수 역량이 절반이 안 돼 최대 4칸까지만 나옵니다' : `대전 회사 ${jobTotal}곳에 넣어 봤습니다`}</p>
        </div>
        <div className="kpi">
          <h3>안정·적정 회사</h3>
          <p className="big"><b>{good}</b>곳</p>
          <div className="band-bar" aria-hidden>{BANDS.map(b => bands[b] > 0 && <i key={b} data-band={b} style={{ flexGrow: bands[b] / sum }} />)}</div>
        </div>
        <div className="kpi">
          <h3>먼저 채울 역량</h3>
          {boost ? (
            <>
              <p className="boost">{boost.name}</p>
              <p>{boost.to > boost.from && boost.from === good ? <>안정·적정 {boost.from}곳 → <b>{boost.to}곳</b></> : '점수가 가장 많이 오릅니다'}</p>
              <button className="outline" onClick={() => toggle(boost.name)}>채웠다면 보기</button>
            </>
          ) : <p>이 직무의 역량이 모두 있습니다</p>}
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

      <div className="split list">
        <aside className="card filters" aria-label="조건">
          <div>
            <h3>구간</h3>
            <div className="band-legend" role="group" aria-label="구간만 보기">
              {BANDS.map(b => (
                <button key={b} data-band={b} aria-pressed={band === b} disabled={!bands[b] && band !== b} onClick={() => setBand(band === b ? '' : b)}><i aria-hidden />{b}<b>{bands[b] ?? 0}곳</b></button>
              ))}
            </div>
          </div>
          <PrefPicker {...{ options, cfg, setCfg }} />
          {added.length > 0 && (
            <div>
              <h3>채웠다면</h3>
              <p className="applied">{added.map(a => <button key={a} className="tag up" onClick={() => toggle(a)} aria-label={`${a} 빼기`}>{a}<X size={13} aria-hidden /></button>)}</p>
            </div>
          )}
          <p className="muted">입사·퇴사 인원은 2026년 10월 국민연금 자료입니다.</p>
        </aside>

      <section aria-labelledby="h-list">
        <div className="tools">
          <h2 id="h-list">{band || '대전'} 회사 <span>{companies.length < count ? `${count}곳 중 ${companies.length}곳` : `${count}곳`}</span></h2>
          <button className="outline" onClick={print} disabled={!companies.length}><Printer size={16} aria-hidden />상담용 한 장</button>
          <label className="search"><Search size={17} aria-hidden /><span className="sr">회사 이름</span><input type="search" value={q} placeholder="회사 이름" onChange={e => setQ(e.target.value)} /></label>
          <div className="seg" role="group" aria-label="정렬">
            {SORTS.map(([id, label]) => <button key={id} aria-pressed={sort === id} onClick={() => setSort(id)}>{label}</button>)}
          </div>
        </div>
        {error && <Failed error={error} retry={retry} />}
        {relax.length > 0 && (
          <div className="no-match" role="status">
            <h3>{total ? `조건에 맞는 회사가 ${total}곳뿐입니다` : '조건에 모두 맞는 회사가 없습니다'}</h3>
            <p>이렇게 바꾸면 더 볼 수 있습니다.</p>
            <div className="chips">
              {relax.map(w => <button key={w.label} className="chip-btn" onClick={() => setCfg({ ...cfg, ...w.patch })}>{w.label}<b>{w.count}곳</b><ArrowRight size={15} aria-hidden /></button>)}
            </div>
          </div>
        )}
        {!companies.length && !relax.length && <p className="empty">{q ? `‘${q}’에 맞는 회사가 없습니다. 이름을 줄여서 다시 찾아보세요.` : '이 구간에는 맞는 회사가 없습니다.'}</p>}
        {companies.length > 0 && <ul className={`companies ${busy ? 'busy' : ''}`} aria-busy={busy}>{shown.map(c => <Row key={c.id} c={c} open={open} />)}</ul>}
        {near.length > 0 && (
          <>
            <h3 className="near-title">조건에 가장 가까운 회사</h3>
            <ul className="companies">{near.map(c => <Row key={c.id} c={c} open={open} />)}</ul>
          </>
        )}
        {shown.length < companies.length && <button className="outline more" onClick={() => setMore(true)}>{companies.length - shown.length}곳 더 보기</button>}
      </section>
      </div>
    </div>
  )
}

function Row({ c, open }) {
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
