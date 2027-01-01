import { useEffect, useState } from 'react'
import { predict } from '../api.js'
import { useLang } from '../i18n.jsx'
import Result from '../components/Result.jsx'

export default function Detect() {
  const { t, lang } = useLang()
  const [file, setFile] = useState(null)
  const [crop, setCrop] = useState('')
  const [preview, setPreview] = useState('')
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)

  useEffect(() => () => { if (preview) URL.revokeObjectURL(preview) }, [preview])
  useEffect(() => setResult(null), [lang])

  function pick(f) {
    if (!f || busy) return
    setResult(null)
    if (!['image/jpeg', 'image/png'].includes(f.type) || f.size > 5 * 1024 * 1024) {
      setFile(null); setPreview(''); setError('badFile'); return
    }
    setError(''); setFile(f); setPreview(URL.createObjectURL(f))
  }

  async function analyze() {
    setBusy(true); setError(''); setResult(null)
    try { setResult(await predict(file, lang, crop)) }
    catch (e) { console.error(e); setError('failed') }
    finally { setBusy(false) }
  }

  const input = (label, camera) => (
    <label className="btn focus-within:ring-4">
      {t(label)}
      <input type="file" className="sr-only" accept="image/jpeg,image/png" capture={camera ? 'environment' : undefined}
        onChange={(e) => { pick(e.target.files[0]); e.target.value = '' }} />
    </label>
  )

  return (
    <div className="mx-auto max-w-2xl">
      <h1>{t('detect')}</h1>
      <label className="mb-3 block font-semibold">
        {t('selectCrop')}
        <select className="card mt-1 block w-full p-2" value={crop} disabled={busy} onChange={(e) => { setCrop(e.target.value); setResult(null) }}>
          <option value="" disabled>—</option>
          {['Tomato', 'Potato', 'Apple', 'Grape', 'Corn'].map((c) => <option key={c} value={c}>{t(c)}</option>)}
        </select>
      </label>
      <p className="mb-3 text-sm">{t('tip')}</p>
      <div className="card border-2 border-dashed text-center" onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => { e.preventDefault(); pick(e.dataTransfer.files[0]) }}>
        {preview && <img src={preview} alt={file.name} className="mx-auto mb-3 max-h-72 rounded-lg" />}
        <p className="mb-3">{t('drop')}</p>
        <div className="flex flex-wrap justify-center gap-3">{input('choose')}{input('camera', true)}</div>
      </div>
      <button className="btn mt-4 w-full" disabled={!file || !crop || busy} onClick={analyze}>{busy ? t('loading') : t('analyze')}</button>
      {busy && <div className="mx-auto mt-4 size-10 animate-spin rounded-full border-4 border-green-200 border-t-green-700" />}
      {error && <p role="alert" className="mt-3 text-red-700">{t(error)}</p>}
      {result && <Result result={result} />}
    </div>
  )
}
