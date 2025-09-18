import { Link, Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import Modules from './pages/Modules'
import ModuleDetail from './pages/ModuleDetail'
import NotFound from './pages/NotFound'
import LoadingBar from './components/LoadingBar'

export default function App() {
  return (
    <div className="container">
      <LoadingBar />
      <header className="site-header">
        <div className="brand">
          <img src="/favicon.svg" className="brand-logo" alt="Apples of Gold LLC" />
          <div>
            <span className="brand-title">Computability Theory</span>
            <span className="brand-sponsor">Sponsored by Apples of Gold LLC</span>
          </div>
        </div>
        <nav>
          <Link to="/">Home</Link>
          <Link to="/modules">Modules</Link>
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/modules" element={<Modules />} />
          <Route path="/modules/:slug" element={<ModuleDetail />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
      <footer className="site-footer">© {new Date().getFullYear()} Apples of Gold LLC</footer>
    </div>
  )
}

