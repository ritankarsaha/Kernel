'use client'

import { Suspense, useState } from 'react'
import { useRouter, useSearchParams } from 'next/navigation'
import Link from 'next/link'
import { createClient } from '@/lib/supabase/client'

export default function RegisterPage() {
  return (
    <Suspense fallback={null}>
      <RegisterPageInner />
    </Suspense>
  )
}

function RegisterPageInner() {
  const router = useRouter()
  const searchParams = useSearchParams()
  const prefillEmail = searchParams.get('email') || ''
  const reason = searchParams.get('reason')
  const [form, setForm] = useState({
    first_name: '',
    last_name: '',
    username: '',
    email: prefillEmail,
    password: '',
    college: '',
    graduation_year: '',
  })
  const [error, setError] = useState('')
  const [info, setInfo] = useState('')
  const [loading, setLoading] = useState(false)

  const set = (k: string) => (e: React.ChangeEvent<HTMLInputElement>) =>
    setForm(f => ({ ...f, [k]: e.target.value }))

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    setLoading(true)
    setError('')

    const supabase = createClient()
    const { error } = await supabase.auth.signUp({
      email: form.email,
      password: form.password,
      options: {
        emailRedirectTo: `${window.location.origin}/auth/callback`,
        data: {
          first_name: form.first_name,
          last_name: form.last_name,
          username: form.username,
          college: form.college,
          graduation_year: form.graduation_year ? parseInt(form.graduation_year) : null,
        },
      },
    })

    setLoading(false)
    if (error) {
      setError(error.message.toLowerCase())
    } else {
      setInfo('check your email to confirm your account, then sign in.')
    }
  }

  async function handleOAuth(provider: 'google' | 'github') {
    setLoading(true)
    const supabase = createClient()
    const { error } = await supabase.auth.signInWithOAuth({
      provider,
      options: { redirectTo: `${window.location.origin}/auth/callback` },
    })
    if (error) {
      setError(error.message.toLowerCase())
      setLoading(false)
    }
  }

  const fields = [
    { key: 'first_name', label: 'first name', type: 'text', placeholder: 'aarav', required: true },
    { key: 'last_name', label: 'last name', type: 'text', placeholder: 'kumar', required: true },
    { key: 'username', label: 'username', type: 'text', placeholder: 'aarav.k', required: true },
    { key: 'email', label: 'email', type: 'email', placeholder: 'aarav@kernel.dev', required: true },
    { key: 'password', label: 'password', type: 'password', placeholder: '••••••••', required: true },
    { key: 'college', label: 'college', type: 'text', placeholder: 'iit bombay', required: false },
    { key: 'graduation_year', label: 'graduation year', type: 'number', placeholder: '2027', required: false },
  ]

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-0)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ width: '100%', maxWidth: 400, padding: 32 }}>
        <div style={{ fontFamily: 'var(--font-mono)', fontWeight: 800, fontSize: 24, marginBottom: 32 }}>
          kernel<span style={{ color: 'var(--accent)' }}>/</span>
        </div>

        <h1 style={{ fontSize: 28, marginBottom: 8 }}>get started</h1>
        <p style={{ fontSize: 14, color: 'var(--fg-3)', marginBottom: reason ? 16 : 32 }}>compile yourself. takes 30 seconds.</p>
        {reason === 'no_account' && (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--warning, var(--fg-2))', background: 'var(--bg-2)', border: '1px solid var(--line-3)', borderRadius: 'var(--r-4)', padding: '10px 14px', marginBottom: 24 }}>
            no account found for that email. create one below or use google / github.
          </div>
        )}

        {/* OAuth */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 10, marginBottom: 24 }}>
          <button
            onClick={() => handleOAuth('google')}
            disabled={loading}
            className="btn"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: 'var(--font-mono)', fontSize: 13 }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M21.35 11.1h-9.17v2.73h6.51c-.33 3.81-3.5 5.44-6.5 5.44C8.36 19.27 5 16.25 5 12c0-4.1 3.2-7.27 7.2-7.27 3.09 0 4.9 1.97 4.9 1.97L19 4.72S16.56 2 12.1 2C6.42 2 2.03 6.8 2.03 12c0 5.05 4.13 10 10.22 10 5.35 0 9.25-3.67 9.25-9.09 0-1.15-.15-1.81-.15-1.81Z"/></svg>
            sign up with google
          </button>
          <button
            onClick={() => handleOAuth('github')}
            disabled={loading}
            className="btn"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: 'var(--font-mono)', fontSize: 13 }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2Z"/></svg>
            sign up with github
          </button>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 24 }}>
          <div style={{ flex: 1, height: 1, background: 'var(--line-2)' }} />
          <span style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--fg-4)', textTransform: 'uppercase', letterSpacing: '0.1em' }}>or</span>
          <div style={{ flex: 1, height: 1, background: 'var(--line-2)' }} />
        </div>

        {info ? (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--accent)', background: 'var(--accent-glow)', border: '1px solid var(--line-3)', borderRadius: 'var(--r-4)', padding: '12px 16px' }}>
            {info}{' '}
            <Link href="/auth/login" style={{ color: 'var(--accent)', textDecoration: 'underline' }}>sign in →</Link>
          </div>
        ) : (
          <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {fields.map(({ key, label, type, placeholder, required }) => (
              <div key={key}>
                <label style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', textTransform: 'uppercase', letterSpacing: '0.1em', display: 'block', marginBottom: 6 }}>
                  {label}{!required && <span style={{ color: 'var(--fg-5)', marginLeft: 4 }}>(optional)</span>}
                </label>
                <input
                  className="input"
                  type={type}
                  value={form[key as keyof typeof form]}
                  onChange={set(key)}
                  placeholder={placeholder}
                  required={required}
                />
              </div>
            ))}
            {error && (
              <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--danger)' }}>
                {error}
              </div>
            )}
            <button type="submit" className="btn btn-primary" style={{ marginTop: 8 }} disabled={loading}>
              {loading ? 'registering...' : '> create account'}
            </button>
          </form>
        )}

        <p style={{ fontSize: 13, color: 'var(--fg-3)', marginTop: 24, fontFamily: 'var(--font-mono)' }}>
          have an account?{' '}
          <Link href="/auth/login" style={{ color: 'var(--accent)', border: 0 }}>sign in →</Link>
        </p>
      </div>
    </div>
  )
}
