import { render, screen } from '@testing-library/react'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { App } from './App'

afterEach(() => vi.unstubAllGlobals())

describe('App', () => {
  it('shows the API status from the liveness probe', async () => {
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, json: () => Promise.resolve({ status: 'UP' }) })
    vi.stubGlobal('fetch', fetchMock)
    render(<App />)
    expect(screen.getByRole('heading', { name: 'HCM Intelligence' })).toBeInTheDocument()
    expect(await screen.findByText('API UP')).toBeInTheDocument()
    expect(fetchMock).toHaveBeenCalledWith('/api/livez')
  })

  it('reports when the API is unreachable', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('down')))
    render(<App />)
    expect(await screen.findByText('API unreachable')).toBeInTheDocument()
  })
})
