const BASE = (import.meta.env.VITE_API_URL || 'http://localhost:8000').replace(/\/$/, '')

// Anonymous per-browser ID so visitors see only their own history (not a login).
function clientId() {
  let id = localStorage.getItem('clientId')
  if (!id) { id = crypto.randomUUID(); localStorage.setItem('clientId', id) }
  return id
}

async function request(path, options = {}) {
  const res = await fetch(BASE + path, { ...options, headers: { 'X-Client-Id': clientId() } })
  if (!res.ok) throw new Error((await res.json().catch(() => ({}))).detail || res.statusText)
  return res.json()
}

export function predict(file, lang, crop) {
  const body = new FormData()
  body.append('file', file)
  return request(`/predict?lang=${lang}&crop=${crop}`, { method: 'POST', body })
}
export const getHistory = () => request('/history')
