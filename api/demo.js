/*
  /api/demo — LA DEMANDE DE DÉMO ARRIVE DIRECTEMENT DANS NOTRE BOÎTE MAIL.

  Appelée par la page /demo (« On me rappelle ») et par le chat Cluby de l'accueil.
  La personne n'ouvre ni sa messagerie ni WhatsApp : la fonction envoie l'e-mail à sa
  place, par Resend. « Répondre » écrit à la personne si elle a laissé son e-mail.

  Rien n'est stocké ni journalisé ici (aucun console.* avec une réponse dedans).
  Si l'envoi échoue, la page propose WhatsApp ou l'e-mail, déjà remplis : aucune demande perdue.

  Variables (projet Vercel du site) :
    RESEND_API_KEY     la clé d'envoi (obligatoire)
    DEMO_DESTINATAIRE  qui reçoit, adresses séparées par des virgules (défaut : onclub.contact@gmail.com)
    DEMO_EXPEDITEUR    l'expéditeur, sur un domaine validé chez Resend (défaut : demandes@onclub.app)
*/
const ORIGINES = /^https:\/\/(oncluby\.com|onclub[a-z0-9-]*\.vercel\.app)$/
const EMAIL = /^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]{2,}$/
const TELEPHONE = /^\+?\d{9,15}$/

const passages = new Map() // une barrière simple contre les envois en rafale, par adresse
function tropSouvent(ip, maintenant = Date.now()) {
  const recents = (passages.get(ip) || []).filter((t) => maintenant - t < 10 * 60_000)
  recents.push(maintenant)
  passages.set(ip, recents)
  if (passages.size > 5000) passages.clear()
  return recents.length > 6
}

const reponse = (status, corps) => new Response(JSON.stringify(corps), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'private, no-store, max-age=0', 'x-robots-tag': 'noindex' },
})
/** Un texte d'une ligne (ou plusieurs pour le message), sans caractère de contrôle, coupé à la longueur utile. */
const net = (v, max, lignes = false) => typeof v === 'string'
  ? v.replace(lignes ? /[\u0000-\u0009\u000B-\u001F\u007F]/g : /[\u0000-\u001F\u007F]+/g, ' ').trim().slice(0, max) : ''
const html = (s) => s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]))

export default {
  async fetch(request) {
    if (request.method !== 'POST') return reponse(405, { ok: false })
    if (!ORIGINES.test(request.headers.get('origin') || '')) return reponse(403, { ok: false })
    let d
    try {
      const brut = await request.text()
      if (brut.length > 6000) return reponse(413, { ok: false })
      d = JSON.parse(brut)
    } catch { return reponse(400, { ok: false }) }
    if (!d || typeof d !== 'object') return reponse(400, { ok: false })
    // Le champ « site » est invisible : seul un robot le remplit. On lui répond oui, on n'envoie rien.
    if (d.site) return reponse(200, { ok: true })

    const nom = net(d.nom, 80), club = net(d.club, 100), contact = net(d.contact, 120)
    const tel = contact.replace(/[\s.()-]/g, '')
    const parEmail = EMAIL.test(contact)
    if (!nom || !club || !(parEmail || TELEPHONE.test(tel))) return reponse(422, { ok: false })
    if (tropSouvent((request.headers.get('x-forwarded-for') || '').split(',')[0] || 'inconnue')) return reponse(429, { ok: false })
    const cle = process.env.RESEND_API_KEY
    if (!cle) return reponse(503, { ok: false })

    const type = net(d.type, 80), taille = net(d.taille, 40)
    const lignes = [
      ['Nom', nom], ['Club', club], [parEmail ? 'E-mail' : 'Téléphone', contact], ['Activité', type], ['Adhérents', taille],
      ['Rôle', net(d.role, 60)], ['Formule regardée', net(d.offre, 40)], ['Message', net(d.message, 800, true)],
      ['Langue', d.langue === 'es' ? 'Espagnol' : 'Français'], ['Reçu par', d.origine === 'chat' ? 'Le chat Cluby de l’accueil' : 'La page de démo'],
    ].filter(([, v]) => v)
    const lien = parEmail ? `mailto:${contact}` : `tel:${tel}`
    const corps = {
      from: `OnCluby <${process.env.DEMO_EXPEDITEUR || 'demandes@onclub.app'}>`,
      to: (process.env.DEMO_DESTINATAIRE || 'onclub.contact@gmail.com').split(',').map((x) => x.trim()).filter(Boolean),
      ...(parEmail ? { reply_to: contact } : {}),
      subject: `Demande de démo : ${club}${taille ? ` (${taille} adhérents)` : ''}`,
      text: lignes.map(([k, v]) => `${k} : ${v}`).join('\n'),
      html: `<div style="font:16px/1.5 system-ui,sans-serif;color:#101714;max-width:520px"><h1 style="font-size:22px;margin:0 0 16px">${html(club)} demande une démo</h1><table style="border-collapse:collapse;width:100%">${lignes.map(([k, v]) => `<tr><td style="padding:8px 16px 8px 0;color:#5F6A64;vertical-align:top;white-space:nowrap">${k}</td><td style="padding:8px 0;font-weight:600">${html(v).replace(/\n/g, '<br>')}</td></tr>`).join('')}</table><p style="margin:24px 0 0"><a href="${html(lien)}" style="display:inline-block;background:#0F3B27;color:#fff;text-decoration:none;padding:12px 22px;border-radius:999px">${parEmail ? 'Répondre' : 'Appeler'}</a></p></div>`,
    }
    try {
      const r = await fetch('https://api.resend.com/emails', {
        method: 'POST', headers: { authorization: `Bearer ${cle}`, 'content-type': 'application/json' },
        body: JSON.stringify(corps), signal: AbortSignal.timeout(8000),
      })
      return r.ok ? reponse(200, { ok: true }) : reponse(502, { ok: false })
    } catch { return reponse(502, { ok: false }) }
  },
}
