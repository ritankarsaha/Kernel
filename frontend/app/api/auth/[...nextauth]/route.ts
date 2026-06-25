// NextAuth removed — auth is now handled by Supabase.
// This file is kept to avoid 404s from old bookmarks; it returns 410 Gone.
import { NextResponse } from 'next/server'
export async function GET() { return NextResponse.json({ error: 'deprecated' }, { status: 410 }) }
export async function POST() { return NextResponse.json({ error: 'deprecated' }, { status: 410 }) }
