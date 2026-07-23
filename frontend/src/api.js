import { auth } from './auth.js'

async function request(path, options = {}) {
  const headers = { 'Content-Type': 'application/json', ...(options.headers || {}) }
  if (auth.state.token) headers.Authorization = `Bearer ${auth.state.token}`
  const resp = await fetch(path, { ...options, headers })
  if (resp.status === 204) return null
  const body = await resp.json().catch(() => null)
  if (!resp.ok) {
    const message = body?.detail || `Request failed (${resp.status})`
    throw new Error(typeof message === 'string' ? message : 'Request failed')
  }
  return body
}

export const api = {
  searchTitles: (params) => request(`/api/titles?${new URLSearchParams(params)}`),
  getGenres: () => request('/api/titles/genres'),
  register: (email, password) =>
    request('/api/auth/register', { method: 'POST', body: JSON.stringify({ email, password }) }),
  login: (email, password) =>
    request('/api/auth/login', { method: 'POST', body: JSON.stringify({ email, password }) }),
  getWatchlist: () => request('/api/watchlist'),
  addToWatchlist: (titleId) => request(`/api/watchlist/${titleId}`, { method: 'POST' }),
  removeFromWatchlist: (titleId) => request(`/api/watchlist/${titleId}`, { method: 'DELETE' }),
}
