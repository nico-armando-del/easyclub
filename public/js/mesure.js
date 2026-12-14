/*
  LA MESURE D'AUDIENCE (Google Analytics 4), sur toutes les pages du site.

  1. Rien ne part vers Google tant que la personne n'a pas accepté : ni script, ni cookie.
     « Accepter » et « Refuser » ont le même poids, le choix est gardé 180 jours (cookie
     oncluby_mesure) et se change par « Mesure d'audience » en bas de page.
  2. Seul oncluby.com est mesuré : ni les versions de test, ni l'appli, ni les sites des clubs
  3. Ce que la personne écrit (nom, club, téléphone, question à Cluby) ne part JAMAIS chez Google.
     Les liens WhatsApp et e-mail contiennent ces réponses : la mesure automatique des clics
     sortants est donc coupée pendant ces clics, et on envoie seulement « une demande est partie ».

  Événements : demo_ouverte, demo_etape, generate_lead (la demande est partie ou le créneau est
  réservé : l'objectif du site), contact, share, chat_commence, clic_connexion.
  La durée des cookies (13 mois, comptés depuis la première visite) se règle chez Google, dans les
  paramètres de la balise : la balise ignore ces réglages quand ils viennent de la page.
*/
(function () {
  'use strict'
  var ID = 'G-XFMPRPRNNN'
  var HOTE = 'oncluby.com'
  var NOM = 'oncluby_mesure'
  var DUREE = 180 * 24 * 3600
  var COUPE = 'ga-disable-' + ID

  var TEXTES = {
    fr: { titre: 'Nous aider à améliorer le site ?', texte: 'Avec votre accord, Google Analytics compte les visites et les pages lues. Ni publicité, ni revente.', plus: 'En savoir plus', oui: 'Accepter', non: 'Refuser', page: '/confidentialite#mesure-audience' },
    es: { titre: '¿Nos ayudas a mejorar la web?', texte: 'Si aceptas, Google Analytics cuenta las visitas y las páginas leídas. Sin publicidad ni venta de datos.', plus: 'Más información', oui: 'Aceptar', non: 'Rechazar', page: '/es/confidentialite#mesure-audience' },
    en: { titre: 'Help us improve the site?', texte: 'If you agree, Google Analytics counts visits and pages read. No advertising, no resale.', plus: 'Learn more (in French)', oui: 'Accept', non: 'Decline', page: '/confidentialite#mesure-audience' }
  }
  var T = TEXTES[(document.documentElement.lang || 'fr').slice(0, 2)] || TEXTES.fr

  /* ---------- Le choix ---------- */
  function lire() {
    var m = document.cookie.match(new RegExp('(?:^|; )' + NOM + '=([^;]*)'))
    return m ? m[1] : null
  }
  function ecrire(v) {
    document.cookie = NOM + '=' + v + '; Max-Age=' + DUREE + '; Path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '')
  }
  function effacerCookiesGoogle() {
    document.cookie.split('; ').forEach(function (c) {
      var nom = c.split('=')[0]
      if (!/^_ga/.test(nom)) return
      document.cookie = nom + '=; Max-Age=0; Path=/'
      document.cookie = nom + '=; Max-Age=0; Path=/; Domain=.' + HOTE // là où Google les pose
    })
  }

  /* ---------- Google Analytics ---------- */
  var actif = false
  function gtag() { window.dataLayer.push(arguments) }
  function demarrer() {
    window[COUPE] = false
    if (actif || location.hostname !== HOTE) return
    actif = true
    window.dataLayer = window.dataLayer || []
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' })
    gtag('js', new Date())
    gtag('config', ID, { allow_google_signals: false, allow_ad_personalization_signals: false })
    var s = document.createElement('script')
    s.async = true
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID
    document.head.appendChild(s)
  }
  function arreter() {
    window[COUPE] = true
    effacerCookiesGoogle()
  }
  function envoyer(nom, details) {
    if (!actif || window[COUPE]) return
    details = details || {}
    details.content_group = rubrique()
    details.transport_type = 'beacon' // la page peut se fermer juste après le clic
    gtag('event', nom, details)
  }
  /* Le parcours de démo (demo.js) et le chat (site.js) disent ici qu'une demande est partie : jamais ce qu'elle contient. */
  window.onclubyMesure = envoyer
  /** La famille de la page, la même dans les deux langues : accueil, tarifs, articles, sport… */
  function rubrique() {
    var p = location.pathname.replace(/^\/(es|en)(?=\/|$)/, '').split('/')[1]
    return p || 'accueil'
  }

  /* ---------- Ce qui compte : les demandes de démo ---------- */
  function ou(el) {
    if (el.closest('.aide')) return 'bulle'
    if (el.closest('.fil, form.boite')) return 'chat'
    if (el.closest('[data-demo]')) return 'page_demo'
    if (el.closest('.entete, .tiroir, header')) return 'entete'
    if (el.closest('.bandeau-fin')) return 'fin_de_page'
    if (el.closest('footer')) return 'pied'
    if (el.closest('[data-demo-fixe]')) return 'bouton_fixe'
    return 'page'
  }
  var coupure = null
  addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href], [data-contact]')
    if (!a) return
    var h = a.getAttribute('href') || ''
    var wa = /^https:\/\/wa\.me\//.test(h)
    if (wa || /^mailto:/.test(h)) {
      var methode = wa ? 'whatsapp' : 'email'
      if (a.closest('[data-recommander]')) envoyer('share', { method: methode })
      else if (a.matches('[data-envoi]') || a.closest('.envois-chat')) envoyer('generate_lead', { method: methode, origine: ou(a) })
      else envoyer('contact', { method: methode, origine: ou(a) })
      // L'adresse du lien contient les réponses de la personne : Google ne doit pas la lire.
      if (actif && !window[COUPE]) {
        window[COUPE] = true
        clearTimeout(coupure)
        coupure = setTimeout(function () { if (lire() === 'oui') window[COUPE] = false }, 1000)
      }
      return
    }
    if (a.hasAttribute('data-contact') || /^\/(es\/)?demo([?#]|$)/.test(h)) envoyer('demo_ouverte', { origine: ou(a) })
    else if (/^https:\/\/app\.oncluby\.com/.test(h)) envoyer('clic_connexion', { origine: ou(a) })
  }, true)

  var chat = false
  function debutChat() { if (!chat) { chat = true; envoyer('chat_commence') } }
  document.addEventListener('submit', function (e) {
    if (e.target.matches('form.boite')) debutChat()
  })
  document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('form.boite [data-question]')) debutChat() })

  /* ---------- Le bandeau ---------- */
  var carte = null
  function fermer() { if (carte) { carte.remove(); carte = null } }
  function choisir(v) {
    ecrire(v)
    fermer()
    if (v === 'oui') demarrer(); else arreter()
  }
  function ouvrir(focus) {
    if (carte) return
    var style = document.getElementById('style-mesure')
    if (!style) {
      style = document.createElement('style')
      style.id = 'style-mesure'
      style.textContent = '.mesure{position:fixed;left:20px;bottom:20px;z-index:60;box-sizing:border-box;width:min(384px,calc(100vw - 24px));padding:20px;border-radius:22px;background:#fff;color:#101714;font-family:inherit;box-shadow:0 24px 60px -20px rgb(15 59 39/.35),0 0 0 1px rgb(16 23 20/.07)}' +
        '.mesure h2{margin:0 0 6px;font:600 17px/1.3 inherit;font-size:17px;line-height:1.3;font-weight:600;letter-spacing:-.01em}' +
        '.mesure p{margin:0;font-size:14.5px;line-height:1.5;color:#3A443F}.mesure a{color:inherit;text-underline-offset:3px}' +
        '.mesure div{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}' +
        '.mesure button{min-height:44px;padding:0 16px;border:0;border-radius:999px;background:#0F3B27;color:#fff;font:inherit;font-size:15px;font-weight:500;cursor:pointer}' +
        '.mesure button:hover{background:#17503a}.mesure :focus-visible{outline:2.5px solid #087C43;outline-offset:3px}' +
        '@media (max-width:560px){.mesure{left:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));padding:18px}.mesure.dans-la-page{position:static;width:auto;margin:8px 16px calc(20px + env(safe-area-inset-bottom,0px));box-shadow:0 0 0 1px rgb(16 23 20/.1)}}@media print{.mesure{display:none}}'
      document.head.appendChild(style)
    }
    carte = document.createElement('section')
    // Sur téléphone, la page de démo tient dans l'écran : le bandeau y passe sous les choix, jamais dessus.
    carte.className = document.querySelector('[data-demo]') ? 'mesure dans-la-page' : 'mesure'
    carte.setAttribute('aria-labelledby', 'mesure-titre')
    carte.innerHTML = '<h2 id="mesure-titre">' + T.titre + '</h2><p>' + T.texte + ' <a href="' + T.page + '">' + T.plus + '</a></p><div><button type="button">' + T.non + '</button><button type="button">' + T.oui + '</button></div>'
    var b = carte.querySelectorAll('button')
    b[0].addEventListener('click', function () { choisir('non') })
    b[1].addEventListener('click', function () { choisir('oui') })
    document.body.appendChild(carte)
    if (focus) b[0].focus()
  }
  document.querySelectorAll('[data-mesure-ouvrir]').forEach(function (b) { b.addEventListener('click', function () { ouvrir(true) }) })

  var choix = lire()
  if (choix === 'oui') demarrer()
  else if (choix !== 'non') setTimeout(function () { ouvrir(false) }, 900)
})()
