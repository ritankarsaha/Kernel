'use client'

import { useState } from 'react'
import { useParams } from 'next/navigation'
import Link from 'next/link'
import { useQuery, useMutation } from '@tanstack/react-query'
import api, { endpoints } from '@/lib/api'
import Topbar from '@/components/layout/Topbar'

interface CryptoVideo {
  id: number
  title: string
  slug: string
  thumbnail_url: string
  order: number
  completed: boolean
}

interface CryptoVideoTopic {
  id: number
  name: string
  slug: string
  is_free_preview: boolean
  videos: CryptoVideo[]
}

interface CryptoCourseDetail {
  id: number
  name: string
  display_name: string
  description: string
  long_description: string
  thumbnail_url: string
  price_inr: number
  price_display: string
  has_access: boolean
  video_topics: CryptoVideoTopic[]
}

export default function CryptoCourseDetailPage() {
  const { name } = useParams<{ name: string }>()
  const [payLoading, setPayLoading] = useState(false)
  const [payError, setPayError] = useState('')

  const { data: course, isLoading, isError } = useQuery<CryptoCourseDetail>({
    queryKey: ['crypto', 'course', name],
    queryFn: () => api.get(endpoints.crypto.course(name)).then(r => r.data),
    enabled: !!name,
  })

  async function handleBuy() {
    if (!course) return
    setPayLoading(true)
    setPayError('')
    try {
      const { data } = await api.post(endpoints.payments.createOrder, {
        course_type: 'crypto_course',
        course_id: course.id,
      })

      const options = {
        key: data.razorpay_key_id,
        amount: data.amount_paise,
        currency: 'INR',
        name: 'kernel/',
        description: course.display_name,
        order_id: data.razorpay_order_id,
        handler: async (response: { razorpay_order_id: string; razorpay_payment_id: string; razorpay_signature: string }) => {
          try {
            await api.post(endpoints.payments.verify, {
              razorpay_order_id: response.razorpay_order_id,
              razorpay_payment_id: response.razorpay_payment_id,
              razorpay_signature: response.razorpay_signature,
            })
            window.location.reload()
          } catch {
            setPayError('payment verification failed. contact support.')
          }
        },
        prefill: {},
        theme: { color: '#39ff7a' },
        modal: { ondismiss: () => setPayLoading(false) },
      }

      // Load Razorpay script if not already loaded
      if (!(window as any).Razorpay) {
        await new Promise<void>((resolve, reject) => {
          const script = document.createElement('script')
          script.src = 'https://checkout.razorpay.com/v1/checkout.js'
          script.onload = () => resolve()
          script.onerror = () => reject(new Error('Failed to load Razorpay'))
          document.body.appendChild(script)
        })
      }

      const rzp = new (window as any).Razorpay(options)
      rzp.on('payment.failed', () => {
        setPayError('payment failed. try again.')
        setPayLoading(false)
      })
      rzp.open()
    } catch (e: any) {
      setPayError(e?.response?.data?.error || 'something went wrong.')
      setPayLoading(false)
    }
  }

  if (isLoading) {
    return (
      <>
        <Topbar crumb={`crypto / ${name}`} />
        <div style={{ padding: 32, fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--fg-3)' }}>
          loading<span className="blink">_</span>
        </div>
      </>
    )
  }

  if (isError || !course) {
    return (
      <>
        <Topbar crumb="crypto" />
        <div style={{ padding: 32, fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--danger)' }}>
          course not found.{' '}
          <Link href="/crypto" style={{ color: 'var(--accent)' }}>← back</Link>
        </div>
      </>
    )
  }

  const totalVideos = course.video_topics.reduce((s, t) => s + t.videos.length, 0)
  const completedVideos = course.video_topics.reduce(
    (s, t) => s + t.videos.filter(v => v.completed).length, 0,
  )

  return (
    <>
      <Topbar crumb={`crypto / ${course.name}`} />
      <div style={{ padding: 32, maxWidth: 1280, width: '100%', margin: '0 auto' }}>

        {/* Header */}
        <Link href="/crypto" style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-4)', border: 0, display: 'inline-flex', alignItems: 'center', gap: 6, marginBottom: 20 }}>
          ← crypto
        </Link>

        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 32, marginBottom: 32 }}>
          <div>
            <span className="eyebrow">// crypto · course</span>
            <h1 style={{ fontSize: 36, marginTop: 8, marginBottom: 8 }}>{course.display_name}</h1>
            <p style={{ fontSize: 15, color: 'var(--fg-2)', maxWidth: 560, lineHeight: 1.6 }}>{course.description}</p>
          </div>

          {/* Access / purchase panel */}
          <div className="card" style={{ minWidth: 260, padding: 24, flexShrink: 0 }}>
            {course.has_access ? (
              <>
                <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--accent)', marginBottom: 12 }}>
                  ✓ enrolled
                </div>
                {totalVideos > 0 && (
                  <>
                    <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--fg-3)', marginBottom: 6 }}>
                      {completedVideos}/{totalVideos} videos completed
                    </div>
                    <div style={{ height: 4, background: 'var(--bg-3)', borderRadius: 2, overflow: 'hidden', marginBottom: 16 }}>
                      <div style={{ height: '100%', width: `${totalVideos ? (completedVideos / totalVideos) * 100 : 0}%`, background: 'var(--accent)', transition: 'width 0.4s' }} />
                    </div>
                  </>
                )}
              </>
            ) : (
              <>
                <div style={{ fontFamily: 'var(--font-mono)', fontSize: 24, fontWeight: 700, color: 'var(--fg-1)', marginBottom: 4 }}>
                  {course.price_display}
                </div>
                <div style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--fg-4)', marginBottom: 16 }}>
                  one-time · lifetime access
                </div>
                {payError && (
                  <div style={{ fontFamily: 'var(--font-mono)', fontSize: 12, color: 'var(--danger)', marginBottom: 12 }}>
                    {payError}
                  </div>
                )}
                <button
                  className="btn btn-primary"
                  style={{ width: '100%', fontSize: 13 }}
                  onClick={handleBuy}
                  disabled={payLoading}
                >
                  {payLoading ? 'opening checkout…' : '> buy now'}
                </button>
              </>
            )}
          </div>
        </div>

        {/* Video topics */}
        {course.video_topics.length === 0 ? (
          <div style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--fg-3)', padding: '40px 0', borderTop: '1px solid var(--line-2)' }}>
            {course.has_access
              ? 'no videos uploaded yet — check back soon.'
              : 'purchase to see the full curriculum.'}
          </div>
        ) : (
          <div style={{ borderTop: '1px solid var(--line-2)', paddingTop: 24, display: 'flex', flexDirection: 'column', gap: 16 }}>
            {course.video_topics.map((topic) => (
              <div key={topic.id} className="card" style={{ padding: 0, overflow: 'hidden' }}>
                <div style={{ padding: '14px 20px', borderBottom: topic.videos.length ? '1px solid var(--line-2)' : 'none', display: 'flex', alignItems: 'center', gap: 10 }}>
                  <span style={{ fontFamily: 'var(--font-mono)', fontSize: 13, fontWeight: 600, color: 'var(--fg-1)' }}>
                    {topic.name}
                  </span>
                  {topic.is_free_preview && (
                    <span style={{ fontFamily: 'var(--font-mono)', fontSize: 10, color: 'var(--accent)', border: '1px solid var(--accent)', borderRadius: 'var(--r-2)', padding: '2px 6px' }}>
                      free preview
                    </span>
                  )}
                  <span style={{ marginLeft: 'auto', fontFamily: 'var(--font-mono)', fontSize: 11, color: 'var(--fg-4)' }}>
                    {topic.videos.length} video{topic.videos.length !== 1 ? 's' : ''}
                  </span>
                </div>
                {topic.videos.map((video, vi) => (
                  <Link
                    key={video.id}
                    href={`/crypto/${course.name}/${topic.slug}/${video.slug}`}
                    style={{
                      display: 'flex', alignItems: 'center', gap: 12,
                      padding: '12px 20px',
                      borderTop: vi > 0 ? '1px solid var(--line-1)' : 'none',
                      color: 'var(--fg-2)', border: 0, textDecoration: 'none',
                    }}
                    className="nav-link"
                  >
                    <span style={{ fontFamily: 'var(--font-mono)', fontSize: 11, color: video.completed ? 'var(--accent)' : 'var(--fg-4)', width: 20, textAlign: 'right', flexShrink: 0 }}>
                      {video.completed ? '✓' : String(vi + 1).padStart(2, '0')}
                    </span>
                    <span style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: video.completed ? 'var(--fg-1)' : 'var(--fg-2)' }}>
                      {video.title}
                    </span>
                  </Link>
                ))}
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  )
}
