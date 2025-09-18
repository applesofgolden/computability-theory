import { Link } from 'react-router-dom'

export default function Home() {
  return (
    <section>
      <h1>Computability Theory</h1>
      <p>
        Explore the foundations of computability: Turing machines, recursive functions,
        the Church–Turing thesis, Gödel's contributions, and more.
      </p>
      <p>
        This course site is public/read-only. Content is rendered from Markdown sources.
      </p>
      <p>
        <Link to="/modules" className="btn">Browse Modules</Link>
      </p>
    </section>
  )
}

