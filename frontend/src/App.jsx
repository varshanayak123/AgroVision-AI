import { NavLink, Route, Routes } from 'react-router'
import { useLang } from './i18n.jsx'
import Home from './pages/Home.jsx'
import Detect from './pages/Detect.jsx'
import History from './pages/History.jsx'
import About from './pages/About.jsx'

export default function App() {
  const { t, lang, setLang } = useLang()
  const links = [['/', 'home'], ['/detect', 'detect'], ['/history', 'history'], ['/about', 'about']]
  return (
    <div className="flex min-h-screen flex-col">
      <header className="bg-green-900 text-white">
        <nav className="mx-auto flex max-w-5xl flex-wrap items-center gap-2 p-3">
          <span className="mr-auto text-xl font-bold">🌿 AgroVision AI</span>
          <select value={lang} onChange={(e) => setLang(e.target.value)} aria-label="Language" className="rounded bg-white p-1 text-green-900 sm:order-last">
            <option value="en">English</option><option value="hi">हिन्दी</option><option value="mr">मराठी</option>
          </select>
          <div className="flex w-full flex-wrap gap-1 sm:w-auto">
            {links.map(([to, key]) => (
              <NavLink key={to} to={to} className={({ isActive }) => `rounded px-3 py-1.5 ${isActive ? 'bg-white text-green-900' : 'hover:bg-green-700'}`}>{t(key)}</NavLink>
            ))}
          </div>
        </nav>
      </header>
      <main className="mx-auto w-full max-w-5xl flex-1 p-4">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/detect" element={<Detect />} />
          <Route path="/history" element={<History />} />
          <Route path="/about" element={<About />} />
          <Route path="*" element={<Home />} />
        </Routes>
      </main>
      <footer className="border-t border-green-200 p-4 text-center text-sm">{t('disclaimer')}</footer>
    </div>
  )
}
