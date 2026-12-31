import { useEffect, useState } from 'react'

type Health = { status: string; version: string }

export function App() {
  const [health, setHealth] = useState<Health | null>(null)
  const [error, setError] = useState(false)

  useEffect(() => {
    fetch('/api/health/live')
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((h: Health) => setHealth(h))
      .catch(() => setError(true))
  }, [])

  return (
    <main className="shell">
      <h1>HCM Intelligence</h1>
      <p>Workforce operations platform, India first.</p>
      <p role="status" aria-live="polite">
        {error ? 'API unreachable' : health ? `API ${health.status}, version ${health.version}` : 'Checking API'}
      </p>
    </main>
  )
}

export default App
