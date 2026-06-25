'use client'

import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import api, { endpoints } from '@/lib/api'
import Topbar from '@/components/layout/Topbar'
import type { SyllabusPhase, SyllabusWeek, SyllabusSession, SessionType } from '@/types'

// ── session type meta ──────────────────────────────────────────────────

const SESSION_META: Record<SessionType, { label: string; color: string }> = {
  theory:          { label: 'Theory',          color: 'var(--fg-3)' },
  live_coding:     { label: 'Live Coding',      color: 'var(--accent)' },
  pr_workshop:     { label: 'PR Workshop',      color: '#7c6af7' },
  mentor_comms:    { label: 'Mentor Comms',     color: 'var(--warn)' },
  proposal_review: { label: 'Proposal Review',  color: '#e8a038' },
  tips_tricks:     { label: 'Tips & Tricks',    color: '#3bbf7a' },
  guest_talk:      { label: 'Guest Talk',       color: '#4ab4f5' },
  assignment:      { label: 'Assignment',       color: '#c97ef7' },
  sprint:          { label: 'Sprint',           color: '#f75f5f' },
}

const PHASE_COLORS = [
  'var(--accent)',
  '#7c6af7',
  '#e8a038',
  '#3bbf7a',
  '#f75f5f',
  '#4ab4f5',
]

// ── helpers ────────────────────────────────────────────────────────────

function formatDateRange(start: string | null, end: string | null): string {
  if (!start && !end) return ''
  const fmt = (d: string) => {
    const date = new Date(d)
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
  }
  if (start && end) return `${fmt(start)} – ${fmt(end)}`
  if (start) return fmt(start)
  return fmt(end!)
}

// ── sub-components ─────────────────────────────────────────────────────

function SessionBadge({ type }: { type: SessionType }) {
  const meta = SESSION_META[type]
  return (
    <span style={{
      fontFamily: 'var(--font-mono)',
      fontSize: 10,
      letterSpacing: '0.12em',
      textTransform: 'uppercase',
      padding: '2px 7px',
      border: `1px solid ${meta.color}`,
      borderRadius: 3,
      color: meta.color,
      whiteSpace: 'nowrap',
      flexShrink: 0,
    }}>
      {meta.label}
    </span>
  )
}

