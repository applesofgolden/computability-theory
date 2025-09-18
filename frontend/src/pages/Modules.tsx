import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchModules, fetchModule } from '../lib/api'
import SearchBar from '../components/SearchBar'

type ModuleMeta = { slug: string; title: string; order: number; filename: string }

type ModuleDetail = { meta: ModuleMeta; content: string }

export default function Modules() {
  const [modules, setModules] = useState<ModuleMeta[]>([])
  const [index, setIndex] = useState<Record<string, string>>({})
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    async function load() {
      setLoading(true)
      const list: ModuleMeta[] = await fetchModules()
      if (cancelled) return
      setModules(list)
      // Fetch full content for simple client-side search (small corpus)
      const entries = await Promise.all(
        list.map(async (m) => {
          const d: ModuleDetail = await fetchModule(m.slug)
          return [m.slug, `${m.title}\n${d.content}`] as const
        })
      )
      if (cancelled) return
      setIndex(Object.fromEntries(entries))
      setLoading(false)
    }
    load()
    return () => { cancelled = true }
  }, [])

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase()
    if (!q) return modules
    return modules.filter(m => {
      const hay = (index[m.slug] || `${m.title} ${m.slug}`).toLowerCase()
      return hay.includes(q)
    })
  }, [modules, index, query])

  return (
    <section>
      <h1>Modules</h1>
      <SearchBar value={query} onChange={setQuery} placeholder="Search modules and content..." />
      {loading && <p>Loading modules…</p>}
      <ul className="module-list">
        {filtered.map(m => (
          <li key={m.slug}>
            <Link to={`/modules/${m.slug}`}>
              <span className="order">{m.order.toString().padStart(2, '0')}</span>
              <span className="title">{m.title}</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  )
}

