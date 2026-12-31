import { Link } from 'react-router'
import { useLang } from '../i18n.jsx'

export default function Home() {
  const { t } = useLang()
  return (
    <>
      <section className="rounded-2xl bg-green-800 px-6 py-14 text-white sm:px-10">
        <h1 className="max-w-xl text-4xl leading-tight sm:text-5xl">{t('hero')}</h1>
        <p className="mb-6 max-w-lg text-green-100">{t('intro')}</p>
        <Link to="/detect" className="btn bg-white text-green-900 hover:bg-green-100">{t('start')}</Link>
      </section>
      <h2 className="mt-8">{t('features')}</h2>
      <ul className="grid gap-3 sm:grid-cols-3">{['f1', 'f2', 'f3'].map((k) => <li key={k} className="card">{t(k)}</li>)}</ul>
      <h2 className="mt-8">{t('how')}</h2>
      <ol className="card list-inside list-decimal space-y-2">{['s1', 's2', 's3'].map((k) => <li key={k}>{t(k)}</li>)}</ol>
    </>
  )
}
