import { ArrowLeft, Printer } from 'lucide-react'
import { BandTag, Meter, tidy, won } from '../parts.jsx'
import '../counsel.css'

// 상담사와 청년이 같이 보는 한 장. 이미 받은 결과만 모으고, 이력서 원문은 근거 문장만 싣는다.
export default function Counsel({ cv, analysis, companies, back }) {
  const { skills, missing, experience: e, job } = analysis
  const next = [...missing].sort((a, b) => (b.group === 'required') - (a.group === 'required') || b.weight - a.weight).slice(0, 5)
  const facts = [['프로젝트', `${e.projects}개`], ['인턴', `${e.interns}번`], ['수상', `${e.awards}번`], ['자격증', e.certs.join(', ') || '없음']]

  return (
    <div className="stack">
      <div className="counsel-tools">
        <button className="link" onClick={back}><ArrowLeft size={16} aria-hidden />결과로</button>
        <button className="primary" onClick={() => print()}><Printer size={18} aria-hidden />인쇄하기</button>
      </div>

      <article className="counsel">
        <header>
          <div>
            <h1>상담용 한 장</h1>
            <p>{job.name} 희망 · 이력서 {Math.max(...cv.lines.map(x => x.page))}쪽</p>
          </div>
          <dl>{facts.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
        </header>

        <div className="counsel-cols">
          <section aria-labelledby="c-have">
            <h2 id="c-have">이력서에서 확인한 역량 <span>{skills.length}개</span></h2>
            <ul>{skills.slice(0, 6).map(s => <li key={s.name}><b>{s.name}</b><q>{s.evidence[0]?.quote}</q></li>)}</ul>
          </section>
          <section aria-labelledby="c-next">
            <h2 id="c-next">함께 채울 역량 <span>{missing.length}개</span></h2>
            <ul>{next.map(m => <li key={m.name}><b>{m.name}</b> <em>{m.group === 'required' ? '필수' : '우대'}</em>{m.source_url && <p>{m.requirement}</p>}</li>)}</ul>
          </section>
        </div>

        <section aria-labelledby="c-firms">
          <h2 id="c-firms">먼저 이야기해 볼 회사</h2>
          <table>
            <thead><tr><th scope="col">회사</th><th scope="col">위치</th><th scope="col">인원</th><th scope="col">예상 연봉(추정)</th><th scope="col">모의지원</th></tr></thead>
            <tbody>{companies.map(c => (
              <tr key={c.id}>
                <th scope="row">{tidy(c.name)}<small>{c.industry}</small></th>
                <td>{c.gu}</td>
                <td>{won(c.members)}명</td>
                <td>{c.salary.low == null ? '추정하지 않음' : `${won(c.salary.low)}만~${won(c.salary.high)}만 원`}</td>
                <td><p>{c.cells}칸 <BandTag band={c.band} /></p><Meter cells={c.cells} before={c.cells_before} band={c.band} /></td>
              </tr>
            ))}</tbody>
          </table>
        </section>

        <section className="counsel-memo" aria-label="상담 메모 적는 칸"><h2>상담 메모</h2></section>
        <p className="counsel-foot">칸과 연봉은 추정이며 실제 채용 결과와 다를 수 있습니다. 회사 자료: 2026년 10월 국민연금 가입 사업장 내역. 이력서는 서버에 저장하지 않습니다.</p>
      </article>
    </div>
  )
}
