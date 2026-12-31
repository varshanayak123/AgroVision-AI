import { useLang } from '../i18n.jsx'

export default function Result({ result }) {
  const { t } = useLang()
  return (
    <section className="card mt-4 space-y-3" aria-live="polite">
      {result.demo && <p className="rounded bg-amber-200 p-3 font-bold text-amber-950">{t('demo')}</p>}
      {result.low_confidence && <p className="rounded bg-amber-100 p-3 text-amber-950">{t('low')}</p>}
      <h2>{t('crop')}: {result.crop_name}<br />{t('disease')}: {result.disease_name}</h2>
      {result.confidence != null && (
        <div>{t('confidence')}: {result.confidence}%<progress className="block w-full accent-green-700" value={result.confidence} max="100" /></div>
      )}
      {[['symptoms', result.symptoms], ['prevention', result.prevention_tips], ['next', result.next_steps]].map(([k, v]) => v && (
        <div key={k}><h3 className="font-semibold">{t(k)}</h3><p>{v}</p></div>
      ))}
      {result.saved === false && !result.demo && <p className="text-sm">{t('notSaved')}</p>}
    </section>
  )
}
