import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { fetchModule } from '../lib/api'
import MarkdownRenderer from '../components/MarkdownRenderer'

type ModuleMeta = { slug: string; title: string; order: number; filename: string }

type ModuleDetail = { meta: ModuleMeta; content: string }

export default function ModuleDetail() {
  const { slug } = useParams()
  const [data, setData] = useState<ModuleDetail | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let cancelled = false
    async function load() {
      try {
        if (!slug) return
        const d: ModuleDetail = await fetchModule(slug)
        if (!cancelled) setData(d)
      } catch (e: any) {
        if (!cancelled) setError(e?.message || 'Failed to load module')
      }
    }
    load()
    return () => { cancelled = true }
  }, [slug])

  if (error) return <p>{error}</p>
  if (!data) return <p>Loading…</p>

  return (
    <article>
      <p className="breadcrumb"><Link to="/modules">← Back to Modules</Link></p>
      <h1>{data.meta.title}</h1>
      <MarkdownRenderer markdown={data.content} />
    </article>
  )
}

