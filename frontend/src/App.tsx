import { useEffect, useState } from 'react'

// Spring Boot Actuator liveness probe body, for example {"status":"UP"}.
type Health = { status: string }

export function App() {
  const [health, setHealth] = useState<Health | null>(null)
  const [error, setError] = useState(false)

  useEffect(() => {
    fetch('/api/livez')
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
      .then((h: Health) => setHealth(h))
      .catch(() => setError(true))
  }, [])

  return (
    <main className="shell">
      <h1>HCM Intelligence</h1>
      <p>Workforce operations platform, India first.</p>
      <p role="status" aria-live="polite">
        {error ? 'API unreachable' : health ? `API ${health.status}` : 'Checking API'}
      </p>
    </main>
  )
}

export default App
