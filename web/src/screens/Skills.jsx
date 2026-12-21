import { useMemo, useState } from 'react'
import { ArrowRight, Check, Sparkles } from 'lucide-react'
import { CvPaper, SectionHead, SourceLink } from '../parts.jsx'

const GROUPS = [['required', '필수'], ['preferred', '우대']]

export default function Skills({ cv, analysis, total, next }) {
  const { skills, missing, dropped, experience, mode, job } = analysis
  const [pick, setPick] = useState({ name: skills[0]?.name, n: null })
  const skill = skills.find(s => s.name === pick.name)
  const quotes = useMemo(() => skills.flatMap(s => s.evidence.map(e => ({ ...e, on: s.name === pick.name && (pick.n == null || pick.n === e.n) }))), [skills, pick])
  const focus = useMemo(() => skill && { n: pick.n ?? skill.evidence[0]?.n }, [skill, pick])
  const pageOf = n => cv.lines.find(l => l.n === n)?.page

  return (
    <div className="stack">
      <div className="heading">
        <div>
          <h1>이력서에서 역량 {skills.length}개를 찾았습니다</h1>
          <p className="meta"><span>{job.name}</span><span className="tag">{mode === 'ai' ? 'AI 분석' : '사전 방식'}</span>{cv.sample && <span className="tag est">가상 인물</span>}</p>
        </div>
        <button className="primary" onClick={next}>{total != null ? `대전 회사 ${total}곳 보기` : '대전 회사 보기'}<ArrowRight size={18} aria-hidden /></button>
      </div>

      <div className="split skills">
        <section className="card cv-card" aria-label="이력서">
          <CvPaper lines={cv.lines} quotes={quotes} focus={focus} />
        </section>

        <div className="stack">
          <section className="card pad" aria-labelledby="h-have">
            <SectionHead no="01" id="h-have" title="근거가 있는 역량" note="누르면 원문에 표시됩니다" />
            {!skills.length && <p>이 직무에 맞는 역량을 이력서에서 찾지 못했습니다. 아래 비어 있는 역량부터 확인해 보세요.</p>}
            {GROUPS.map(([group, label]) => {
              const list = skills.filter(s => s.group === group)
              return list.length > 0 && (
                <div className="skill-group" key={group}>
                  <h3>{label} <small>{list.length} / {list.length + missing.filter(m => m.group === group).length}</small></h3>
                  <div className="chips">
                    {list.map(s => (
                      <button key={s.name} className="chip-btn have" aria-pressed={s.name === pick.name} onClick={() => setPick({ name: s.name, n: null })}>
                        <Check size={14} aria-hidden />{s.name}{s.evidence.length > 1 && <small>{s.evidence.length}</small>}
                      </button>
                    ))}
                  </div>
                </div>
              )
            })}
            {skill && (
              <div className="picked" aria-live="polite">
                <h3>{skill.name}의 근거</h3>
                {skill.evidence.map(e => (
                  <button key={`${e.n}${e.quote}`} className="quote" onClick={() => setPick({ name: skill.name, n: e.n })}>
                    <span>{e.quote}</span><small>{pageOf(e.n)}쪽 {e.n}번째 줄</small>
                  </button>
                ))}
              </div>
            )}
            {dropped.length > 0 && (
              <details>
                <summary>근거가 없어 뺀 역량 {dropped.length}개</summary>
                <ul className="plain">{dropped.map(d => <li key={d.name + d.quote}><b>{d.name}</b> “{d.quote}” <span className="muted">{d.reason}</span></li>)}</ul>
              </details>
            )}
          </section>

          <section className="card pad" aria-labelledby="h-miss">
            <SectionHead no="02" id="h-miss" title="비어 있는 역량" note={`${missing.length}개`} />
            {!missing.length && <p>이 직무에서 요구하는 역량이 모두 이력서에 있습니다.</p>}
            <ul className="missing">
              {missing.map(m => (
                <li key={m.name}>
                  <span className="tag miss">{m.name}</span>
                  <p>{m.source_url ? m.requirement : '공고에서 자주 보이지만 아직 원문을 확인하지 못한 요건입니다.'}</p>
                  <span className="end"><small>{m.group === 'required' ? '필수' : '우대'}</small>{m.source_url && <SourceLink url={m.source_url} />}</span>
                </li>
              ))}
            </ul>
          </section>

          <section className="card pad" aria-labelledby="h-exp">
            <SectionHead no="03" id="h-exp" title="경험과 자격" />
            <dl className="facts">
              <div><dt>프로젝트</dt><dd>{experience.projects}개</dd></div>
              <div><dt>인턴</dt><dd>{experience.interns}회</dd></div>
              <div><dt>수상</dt><dd>{experience.awards}회</dd></div>
              <div><dt>자격증</dt><dd>{experience.certs.length ? experience.certs.join(', ') : '없음'}</dd></div>
            </dl>
            <p className="hint"><Sparkles size={14} aria-hidden />{mode === 'ai' ? '역량은 AI가 찾고, 인용 문장은 코드가 원문과 대조했습니다.' : 'AI 대신 역량 사전으로 이력서의 낱말을 맞췄습니다.'}</p>
          </section>
        </div>
      </div>
    </div>
  )
}
