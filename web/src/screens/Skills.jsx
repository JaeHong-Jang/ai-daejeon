import { useMemo, useState } from 'react'
import { ArrowRight, Highlighter } from 'lucide-react'
import { CvPaper, Notice, SourceLink, useStrokes } from '../parts.jsx'

export default function Skills({ cv, analysis, total, next, again }) {
  const { skills, missing, dropped, experience, mode } = analysis
  const [pick, setPick] = useState(null)
  const [replay, setReplay] = useState(null)
  const { drawn, strokes } = useStrokes(replay)
  const playing = replay && drawn < strokes.length
  const all = useMemo(() => skills.flatMap(s => s.evidence.map(e => ({ ...e, name: s.name }))), [skills])
  const quotes = useMemo(() => playing ? strokes.slice(0, drawn).map((s, i) => ({ ...s, on: i === drawn - 1 })) : all.map(e => ({ ...e, on: e.name === pick })), [all, pick, playing, strokes, drawn])
  const focus = useMemo(() => {
    const s = playing ? strokes[drawn - 1] : all.find(e => e.name === pick)
    return s && { n: s.n }
  }, [all, pick, playing, strokes, drawn])

  return (
    <div className="stack">
      <div className="page-head with-action">
        <div>
          <h1>내 역량</h1>
          <p>이력서에서 {skills.length}개를 찾았고 {missing.length}개는 없습니다. 역량을 누르면 근거 문장으로 갑니다.</p>
        </div>
        <button className="outline" disabled={playing} onClick={() => { setPick(null); setReplay([...skills]) }}><Highlighter size={17} aria-hidden />줄 긋기 다시 보기</button>
        <button className="primary" onClick={next}>대전 회사 {total}곳 보기<ArrowRight size={18} aria-hidden /></button>
      </div>
      {mode === 'rule' && <Notice action={<button className="outline" onClick={again}>AI로 다시 분석</button>}>AI가 응답하지 않아 역량 사전으로 찾았습니다. 이력서에 이름이 그대로 적힌 역량만 나옵니다.</Notice>}
      <div className="split reading">
        <section className="card cv-card" aria-label="이력서">
          <CvPaper lines={cv.lines} quotes={quotes} focus={focus} labels />
        </section>
        <div className="stack">
          <section className="card pad found-list" aria-labelledby="h-have">
            <div className="section-head"><h2 id="h-have">근거가 있는 역량</h2><span className="note">{skills.length}개</span></div>
            {!skills.length && <p>이 직무에 맞는 역량을 찾지 못했습니다. 아래 없는 역량부터 확인해 보세요.</p>}
            <ul>
              {skills.map(s => (
                <li key={s.name} className={pick === s.name ? 'now' : ''}>
                  <button aria-pressed={pick === s.name} onClick={() => { setReplay(null); setPick(pick === s.name ? null : s.name) }}>
                    <h3>{s.name}<span className="tag">{s.group === 'required' ? '필수' : '우대'}</span></h3><p>{s.evidence[0]?.quote}</p>
                  </button>
                </li>
              ))}
            </ul>
            {dropped.length > 0 && (
              <details>
                <summary>근거가 없어 뺀 역량 {dropped.length}개</summary>
                <ul className="plain">{dropped.map(d => <li key={d.name + d.quote}><b>{d.name}</b> “{d.quote}” <span className="muted">{d.reason}</span></li>)}</ul>
              </details>
            )}
          </section>
          <section className="card pad" aria-labelledby="h-miss">
            <div className="section-head"><h2 id="h-miss">이력서에 없는 역량</h2><span className="note">{missing.length}개</span></div>
            {!missing.length && <p>이 직무에서 요구하는 역량이 모두 이력서에 있습니다.</p>}
            <ul className="rows">
              {missing.map(m => (
                <li key={m.name}>
                  <h3>{m.name}<span className="tag">{m.group === 'required' ? '필수' : '우대'}</span></h3>
                  <p>{m.source_url ? <>{m.requirement} <SourceLink url={m.source_url} /></> : '공고에서 자주 보이지만 아직 원문을 확인하지 못한 요건입니다.'}</p>
                </li>
              ))}
            </ul>
          </section>
          <section className="card pad" aria-labelledby="h-exp">
            <div className="section-head"><h2 id="h-exp">경험, 연구, 자격</h2><span className="note">{mode === 'ai' ? 'AI 분석' : '사전 방식'}</span></div>
            <dl className="facts">
              <div><dt>프로젝트</dt><dd>{experience.projects}개</dd></div>
              <div><dt>논문·발표·특허</dt><dd>{experience.papers ?? 0}건</dd></div>
              <div><dt>인턴</dt><dd>{experience.interns}회</dd></div>
              <div><dt>수상</dt><dd>{experience.awards}회</dd></div>
              <div><dt>자격증</dt><dd>{experience.certs.length ? experience.certs.join(', ') : '없음'}</dd></div>
            </dl>
          </section>
        </div>
      </div>
    </div>
  )
}
