'use client'

import { Suspense, useState } from 'react'
import { useRouter, useSearchParams } from 'next/navigation'
import { createClient } from '@/lib/supabase/client'

export default function OnboardingPage() {
  return (
    <Suspense fallback={null}>
      <OnboardingPageInner />
    </Suspense>
  )
}

function OnboardingPageInner() {
  const router = useRouter()
  const searchParams = useSearchParams()
  const [form, setForm] = useState({ first_name: '', last_name: '', username: '', college: '', graduation_year: '' })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const set = (k: string) => (e: React.ChangeEvent<HTMLInputElement>) =>
    setForm(f => ({ ...f, [k]: e.target.value }))

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (!form.first_name.trim()) { setError('first name is required'); return }
    if (!form.username.trim()) { setError('username is required'); return }
    setLoading(true)
    setError('')
    const supabase = createClient()
    const { error: updateError } = await supabase.auth.updateUser({
      data: {
        first_name: form.first_name.trim(),
        last_name: form.last_name.trim(),
        username: form.username.trim(),
        college: form.college.trim(),
        graduation_year: form.graduation_year ? parseInt(form.graduation_year) : null,
        onboarding_complete: true,
      },
    })
    setLoading(false)
    if (updateError) {
      setError(updateError.message.toLowerCase())
    } else {
      router.push(searchParams.get('next') || '/dashboard')
      router.refresh()
    }
  }

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-0)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ width: '100%', maxWidth: 400, padding: 32 }}>
        <div style={{ fontFamily: 'var(--font-mono)', fontWeight: 800, fontSize: 24, marginBottom: 32 }}>
          kernel<span style={{ color: 'var(--accent)' }}>/</span>
        </div>

        <h1 style={{ fontSize: 28, marginBottom: 8 }}>one last step</h1>
        <p style={{ fontSize: 14, color: 'var(--fg-3)', marginBottom: 32 }}>tell us a bit about yourself.</p>

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
            <div>
              <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
                first name
              </label>
              <input
                className="input"
                type="text"
                value={form.first_name}
                onChange={set('first_name')}
                placeholder="aarav"
                required
                autoFocus
              />
            </div>
            <div>
              <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
                last name
              </label>
              <input
                className="input"
                type="text"
                value={form.last_name}
                onChange={set('last_name')}
                placeholder="kumar"
              />
            </div>
          </div>

          <div>
            <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
              username
            </label>
            <input
              className="input"
              type="text"
              value={form.username}
              onChange={set('username')}
              placeholder="aarav.k"
              required
            />
          </div>

          <div>
            <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
              college <span style={{ color: 'var(--fg-5)', marginLeft: 4 }}>(optional)</span>
            </label>
            <input
              className="input"
              type="text"
              value={form.college}
              onChange={set('college')}
              placeholder="iit bombay"
            />
          </div>

          <div>
            <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
              graduation year <span style={{ color: 'var(--fg-5)', marginLeft: 4 }}>(optional)</span>
            </label>
            <input
              className="input"
              type="number"
              value={form.graduation_year}
              onChange={set('graduation_year')}
              placeholder="2027"
              min={2020}
              max={2035}
            />
          </div>

          {error && (
            <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--danger)' }}>
              {error}
            </div>
          )}

          <button type="submit" className="btn btn-primary" style={{ marginTop: 8 }} disabled={loading}>
            {loading ? 'saving...' : '> continue'}
          </button>
        </form>
      </div>
    </div>
  )
}
