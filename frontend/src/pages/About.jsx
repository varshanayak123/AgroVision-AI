import { useLang } from '../i18n.jsx'
export default function About() {
  const { t } = useLang()
  return (<div className="card max-w-2xl space-y-3"><h1>{t('about')}</h1><p>{t('aboutText')}</p><p className="font-semibold">{t('disclaimer')}</p></div>)
}
