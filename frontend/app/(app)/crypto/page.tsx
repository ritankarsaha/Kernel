'use client'

import Link from 'next/link'
import { useQuery } from '@tanstack/react-query'
import api, { endpoints } from '@/lib/api'
import Topbar from '@/components/layout/Topbar'

interface CryptoCourse {
  id: number
  name: string
  display_name: string
  description: string
  thumbnail_url: string
  price_inr: number
  price_display: string
  is_active: boolean
  order: number
  has_access: boolean
}

const COURSE_ICONS: Record<string, string> = {
  'bitcoin-learning': '₿',
  'bitcoin-open-source': '⛏',
  'bitcoin-bots': '⚙',
  'liquid': '◈',
  'ethereum': 'Ξ',
  'solana': '◎',
}

export default function CryptoPage() {
  const { data: courses, isLoading, isError } = useQuery<CryptoCourse[]>({
    queryKey: ['crypto', 'courses'],
    queryFn: () => api.get(endpoints.crypto.courses).then(r => r.data.results ?? r.data),
  })

  return (
    <>
      <Topbar crumb="crypto" />
      <div style={{ padding: 32, maxWidth: 1440, width: '100%', margin: '0 auto' }}>
        <span className="eyebrow">// crypto · courses</span>
        <h1 style={{ fontSize: 36, marginTop: 8, marginBottom: 8 }}>
          learn the chain<span style={{ color: 'var(--accent)' }}>/</span>
        </h1>
        <p style={{ fontSize: 15, color: 'var(--fg-2)', marginBottom: 32, maxWidth: 520 }}>
          bitcoin, ethereum, solana — protocol-level courses built for engineers.
        </p>

        {isError && (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--danger)' }}>
            error loading courses. try refreshing.
          </div>
        )}

        {isLoading && (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--fg-3)' }}>
            loading<span className="blink">_</span>
          </div>
        )}

        {courses && (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 16 }}>
            {courses.map((course, i) => (
              <div key={course.id} className="card" style={{ padding: 0, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
                <div style={{ height: 4, background: 'var(--accent)' }} />
                <div style={{ padding: 24, flex: 1, display: 'flex', flexDirection: 'column' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
                    <span style={{ fontFamily: 'var(--font-mono)', fontSize: 28, color: 'var(--accent)', lineHeight: 1 }}>
                      {COURSE_ICONS[course.name] ?? '◆'}
                    </span>
                    {course.has_access ? (
                      <span style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--accent)', border: '1px solid var(--accent)', borderRadius: 'var(--r-2)', padding: '3px 8px' }}>
                        enrolled
                      </span>
                    ) : (
                      <span style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--accent)', fontWeight: 600 }}>
                        {course.price_display}
                      </span>
                    )}
                  </div>

                  <span className="eyebrow" style={{ marginBottom: 4 }}>// course_0{i + 1}</span>
                  <h4 style={{ fontSize: 20, margin: '4px 0 0' }}>{course.display_name}</h4>
                  <p style={{ fontSize: 14, marginTop: 10, lineHeight: 1.55, color: 'var(--fg-2)', flex: 1 }}>
                    {course.description}
                  </p>

                  <div style={{ display: 'flex', gap: 8, marginTop: 20 }}>
                    <Link
                      href={`/crypto/${course.name}`}
                      className={`btn ${course.has_access ? 'btn-primary' : ''}`}
                      style={{ flex: 1, fontSize: 12, textAlign: 'center' }}
                    >
                      {course.has_access ? '> continue learning' : 'view course →'}
                    </Link>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  )
}
