const HOW = [
  ['근거를 찾습니다', 'AI가 이력서에서 역량을 찾고 근거 문장을 그대로 보여 줍니다. 원문에 없는 문장은 버립니다.'],
  ['칸을 셉니다', '필수·우대 역량, 경험, 자격으로 낸 점수를 회사 규모와 평균 연봉으로 정한 기준선과 비교합니다. 칸은 AI가 아니라 정해 둔 식이 계산합니다.'],
  ['채워 봅니다', '부족한 역량을 체크하면 몇 칸이 되는지 바로 다시 계산합니다. 무엇부터 준비할지 정할 수 있습니다.'],
]

export default function About() {
  return (
    <>
    <section className="why" aria-labelledby="h-why">
      <div className="scene">
      <img src="/platform.webp" alt="" width="1600" height="900" />
      <div>
      <h2 id="h-why">이번 역은 ‘쉬었음’,<br />다음 역은 대전입니다</h2>
      <p className="why-text">구직을 쉬던 청년은 해 온 일이 어느 회사에 쓰이는지 알기 어렵고, 일자리를 찾아 주는 상담사는 서류에 시간을 뺏깁니다. 이력서 한 장을 넣으면 지금 맞는 대전 회사와 다음에 채울 역량이 한 화면에 나옵니다.</p>
      </div>
      </div>
      <ul className="why-nums">
        <li><b>35만 6천<small>명</small></b><span>‘쉬었음’이라고 답한 15~29세</span><small>국가데이터처 2026년 11월 고용동향</small></li>
        <li><b>48.1<small>%</small></b><span>취업 희망 1순위가 대전인 대학생</span><small>HRD4U 2022년, 대전 7개 대학 873명</small></li>
        <li><b>5.3<small>%</small></b><span>마음에 둔 대전 중소기업이 있는 대학생</span><small>같은 조사</small></li>
        <li><b>18<small>분</small> → 73.8<small>분</small></b><span>서류를 AI에 맡기자 늘어난 1인당 상담 시간</span><small>대전고용센터 2026년 시범사업 결과. 이 서비스의 효과가 아닙니다</small></li>
      </ul>
    </section>

    <section className="how" aria-labelledby="h-how">
      <h2 id="h-how">이렇게 계산합니다</h2>
      <ol>{HOW.map(([t, d], i) => <li key={t}><b>{i + 1}</b><h3>{t}</h3><p>{d}</p></li>)}</ol>
    </section>
    <section className="card pad" aria-labelledby="h-src">
      <h2 id="h-src">쓴 자료</h2>
      <ul className="plain">
        <li><b>회사</b> 국민연금 가입 사업장 내역 2026년 10월, KRX 상장법인 목록. 직원 10명 안팎 이상이 신고된 대전 사업장입니다.</li>
        <li><b>역량 요건</b> 공개 직무기술서와 채용 공고. 회사마다의 실제 채용 기준이 아닙니다.</li>
        <li><b>신입 연봉</b> 국민연금 고지금액으로 추정한 회사 평균과 경총 2023년 규모별 신입 평균. 공공기관은 알리오 공시 초임입니다.</li>
        <li><b>합격자 비교</b> 예시 표본입니다. 실제 합격자 자료가 아니며 칸 계산에 쓰지 않습니다.</li>
      </ul>
    </section>
    </>
  )
}
