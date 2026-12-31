import { useEffect, useState } from 'react'
import { getHistory } from '../api.js'
import { useLang } from '../i18n.jsx'
import Result from '../components/Result.jsx'

export default function History() {
  const { t, lang } = useLang()
  const [items, setItems] = useState(null)
  const [error, setError] = useState(false)
  const [open, setOpen] = useState(null)
  useEffect(() => { getHistory().then(setItems).catch(() => setError(true)) }, [])

  return (
    <div>
      <h1>{t('history')}</h1>
      {error && <p role="alert">{t('failed')}</p>}
      {!error && !items && <p>…</p>}
      {items?.length === 0 && <p className="card">{t('empty')}</p>}
      <ul className="space-y-3">
        {items?.map((s) => (
          <li key={s.id}>
            <div className="card flex flex-wrap items-center justify-between gap-2">
              <span><b>{s.crop_name}</b>: {s.disease_name} ({s.confidence}%)<br /><small>{new Date(s.created_at).toLocaleString(lang + '-IN')}</small></span>
              <button className="btn" onClick={() => setOpen(open === s.id ? null : s.id)}>{t('view')}</button>
            </div>
            {open === s.id && <Result result={s} />}
          </li>
        ))}
      </ul>
    </div>
  )
}
