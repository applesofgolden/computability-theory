import { useEffect, useState } from 'react'
import { subscribe } from '../lib/loading'

export default function LoadingBar() {
  const [count, setCount] = useState(0)
  useEffect(() => subscribe(setCount), [])
  if (count <= 0) return null
  return <div className="loading-bar" aria-live="polite" aria-busy="true" />
}