function SessionCard({ session }: { session: SyllabusSession }) {
  const [open, setOpen] = useState(false)
  const lines = session.content_markdown.split('\n').filter(Boolean)

  return (
    <div
      style={{
        borderLeft: `2px solid ${SESSION_META[session.session_type].color}`,
        paddingLeft: 14,
        marginBottom: 10,
      }}
    >
      <button
        onClick={() => setOpen(o => !o)}
        style={{
          background: 'none',
          border: 'none',
          padding: 0,
          cursor: 'pointer',
          display: 'flex',
          alignItems: 'flex-start',
          gap: 10,
          width: '100%',
          textAlign: 'left',
        }}
      >
        <SessionBadge type={session.session_type} />
        <span style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 13,
          color: 'var(--fg-1)',
          lineHeight: 1.4,
          flex: 1,
        }}>
          {session.title}
        </span>
        <span style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 12,
          color: 'var(--fg-4)',
          marginLeft: 8,
          flexShrink: 0,
        }}>
          {open ? '−' : '+'}
        </span>
      </button>

      {open && (
        <ul style={{ margin: '10px 0 0 0', padding: 0, listStyle: 'none' }}>
          {lines.map((line, i) => (
            <li key={i} style={{
              fontFamily: 'var(--font-mono)',
              fontSize: 12,
              color: 'var(--fg-3)',
              lineHeight: 1.6,
              paddingLeft: 12,
              position: 'relative',
              marginBottom: 2,
            }}>
              <span style={{ position: 'absolute', left: 0, color: 'var(--fg-5)' }}>·</span>
              {line.replace(/^-\s*/, '')}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

function WeekCard({ week, phaseColor }: { week: SyllabusWeek; phaseColor: string }) {
  const [open, setOpen] = useState(false)
  const dateStr = formatDateRange(week.date_start, week.date_end)

  return (
    <div style={{
      background: 'var(--bg-2)',
      border: '1px solid var(--line-2)',
      borderRadius: 'var(--r-4)',
      marginBottom: 8,
      overflow: 'hidden',
    }}>
      <button
        onClick={() => setOpen(o => !o)}
        style={{
          background: 'none',
          border: 'none',
          padding: '14px 18px',
          cursor: 'pointer',
          display: 'flex',
          alignItems: 'center',
          gap: 14,
          width: '100%',
          textAlign: 'left',
        }}
      >
        <span style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 11,
          color: phaseColor,
          fontWeight: 700,
          minWidth: 50,
        }}>
          W{String(week.number).padStart(2, '0')}
        </span>
        <span style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 13,
          color: 'var(--fg-1)',
          flex: 1,
        }}>
          {week.title}
        </span>
        {dateStr && (
          <span style={{
            fontFamily: 'var(--font-mono)',
            fontSize: 11,
            color: 'var(--fg-4)',
            display: 'none',
          }}
            className="week-date"
          >
            {dateStr}
          </span>
        )}
        <span style={{
          display: 'flex',
          gap: 4,
          marginLeft: 8,
        }}>
          {week.sessions.map(s => (
            <span
              key={s.id}
              style={{
                width: 6,
                height: 6,
                borderRadius: '50%',
                background: SESSION_META[s.session_type]?.color ?? 'var(--fg-5)',
              }}
            />
          ))}
        </span>
        <span style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 13,
          color: 'var(--fg-4)',
          marginLeft: 8,
        }}>
          {open ? '↑' : '↓'}
        </span>
      </button>

      {open && (
        <div style={{
          padding: '0 18px 16px',
          borderTop: '1px solid var(--line-2)',
          paddingTop: 16,
        }}>
          {dateStr && (
            <div style={{
              fontFamily: 'var(--font-mono)',
              fontSize: 11,
              color: 'var(--fg-4)',
              marginBottom: 14,
            }}>
              {dateStr}
            </div>
          )}
          {week.sessions.map(session => (
            <SessionCard key={session.id} session={session} />
          ))}
        </div>
      )}
    </div>
  )
}

// ── session type legend ────────────────────────────────────────────────

function Legend() {
  return (
    <div style={{
      display: 'flex',
      flexWrap: 'wrap',
      gap: '8px 14px',
      marginBottom: 28,
    }}>
      {(Object.entries(SESSION_META) as [SessionType, { label: string; color: string }][]).map(([, meta]) => (
        <span key={meta.label} style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
          <span style={{
            width: 8,
            height: 8,
            borderRadius: '50%',
            background: meta.color,
            display: 'inline-block',
            flexShrink: 0,
          }} />
          <span style={{
            fontFamily: 'var(--font-mono)',
            fontSize: 11,
            color: 'var(--fg-3)',
            textTransform: 'uppercase',
            letterSpacing: '0.1em',
          }}>
            {meta.label}
          </span>
        </span>
      ))}
    </div>
  )
}

// ── main page ──────────────────────────────────────────────────────────

