import { useEffect, useRef, useState } from 'react'
import { ArrowLeft, Check, ExternalLink, Plus } from 'lucide-react'
import { api } from '../api.js'
import { BandTag, Failed, Loading, Meter, SectionHead, SourceLink, won } from '../parts.jsx'

const SCALE = [['도전', 3], ['소신', 2], ['적정', 2], ['안정', 3]]

export default function Company({ id, body, analysis, added, toggle, back }) {
  const [co, setCo] = useState(null)
  const [error, setError] = useState('')
  const [gap, setGap] = useState(null)
  const [gapError, setGapError] = useState('')
  const [tick, setTick] = useState(0)
  const [heroGone, setHeroGone] = useState(false)
  const hero = useRef(null)
  const seq = useRef(0)

  // 체크할 때마다 다시 부른다. AI를 거치지 않아 바로 돌아온다.
  useEffect(() => {
    const mine = ++seq.current
    api('company', { ...body, id }).then(
      d => mine === seq.current && (setCo(d), setError('')),
      e => mine === seq.current && setError(e.message),
    )
  }, [id, added, tick])

  // 보완 문장은 "채웠다면"을 뺀 원래 이력서로 회사마다 한 번만 받는다.
  useEffect(() => {
    let live = true
    setGapError('')
    const evidence = Object.fromEntries(analysis.skills.map(s => [s.name, s.evidence[0]?.quote ?? '']))
    api('gap', { ...body, id, added: [], evidence }).then(d => live && setGap(d), e => live && setGapError(e.message))
    return () => { live = false }
  }, [id, tick])

  const ready = Boolean(co)
  useEffect(() => {
    if (!ready) return
    const watch = new IntersectionObserver(([e]) => setHeroGone(!e.isIntersecting && e.boundingClientRect.top < 0))
    watch.observe(hero.current)
    return () => watch.disconnect()
  }, [ready])

  const retry = () => { setError(''); setTick(t => t + 1) }
  const Back = <button className="link back" onClick={back}><ArrowLeft size={16} aria-hidden />결과로</button>
  if (!co) return <div className="stack">{Back}{error ? <Failed error={error} retry={retry} /> : <Loading>회사 자료를 불러오는 중입니다</Loading>}</div>

  const { cells, cells_before: before, band, cut, salary, salary_basis: basis, passers } = co
  const up = cells - before
  const lo = 2000, hi = Math.max(6000, salary.high ?? 0, salary.avg ?? 0, basis.baseline ?? 0) + 200
  const at = v => `${Math.min(100, Math.max(0, (v - lo) / (hi - lo) * 100))}%`

  return (
    <div className="stack">
      <div className={`float ${heroGone ? 'show' : ''}`} aria-hidden={!heroGone}>
        <div className="wrap">
          <span className="float-name">{co.name}</span>
          <b>{up > 0 && <small>{before}칸 → </small>}{cells}칸</b><BandTag band={band} />
          <Meter cells={cells} before={before} band={band} />
        </div>
      </div>

      {Back}
      <div className="heading">
        <div>
          <h1>{co.name}</h1>
          <p className="meta"><span>{co.industry}</span><span>{co.gu} {co.dong}</span><span>{won(co.members)}명</span>{co.badges.map(b => <span key={b} className="tag green">{b}</span>)}</p>
        </div>
        <a className="outline" href={co.search_url} target="_blank" rel="noreferrer">채용 공고 찾기<ExternalLink size={15} aria-hidden /><span className="sr">(새 창)</span></a>
      </div>
      {error && <Failed error={error} retry={retry} />}

      <div className="split report">
        <div className="stack">
          <section className="board result" ref={hero} aria-label="모의지원 결과">
            <p className="board-label">{analysis.job.name} 모의지원</p>
            <p className="big" aria-live="polite" aria-atomic="true">
              {up > 0 && <><s>{before}칸</s><span className="arrow" aria-label="에서">→</span></>}
              <b key={cells} className={up > 0 ? 'pop' : ''}>{cells}</b>칸 <span className="dotted">· {band}</span>
              {up > 0 && <em>+{up}칸</em>}
            </p>
            <Meter cells={cells} before={before} band={band} size="large" />
            <div className="scale" aria-hidden>{SCALE.map(([b, n]) => <span key={b} className={b === band ? 'on' : ''} style={{ gridColumn: `span ${n}` }}>{b}</span>)}</div>
            <p className="board-note">{added.length ? `채웠다면: ${added.join(', ')}` : '보완할 점을 체크하면 칸이 바로 다시 계산됩니다'}</p>
          </section>

          {gap && (
            <section className="card pad" aria-labelledby="h-good">
              <SectionHead no="01" id="h-good" title="강점" note={`${gap.strengths.length}개`} />
              <p>{gap.summary}</p>
              {gap.strengths.map(s => (
                <div className="strength" key={s.name}>
                  <h3><Check size={16} aria-hidden />{s.name}</h3>
                  <blockquote>{s.quote}</blockquote>
                  <p>{s.text}</p>
                </div>
              ))}
            </section>
          )}
        </div>

        <section className="card pad gaps" aria-labelledby="h-gap">
          <SectionHead no="02" id="h-gap" title="보완할 점" note="채웠다면 몇 칸이 될까" />
          {gapError ? <Failed error={gapError} retry={retry} />
            : !gap ? <Loading>채우면 몇 칸 오르는지 계산하는 중입니다</Loading>
            : !gap.gaps.length ? <p>이 직무에서 요구하는 역량이 모두 이력서에 있습니다.</p>
            : gap.gaps.map(g => {
              const on = added.includes(g.name)
              return (
                <article key={g.name} className={`gap ${on ? 'on' : ''}`}>
                  <div className="gap-head">
                    <h3>{g.name}</h3><span className="tag miss">{g.group === 'required' ? '필수' : '우대'}</span>
                    <span className="gain">{g.gain > 0 ? <>{gap.cells}칸 → <b>{g.to_cells}칸</b> {g.to_band}</> : '이것만으로는 칸이 그대로'}</span>
                  </div>
                  <p>{g.action}</p>
                  {g.source_url && <blockquote>{g.requirement} <SourceLink url={g.source_url} /></blockquote>}
                  <label className="fill">
                    <input type="checkbox" checked={on} onChange={() => toggle(g.name)} />
                    <span className="box" aria-hidden>{on ? <Check size={15} /> : <Plus size={15} />}</span>
                    {g.name}, 채웠다면
                  </label>
                </article>
              )
            })}
        </section>
      </div>

      <div className="split even">
        <section className="card pad" aria-labelledby="h-cut">
          <SectionHead no="03" id="h-cut" title="왜 이 칸인가" note="모의 기준선" />
          <div className="versus">
            <span className="track tall"><i style={{ width: `${cut.mine}%` }} /><em style={{ left: `${cut.line}%` }} /></span>
            <p><span>내 점수 <b>{cut.mine}</b></span><span>이 회사 기준선 <b>{cut.line}</b></span></p>
          </div>
          <dl className="factors">
            {cut.factors.map(f => (
              <div key={f.label}><dt>{f.label}</dt><dd><span className="track"><i style={{ width: `${f.level * 100}%` }} /></span>{f.text}</dd></div>
            ))}
          </dl>
        </section>

        <section className="card pad" aria-labelledby="h-pay">
          <SectionHead no="04" id="h-pay" title="예상 신입 연봉" note={<span className="tag est">추정</span>} />
          {salary.capped ? <p className="pay"><b>상한 도달</b> · 이보다 높을 수 있음</p> : (
            <>
              <p className="pay"><b>{won(salary.low)}만~{won(salary.high)}만 원</b></p>
              <div className="pay-bar" aria-hidden>
                <i style={{ left: at(salary.low), width: `calc(${at(salary.high)} - ${at(salary.low)})` }} />
                {basis.baseline && <em style={{ left: at(basis.baseline) }} />}
              </div>
              <p className="pay-axis" aria-hidden><span>{won(lo)}만</span><span>{won(hi)}만</span></p>
            </>
          )}
          {basis.baseline && <p className="base"><i aria-hidden />{basis.baseline_label} <b>{won(basis.baseline)}만 원</b></p>}
          <p>{basis.text}</p>
          <details><summary>계산식 보기</summary><p className="formula">{basis.formula}</p></details>
        </section>
      </div>

      <div className="split even">
        <section className="card pad" aria-labelledby="h-sig">
          <SectionHead no="05" id="h-sig" title="회사 신호" />
          <dl className="facts">{co.signals.map(s => <div key={s.label}><dt>{s.label}</dt><dd>{s.value}</dd></div>)}</dl>
          {co.prefs.length > 0 && (
            <ul className="matched">{co.prefs.map(p => <li key={p.id} className={p.hit ? 'hit' : ''}><b>{p.label}</b><span>{p.why}</span></li>)}</ul>
          )}
        </section>

        <section className="card pad" aria-labelledby="h-pass">
          <SectionHead no="06" id="h-pass" title="합격자와 비교하면" />
          <p className="sample-note">예시 표본 {passers.n}명 · 실제 합격자 아님</p>
          <div className="bars">
            {passers.bars.map(b => (
              <div className="bar-row pass" key={b.name}>
                <span>{b.name}</span><span className="track"><i style={{ width: `${b.rate * 100}%` }} /></span><b>{Math.round(b.rate * 100)}%</b>
                <span className={`tag ${b.mine ? 'green' : 'miss'}`}>{b.mine ? '있음' : '없음'}</span>
              </div>
            ))}
          </div>
          <p className="muted">실제 합격자 자료가 모이면 이 표본을 바꿉니다. 칸 계산에는 쓰지 않았습니다.</p>
        </section>
      </div>

      <p className="sources">출처 {co.sources.map(s => <SourceLink key={s.label} url={s.url}>{s.label}</SourceLink>)}</p>
    </div>
  )
}
