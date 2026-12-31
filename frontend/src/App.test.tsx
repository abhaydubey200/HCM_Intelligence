import { render, screen } from '@testing-library/react'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { App } from './App'

afterEach(() => vi.unstubAllGlobals())

describe('App', () => {
  it('shows the API status', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: true, json: () => Promise.resolve({ status: 'ok', version: '0.1.0' }) }))
    render(<App />)
    expect(screen.getByRole('heading', { name: 'HCM Intelligence' })).toBeInTheDocument()
    expect(await screen.findByText('API ok, version 0.1.0')).toBeInTheDocument()
  })

  it('reports when the API is unreachable', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new Error('down')))
    render(<App />)
    expect(await screen.findByText('API unreachable')).toBeInTheDocument()
  })
})