export default function SyllabusPage() {
  const [activePhase, setActivePhase] = useState(0)

  const { data: phases, isLoading, isError } = useQuery<SyllabusPhase[]>({
    queryKey: ['syllabus'],
    queryFn: () => api.get(endpoints.syllabus).then(r => r.data.results ?? r.data),
    staleTime: 10 * 60 * 1000,
  })

  const current = phases?.find(p => p.number === activePhase) ?? phases?.[0]
  const phaseColor = PHASE_COLORS[activePhase] ?? 'var(--accent)'

  const totalWeeks = phases?.reduce((s, p) => s + p.weeks.length, 0) ?? 48
  const totalSessions = phases?.reduce((s, p) => p.weeks.reduce((ws, w) => ws + w.sessions.length, s), 0) ?? 144

  return (
    <>
      <Topbar crumb="syllabus" />
      <div style={{ padding: '32px', maxWidth: 900, width: '100%', margin: '0 auto' }}>
        {/* header */}
        <span className="eyebrow">// syllabus · open source programs</span>
        <h1 style={{ fontSize: 36, marginTop: 8, marginBottom: 4 }}>
          48-week curriculum<span style={{ color: 'var(--accent)' }}>/</span>
        </h1>
        <p style={{
          fontFamily: 'var(--font-mono)',
          fontSize: 13,
          color: 'var(--fg-3)',
          marginBottom: 28,
        }}>
          {totalWeeks} weeks · {totalSessions} sessions · GSoC · LFX · C4GT · ESOC · SOB
          <span style={{ color: 'var(--fg-5)', marginLeft: 12 }}>Jun 5, 2026 – May 7, 2027</span>
        </p>

        {/* legend */}
        <Legend />

        {/* phase tabs */}
        {isLoading && (
          <p style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--fg-4)' }}>
            loading syllabus...
          </p>
        )}
        {isError && (
          <p style={{ fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--danger)' }}>
            failed to load syllabus
          </p>
        )}

        {phases && (
          <>
            <div style={{
              display: 'flex',
              gap: 6,
              flexWrap: 'wrap',
              marginBottom: 24,
              borderBottom: '1px solid var(--line-2)',
              paddingBottom: 16,
            }}>
              {phases.map((phase) => {
                const color = PHASE_COLORS[phase.number] ?? 'var(--accent)'
                const isActive = phase.number === (current?.number ?? 0)
                return (
                  <button
                    key={phase.number}
                    onClick={() => setActivePhase(phase.number)}
                    style={{
                      background: isActive ? color + '18' : 'transparent',
                      border: `1px solid ${isActive ? color : 'var(--line-2)'}`,
                      borderRadius: 'var(--r-2)',
                      padding: '6px 14px',
                      cursor: 'pointer',
                      fontFamily: 'var(--font-mono)',
                      fontSize: 12,
                      color: isActive ? color : 'var(--fg-3)',
                      textAlign: 'left',
                    }}
                  >
                    <span style={{ fontWeight: 700 }}>P{phase.number}</span>
                    <span style={{ marginLeft: 8, opacity: 0.8 }}>{phase.name}</span>
                    <span style={{ marginLeft: 8, opacity: 0.5, fontSize: 10 }}>
                      W{phase.start_week}–W{phase.end_week}
                    </span>
                  </button>
                )
              })}
            </div>

            {/* active phase */}
            {current && (
              <>
                <div style={{
                  background: 'var(--bg-2)',
                  border: `1px solid ${phaseColor}30`,
                  borderRadius: 'var(--r-4)',
                  padding: '16px 20px',
                  marginBottom: 20,
                }}>
                  <div style={{
                    fontFamily: 'var(--font-mono)',
                    fontSize: 10,
                    color: phaseColor,
                    textTransform: 'uppercase',
                    letterSpacing: '0.16em',
                    marginBottom: 6,
                  }}>
                    // phase {current.number}
                  </div>
                  <div style={{
                    fontFamily: 'var(--font-mono)',
                    fontSize: 16,
                    color: 'var(--fg-1)',
                    fontWeight: 700,
                    marginBottom: 6,
                  }}>
                    {current.name}
                  </div>
                  <div style={{
                    fontFamily: 'var(--font-mono)',
                    fontSize: 12,
                    color: 'var(--fg-3)',
                    marginBottom: 6,
                  }}>
                    {current.theme}
                  </div>
                  <div style={{
                    fontFamily: 'var(--font-mono)',
                    fontSize: 11,
                    color: 'var(--fg-4)',
                    display: 'flex',
                    gap: 16,
                  }}>
                    <span>Weeks {current.start_week}–{current.end_week}</span>
                    {current.start_date && current.end_date && (
                      <span>{formatDateRange(current.start_date, current.end_date)}</span>
                    )}
                    <span>{current.weeks.length} weeks · {current.weeks.reduce((s, w) => s + w.sessions.length, 0)} sessions</span>
                  </div>
                </div>

                <div>
                  {current.weeks.map(week => (
                    <WeekCard key={week.id} week={week} phaseColor={phaseColor} />
                  ))}
                </div>
              </>
            )}
          </>
        )}
      </div>
    </>
  )
}
