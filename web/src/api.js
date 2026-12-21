export async function api(path, body) {
  if (import.meta.env.VITE_FIXTURES) {
    const { reply } = await import('./fixtures.js')
    return reply(path, body)
  }
  const form = body instanceof FormData
  let res
  try {
    res = await fetch(`/api/${path}`, body && {
      method: 'POST',
      headers: form ? undefined : { 'Content-Type': 'application/json' },
      body: form ? body : JSON.stringify(body),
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
