import { useEffect, useMemo, useState } from 'react'
import { ArrowRight, Check, LoaderCircle } from 'lucide-react'
import { CvPaper, Failed, Notice, useStrokes } from '../parts.jsx'

export default function Working({ work, cancel, finish }) {
  const { step, cv, analysis, total, error, retry } = work
  const { drawn, strokes, skip } = useStrokes(analysis?.skills)
  const [sec, setSec] = useState(0)
  useEffect(() => {
    if (error || analysis) return
    const t = setInterval(() => setSec(s => s + 1), 1000)
    return () => clearInterval(t)
  }, [error, analysis])
  const now = strokes[drawn - 1]
  const done = Boolean(analysis) && drawn >= strokes.length
  const quotes = useMemo(() => strokes.slice(0, drawn).map((s, i) => ({ ...s, on: i === drawn - 1 && !done })), [strokes, drawn, done])
  const focus = useMemo(() => now && { n: now.n }, [now])
  const names = [...new Set(strokes.slice(0, drawn).map(s => s.name))]

  return (
    <div className="stack">
      <div className="page-head with-action">
        <div>
          <h1>{error ? '분석하지 못했습니다' : !cv ? '이력서를 읽는 중입니다' : !analysis ? 'AI가 이력서에서 근거를 찾는 중입니다' : done ? `역량 ${analysis.skills.length}개를 찾았습니다` : '찾은 근거에 줄을 긋는 중입니다'}</h1>
          <p>{error ? '다시 시도하거나 처음으로 돌아가 주세요.' : !analysis ? `${cv ? `${cv.lines.length}줄을 읽었습니다. ` : ''}${sec}초째 분석하고 있습니다. ${sec > 12 ? '평소보다 오래 걸립니다. 30초 안에 답이 없으면 역량 사전으로 찾아 드립니다.' : '보통 3~8초 걸립니다.'}` : done ? '줄 그은 문장은 모두 이력서에 있는 그대로입니다.' : `${strokes.length}곳 가운데 ${drawn}곳`}</p>
        </div>
        {error || !analysis ? <button className="outline" onClick={cancel}>{error ? '처음으로' : '그만두기'}</button>
          : done ? <button className="primary" disabled={step < 4} onClick={finish}>{step < 4 ? '회사 맞추는 중' : `대전 회사 ${total}곳 결과 보기`}<ArrowRight size={18} aria-hidden /></button>
          : <button className="outline" onClick={skip}>한 번에 보기</button>}
      </div>
      {error && <Failed error={error} retry={retry} />}
      {analysis?.mode === 'rule' && <Notice action={<button className="outline" onClick={retry}>AI로 다시 분석</button>}>AI가 응답하지 않아 역량 사전으로 찾았습니다. 이력서에 이름이 그대로 적힌 역량만 나옵니다.</Notice>}
      <div className="split reading">
        <section className={`card cv-card ${cv && !analysis && !error ? 'scanning' : ''}`} aria-label="이력서">
          {cv ? <CvPaper lines={cv.lines} quotes={quotes} focus={focus} labels /> : <p className="loading"><LoaderCircle className="spin" size={18} aria-hidden />글을 쪽과 줄로 나누고 있습니다</p>}
        </section>
        <section className="card pad found-list" aria-labelledby="h-found" aria-live="polite">
          <div className="section-head"><h2 id="h-found">찾은 역량</h2><span className="note">{analysis ? `${names.length}개` : ''}</span></div>
          {!names.length && <p className="muted">근거를 찾으면 여기에 하나씩 쌓입니다.</p>}
          <ul className="working-list">
            {names.map(name => {
              const s = strokes.find(x => x.name === name)
              return <li key={name} className={now?.name === name && !done ? 'now' : ''}><h3><Check size={16} aria-hidden />{name}</h3><p>{s.quote}</p></li>
            })}
          </ul>
          {done && analysis.missing.length > 0 && (
            <div className="not-found">
              <h3>이력서에 없는 역량</h3>
              <p className="chips">{analysis.missing.map(m => <span key={m.name} className="tag">{m.name}</span>)}</p>
            </div>
          )}
        </section>
      </div>
    </div>
  )
}
