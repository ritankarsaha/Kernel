import axios from 'axios'
import { createClient } from './supabase/client'

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
})

api.interceptors.request.use(async (config) => {
  const supabase = createClient()
  const { data: { session } } = await supabase.auth.getSession()
  if (session?.access_token) {
    config.headers.Authorization = `Bearer ${session.access_token}`
  }
  return config
})

api.interceptors.response.use(
  (res) => res,
  async (error) => {
    if (error.response?.status === 401) {
      // Token is invalid/expired — sign out and redirect to login
      const supabase = createClient()
      await supabase.auth.signOut()
      if (typeof window !== 'undefined') {
        window.location.href = '/auth/login'
      }
    }
    return Promise.reject(error)
  },
)

export default api

export const endpoints = {
  auth: {
    me: '/api/v1/auth/me/',
  },
  dashboard: '/api/v1/dashboard/',
  publicStats: '/api/v1/public/stats/',
  activity: '/api/v1/activity/',
  notifications: '/api/v1/notifications/',
  notificationsReadAll: '/api/v1/notifications/read-all/',
  notificationRead: (pk: number) => `/api/v1/notifications/${pk}/read/`,
  arena: {
    problems: '/api/v1/arena/problems/',
    patterns: '/api/v1/arena/patterns/',
    daily: '/api/v1/arena/daily/',
    contests: '/api/v1/arena/contests/',
    problem: (slug: string) => `/api/v1/arena/problems/${slug}/`,
    submit: (slug: string) => `/api/v1/arena/problems/${slug}/submit/`,
    joinContest: (slug: string) => `/api/v1/arena/contests/${slug}/join/`,
  },
  workshop: {
    tracks: '/api/v1/workshop/tracks/',
    track: (name: string) => `/api/v1/workshop/tracks/${name}/`,
    modules: (name: string) => `/api/v1/workshop/tracks/${name}/modules/`,
    module: (name: string, slug: string) => `/api/v1/workshop/tracks/${name}/modules/${slug}/`,
    progress: '/api/v1/workshop/progress/',
  },
  warroom: {
    programs: '/api/v1/warroom/programs/',
    program: (name: string) => `/api/v1/warroom/programs/${name}/`,
    contest: (name: string) => `/api/v1/warroom/contests/${name}/`,
    video: (name: string, topic: string, video: string) =>
      `/api/v1/warroom/contests/${name}/videos/${topic}/${video}/`,
    videoProgress: (pk: number) => `/api/v1/warroom/videos/${pk}/progress/`,
    videoNotes: (pk: number) => `/api/v1/warroom/videos/${pk}/notes/`,
    videoNote: (pk: number) => `/api/v1/warroom/notes/${pk}/`,
    orgs: '/api/v1/warroom/orgs/',
    tracking: '/api/v1/warroom/tracking/',
    proposals: '/api/v1/warroom/proposals/',
    proposal: (pk: number) => `/api/v1/warroom/proposals/${pk}/`,
    roadmap: '/api/v1/warroom/roadmap/',
  },
  courses: {
    myEnrollments: '/api/v1/courses/my-enrollments/',
  },
  crypto: {
    courses: '/api/v1/crypto/',
    course: (name: string) => `/api/v1/crypto/${name}/`,
    video: (course: string, topic: string, video: string) =>
      `/api/v1/crypto/${course}/${topic}/${video}/`,
    videoProgress: (pk: number) => `/api/v1/crypto/videos/${pk}/progress/`,
    videoNotes: (pk: number) => `/api/v1/crypto/videos/${pk}/notes/`,
    videoNote: (pk: number) => `/api/v1/crypto/notes/${pk}/`,
  },
  payments: {
    createOrder: '/api/v1/payments/create-order/',
    verify: '/api/v1/payments/verify/',
    myOrders: '/api/v1/payments/my-orders/',
    myAccess: '/api/v1/payments/my-access/',
  },
  syllabus: '/api/v1/syllabus/',
} as const
