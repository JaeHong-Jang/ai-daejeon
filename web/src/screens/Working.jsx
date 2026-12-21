import { useEffect, useState } from 'react'
import { Check, LoaderCircle, X } from 'lucide-react'
import { CvPaper, Failed, SectionHead } from '../parts.jsx'

export default function Working({ work, cancel }) {
  const { step, cv, analysis, total, error, retry } = work
  const [sec, setSec] = useState(0)
  useEffect(() => {
    if (error) return
    setSec(0)
    const t = setInterval(() => setSec(s => s + 1), 1000)
    return () => clearInterval(t)
  }, [error])

  // 역량 찾기와 근거 확인은 서버가 한 번에 돌려주므로 함께 켜지고 함께 끝난다.
  const steps = [
    ['문서 읽기', '글을 쪽과 줄로 나눕니다', cv && `${cv.lines.length}줄을 읽었습니다`],
    ['역량 찾기', '직무에 필요한 역량을 이력서에서 찾습니다', analysis && `역량 ${analysis.skills.length}개를 찾았습니다`],
    ['근거 확인', '인용한 문장이 이력서에 정말 있는지 맞춰 봅니다', analysis && (analysis.dropped.length ? `근거가 없는 ${analysis.dropped.length}개를 뺐습니다` : '모두 이력서에 있는 문장입니다')],
    ['회사 맞추기', '대전 회사마다 칸을 계산합니다', total != null && `회사 ${total}곳을 맞췄습니다`],
  ]
  const active = i => !error && (i === step || (step === 1 && i === 2))

  return (
    <div className="split even working">
      <section className="card pad" aria-labelledby="h-work">
        <SectionHead no="02" id="h-work" title="분석 중" note={`${sec}초`} />
        <ol className="steps" aria-live="polite">
          {steps.map(([title, doing, done], i) => (
            <li key={title} className={done ? 'done' : active(i) ? 'now' : error && i === step ? 'bad' : ''}>
              <span className="dot" aria-hidden>{done ? <Check size={16} /> : active(i) ? <LoaderCircle size={16} className="spin" /> : error && i === step ? <X size={16} /> : i + 1}</span>
              <div><b>{title}</b><p>{done || doing}</p></div>
            </li>
          ))}
        </ol>
        {error && <Failed error={error} retry={retry} />}
        <button className="outline" onClick={cancel}>{error ? '처음으로' : '그만두기'}</button>
      </section>
      <section className="card cv-card" aria-label="읽은 이력서">
        {cv ? <CvPaper lines={cv.lines} /> : <p className="loading">이력서를 읽으면 여기에 나옵니다</p>}
      </section>
    </div>
  )
}
