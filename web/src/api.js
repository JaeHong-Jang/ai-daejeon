import { useEffect, useState } from 'react'

export async function api(path, body) {
  if (import.meta.env.VITE_FIXTURES) {
    const { reply } = await import('./fixtures.js')
    return reply(path, body)
  }
  const form = body instanceof FormData
  let res
  try {
    res = await fetch(`/api/${path}`, {
      signal: AbortSignal.timeout(45000), // 서버는 길어도 30초 안에 답한다
      ...(body && {
        method: 'POST',
        headers: form ? undefined : { 'Content-Type': 'application/json' },
        body: form ? body : JSON.stringify(body),
      }),
    })
  } catch {
    throw new Error('서버에 연결하지 못했습니다. 잠시 뒤 다시 눌러 주세요.')
  }
  const data = await res.json().catch(() => null)
  if (!res.ok || !data) {
    throw new Error(typeof data?.detail === 'string' ? data.detail : `요청을 처리하지 못했습니다(${res.status}). 다시 시도해 주세요.`)
  }
  return data
}

// 조건을 하나씩 바꿔 회사 수를 센다. AI를 거치지 않는다.
export function useCounts(body, patches) {
  const [counts, setCounts] = useState(null)
  const key = JSON.stringify([body, patches])
  useEffect(() => {
    let live = true
    Promise.all(patches.map(p => api('matches', { ...body, q: '', band: '', ...p }))).then(
      list => live && setCounts(list.map(d => ({ total: d.total, good: d.bands['안정'] + d.bands['적정'] }))), () => {})
    return () => { live = false }
  }, [key])
  return counts
}
