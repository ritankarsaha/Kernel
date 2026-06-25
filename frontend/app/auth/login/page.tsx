'use client'

import { Suspense, useState, useEffect } from 'react'
import { useRouter, useSearchParams } from 'next/navigation'
import Link from 'next/link'
import { createClient } from '@/lib/supabase/client'

type Mode = 'password' | 'magic'

export default function LoginPage() {
  return (
    <Suspense fallback={null}>
      <LoginPageInner />
    </Suspense>
  )
}

function LoginPageInner() {
  const router = useRouter()
  const searchParams = useSearchParams()
  const [mode, setMode] = useState<Mode>('password')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [info, setInfo] = useState('')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    const err = searchParams.get('error')
    if (err === 'auth_failed') setError('authentication failed. try again.')
    if (err) setError(decodeURIComponent(err))
  }, [searchParams])

  const supabase = createClient()

  async function handleEmailPassword(e: React.FormEvent) {
    e.preventDefault()
    setLoading(true)
    setError('')
    const { error } = await supabase.auth.signInWithPassword({ email, password })
    if (error) {
      setError(error.message.toLowerCase())
      setLoading(false)
    } else {
      router.push(searchParams.get('next') || '/dashboard')
      router.refresh()
    }
  }

  async function handleMagicLink(e: React.FormEvent) {
    e.preventDefault()
    setLoading(true)
    setError('')
    const { error } = await supabase.auth.signInWithOtp({
      email,
      options: {
        emailRedirectTo: `${window.location.origin}/auth/callback`,
        shouldCreateUser: false,
      },
    })
    setLoading(false)
    if (error) {
      // Rate-limit errors should surface as-is; anything else means no account exists
      if (error.message.toLowerCase().includes('60 seconds') || error.message.toLowerCase().includes('rate')) {
        setError(error.message.toLowerCase())
      } else {
        router.push(`/auth/register?email=${encodeURIComponent(email)}&reason=no_account`)
      }
    } else {
      setInfo(`magic link sent to ${email}. check your inbox.`)
    }
  }

  async function handleOAuth(provider: 'google' | 'github') {
    setLoading(true)
    setError('')
    const { error } = await supabase.auth.signInWithOAuth({
      provider,
      options: {
        redirectTo: `${window.location.origin}/auth/callback?next=${searchParams.get('next') || '/dashboard'}`,
      },
    })
    if (error) {
      setError(error.message.toLowerCase())
      setLoading(false)
    }
  }

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-0)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ width: '100%', maxWidth: 400, padding: 32 }}>
        <div style={{ fontFamily: 'var(--font-mono)', fontWeight: 800, fontSize: 24, marginBottom: 32 }}>
          kernel<span style={{ color: 'var(--accent)' }}>/</span>
        </div>

        <h1 style={{ fontSize: 28, marginBottom: 8 }}>sign in</h1>
        <p style={{ fontSize: 14, color: 'var(--fg-3)', marginBottom: 32 }}>welcome back. continue where you left off.</p>

        {/* OAuth buttons */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 10, marginBottom: 24 }}>
          <button
            onClick={() => handleOAuth('google')}
            disabled={loading}
            className="btn"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: 'var(--font-mono)', fontSize: 13 }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M21.35 11.1h-9.17v2.73h6.51c-.33 3.81-3.5 5.44-6.5 5.44C8.36 19.27 5 16.25 5 12c0-4.1 3.2-7.27 7.2-7.27 3.09 0 4.9 1.97 4.9 1.97L19 4.72S16.56 2 12.1 2C6.42 2 2.03 6.8 2.03 12c0 5.05 4.13 10 10.22 10 5.35 0 9.25-3.67 9.25-9.09 0-1.15-.15-1.81-.15-1.81Z"/></svg>
            continue with google
          </button>
          <button
            onClick={() => handleOAuth('github')}
            disabled={loading}
            className="btn"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: 'var(--font-mono)', fontSize: 13 }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2Z"/></svg>
            continue with github
          </button>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 24 }}>
          <div style={{ flex: 1, height: 1, background: 'var(--line-2)' }} />
          <span style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--fg-4)', textTransform: 'uppercase', letterSpacing: '0.1em' }}>or</span>
          <div style={{ flex: 1, height: 1, background: 'var(--line-2)' }} />
        </div>

        {/* Mode toggle */}
        <div style={{ display: 'flex', gap: 0, marginBottom: 20, border: '1px solid var(--line-2)', borderRadius: 'var(--r-4)', overflow: 'hidden' }}>
          {(['password', 'magic'] as Mode[]).map(m => (
            <button
              key={m}
              onClick={() => { setMode(m); setError(''); setInfo('') }}
              className="btn btn-ghost"
              style={{
                flex: 1, borderRadius: 0, fontSize: 12, padding: '8px 0',
                background: mode === m ? 'var(--bg-2)' : 'transparent',
                color: mode === m ? 'var(--fg-1)' : 'var(--fg-4)',
              }}
            >
              {m === 'password' ? 'password' : 'magic link'}
            </button>
          ))}
        </div>

        {info ? (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--accent)', background: 'var(--accent-glow)', border: '1px solid var(--line-3)', borderRadius: 'var(--r-4)', padding: '12px 16px' }}>
            {info}
          </div>
        ) : (
          <form
            onSubmit={mode === 'password' ? handleEmailPassword : handleMagicLink}
            style={{ display: 'flex', flexDirection: 'column', gap: 16 }}
          >
            <div>
              <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>email</label>
              <input className="input" type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="aarav@kernel.dev" required />
            </div>

            {mode === 'password' && (
              <div>
                <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>password</label>
                <input className="input" type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="••••••••" required />
              </div>
            )}

            {error && (
              <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--danger)' }}>
                {error}
              </div>
            )}

            <button type="submit" className="btn btn-primary" style={{ marginTop: 4 }} disabled={loading}>
              {loading ? 'loading...' : mode === 'password' ? '> sign in' : '> send magic link'}
            </button>
          </form>
        )}

        <p style={{ fontSize: 13, color: 'var(--fg-3)', marginTop: 24, fontFamily: 'var(--font-mono)' }}>
          no account?{' '}
          <Link href="/auth/register" style={{ color: 'var(--accent)', border: 0 }}>register →</Link>
        </p>
      </div>
    </div>
  )
}
