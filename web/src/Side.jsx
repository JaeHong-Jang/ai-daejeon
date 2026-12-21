import { useEffect } from 'react'
import { BookOpen, Building2, Coins, FileUp, LayoutDashboard, ListChecks, Printer, ScanSearch } from 'lucide-react'

// 왼쪽 메뉴. 이력서 → 회사 → 준비 → 참고 순서로 묶는다. 이력서를 올리기 전에는 결과 메뉴가 잠긴다.
export const MENU = [
  ['이력서', [['upload', '이력서 올리기', FileUp], ['skills', '내 역량', ScanSearch]]],
  ['대전 회사', [['overview', '한눈에 보기', LayoutDashboard], ['results', '회사 찾기', Building2], ['pay', '연봉 비교', Coins]]],
  ['준비하기', [['plan', '채울 역량', ListChecks], ['counsel', '상담용 한 장', Printer]]],
  ['참고', [['about', '계산 방법과 자료', BookOpen]]],
]
export const LABEL = Object.fromEntries(MENU.flatMap(([, items]) => items.map(([id, label]) => [id, label])))

export default function Side({ page, go, analysis, total, boost, health, busy }) {
  useEffect(() => { document.querySelector('.nav[aria-current]')?.scrollIntoView({ block: 'nearest', inline: 'center' }) }, [page]) // 휴대폰에서 지금 메뉴가 화면 밖에 있지 않게
  const open = id => id === 'upload' || id === 'about' || Boolean(analysis)
  const count = { skills: analysis?.skills.length, results: total, plan: analysis?.missing.length }
  return (
    <aside className="side">
      <button className="brand" onClick={() => go('upload')}>
        <img src="/mark.svg?v=2" alt="" width="38" height="38" />
        <strong>대전 모의지원</strong>
      </button>
      <div className="todo">
        <small>지금 할 일</small>
        <b>{busy ? '이력서를 분석하고 있습니다' : !analysis ? '이력서를 올려 주세요'
          : boost ? <>{boost.name}부터 채워 보세요{boost.to > boost.from && <>. <span>안정·적정 {boost.from}곳 → {boost.to}곳</span></>}</>
          : '이 직무의 역량이 모두 있습니다. 넣어 볼 회사를 골라 보세요'}</b>
        {analysis && !busy && <button className="outline" onClick={() => go(boost ? 'plan' : 'results')}>{boost ? '채울 역량 보기' : '회사 찾기'}</button>}
      </div>
      <nav aria-label="주 메뉴">
        {MENU.map(([group, items]) => (
          <div key={group}>
            <p>{group}</p>
            {items.map(([id, label, Icon]) => (
              <button key={id} className="nav" aria-current={page === id ? 'page' : undefined} disabled={busy || !open(id)} onClick={() => page !== id && go(id)}>
                <Icon size={20} strokeWidth={1.8} aria-hidden />{label}{count[id] != null && <em>{count[id]}</em>}
              </button>
            ))}
          </div>
        ))}
      </nav>
      {health && (
        <dl className="basis">
          <div><dt>대전 회사</dt><dd>{health.companies.toLocaleString()}곳</dd></div>
          <div><dt>기준</dt><dd>{health.base_month.replace('-', '년 ')}월</dd></div>
        </dl>
      )}
    </aside>
  )
}
