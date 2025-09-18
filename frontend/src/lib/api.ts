import { startLoading, endLoading } from './loading'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function fetchModules() {
  startLoading()
  try {
    const res = await fetch(`${API_BASE}/api/modules`)
    if (!res.ok) throw new Error('Failed to load modules')
    return res.json()
  } finally {
    endLoading()
  }
}

export async function fetchModule(slug: string) {
  startLoading()
  try {
    const res = await fetch(`${API_BASE}/api/modules/${slug}`)
    if (!res.ok) throw new Error('Module not found')
    return res.json()
  } finally {
    endLoading()
  }
}

