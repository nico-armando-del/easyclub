/*
  LE PARCOURS DE DÉMO (/demo) : une question par écran. Voir src/pages/demo.astro.
  La demande part par /api/demo ; si l'envoi échoue, WhatsApp ou l'e-mail déjà remplis.
*/
(function () {
  'use strict'
  var boite = document.querySelector('[data-demo]')
  if (!boite) return
  var T = JSON.parse(boite.getAttribute('data-textes'))
  var q = new URLSearchParams(location.search)
  var OFFRES = { mini: 'Mini', pro: 'Pro', max: 'Pro Max IA' }
  var rep = { type: '', taille: '', offre: OFFRES[q.get('offre')] || '' }
  var PAS = { type: 1, taille: 2, moyen: 3, creneau: 3, rappel: 3, merci: 3, secours: 3 }
  /* L'étape d'avant, toujours la même : le bouton « Retour » ne mène jamais dans une impasse, même arrivé par un lien direct. */
  var AVANT = { taille: 'type', moyen: 'taille', creneau: 'moyen', rappel: 'moyen', secours: 'rappel' }
  var retour = boite.querySelector('[data-retour]')
  var avance = boite.querySelector('[data-avance]')
  var form = boite.querySelector('form[data-vue="rappel"]')
  var mesure = function (nom, d) { if (window.onclubyMesure) window.onclubyMesure(nom, d) }

  function montrer(vue, premier) {
    boite.querySelectorAll('[data-vue]').forEach(function (v) { v.hidden = v.getAttribute('data-vue') !== vue })
    var n = PAS[vue]
    avance.setAttribute('aria-valuenow', n)
    avance.setAttribute('aria-label', T.etape.replace('{n}', n))
    avance.querySelectorAll('i').forEach(function (i, k) { i.classList.toggle('ici', k < n) })
    retour.hidden = vue === 'merci'
    retour.querySelector('span').textContent = AVANT[vue] ? T.retour : T.sortir
    if (vue === 'creneau') agenda()
    if (premier) return
    boite.querySelector('[data-vue="' + vue + '"] h2').focus({ preventScroll: true })
    var haut = boite.querySelector('.dm-droite').getBoundingClientRect().top
    if (haut < 0 || haut > innerHeight / 2) scrollTo({ top: scrollY + haut - 8, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' })
  }
  /* Chaque étape est une page de l'historique : la flèche du navigateur et le geste du téléphone
     reviennent d'une étape au lieu de quitter la page. Aucune réponse personnelle n'y est gardée. */
  var vue = 'type'
  function etat() { return { demo: vue, type: rep.type, taille: rep.taille } }
  function aller(v) { vue = v; history.pushState(etat(), ''); montrer(v) }
  addEventListener('popstate', function (e) {
    var s = e.state
    if (!s || !s.demo) return
    if (s.demo === vue) { history.back(); return } // une étape déjà quittée par « Retour »
    vue = s.demo; rep.type = s.type; rep.taille = s.taille; montrer(vue)
  })
  var dou = document.referrer && new URL(document.referrer)
  if (dou && dou.origin === location.origin && !/\/demo$/.test(dou.pathname)) retour.href = dou.href
  retour.addEventListener('click', function (e) {
    if (!AVANT[vue]) return // première étape : le lien ramène à la page d'où l'on vient
    e.preventDefault()
    vue = AVANT[vue]; history.replaceState(etat(), ''); montrer(vue)
  })

  boite.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return
    if (b.hasAttribute('data-type')) { rep.type = b.getAttribute('data-valeur'); mesure('demo_etape', { etape: 'adherents' }); aller('taille') }
    else if (b.hasAttribute('data-taille')) { rep.taille = b.getAttribute('data-taille'); mesure('demo_etape', { etape: 'moyen' }); aller('moyen') }
    else if (b.hasAttribute('data-moyen')) { var m = b.getAttribute('data-moyen'); mesure('demo_etape', { etape: m }); aller(m) }
  })

  /* ---------- L'agenda Calendly, chargé seulement quand on le demande ----------
     Les réponses voyagent dans les étiquettes utm : elles s'affichent dans le rendez-vous, côté Calendly. */
  function adresseAgenda(dedans) {
    var u = new URL(boite.getAttribute('data-calendly'))
    u.searchParams.set('utm_source', 'oncluby.com')
    if (rep.type) u.searchParams.set('utm_campaign', rep.type)
    if (rep.taille) u.searchParams.set('utm_content', rep.taille)
    if (dedans) { u.searchParams.set('embed_domain', location.hostname); u.searchParams.set('embed_type', 'Inline'); u.searchParams.set('hide_event_type_details', '1'); u.searchParams.set('primary_color', '0f3b27') }
    return u.href
  }
  function agenda() {
    boite.querySelector('[data-agenda-lien]').href = adresseAgenda(false)
    var place = boite.querySelector('[data-agenda]'), src = adresseAgenda(true)
    if (place.firstChild && place.firstChild.src === src) return
    place.textContent = ''
    var f = document.createElement('iframe')
    f.src = src; f.title = 'Calendly'
    place.appendChild(f)
  }
  var pris = false
  addEventListener('message', function (e) {
    if (e.origin !== 'https://calendly.com' || !e.data) return
    var cadre = boite.querySelector('[data-agenda] iframe')
    if (e.data.event === 'calendly.page_height' && cadre && e.data.payload) cadre.style.height = Math.max(620, parseInt(e.data.payload.height, 10) || 0) + 'px'
    if (e.data.event !== 'calendly.event_scheduled' || pris) return
    pris = true
    mesure('generate_lead', { method: 'calendly', origine: 'page_demo' })
  })

  /* ---------- « On me rappelle » ---------- */
  var val = function (n) { return form.elements[n].value.trim() }
  var joignable = function (c) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c) || /^\+?\d{9,15}$/.test(c.replace(/[\s.()-]/g, '')) }
  function secours() {
    var m = [T.bonjour, T.association + val('club'), T.nom + val('nom'), T.contact + val('contact'), rep.type && T.activite + rep.type, rep.taille && T.adherents + rep.taille].filter(Boolean).join('\n')
    var wa = boite.querySelector('[data-envoi="whatsapp"]'), mail = boite.querySelector('[data-envoi="email"]')
    wa.href = wa.href.split('?')[0] + '?text=' + encodeURIComponent(m)
    mail.href = mail.href.split('?')[0] + '?subject=' + encodeURIComponent(T.sujet) + '&body=' + encodeURIComponent(m)
    aller('secours')
  }
  form.addEventListener('input', function (e) { e.target.removeAttribute('aria-invalid') })
  form.addEventListener('submit', function (e) {
    e.preventDefault()
    var erreur = form.querySelector('[data-erreur]'), bouton = form.querySelector('[type=submit]')
    var faux = ['nom', 'club', 'contact'].filter(function (n) { return !val(n) })
    var texte = faux.length ? T.manque : ''
    if (!faux.length && !joignable(val('contact'))) { faux = ['contact']; texte = T.contactFaux }
    ;['nom', 'club', 'contact'].forEach(function (n) { if (faux.indexOf(n) >= 0) form.elements[n].setAttribute('aria-invalid', 'true'); else form.elements[n].removeAttribute('aria-invalid') })
    erreur.textContent = texte; erreur.hidden = !texte
    if (texte) { form.elements[faux[0]].focus(); return }
    var mot = bouton.textContent
    bouton.disabled = true; bouton.textContent = T.envoi
    fetch('/api/demo', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ nom: val('nom'), club: val('club'), contact: val('contact'), site: val('site'), type: rep.type, taille: rep.taille, offre: rep.offre, langue: document.documentElement.lang, origine: 'page' })
    }).then(function (r) { return r.ok }, function () { return false }).then(function (ok) {
      bouton.disabled = false; bouton.textContent = mot
      if (!ok) { secours(); return }
      mesure('generate_lead', { method: 'rappel', origine: 'page_demo' })
      form.reset(); vue = 'merci'; history.replaceState(etat(), ''); montrer('merci')
    })
  })

  /* ---------- L'arrivée ---------- */
  var voulu = (q.get('type') || '').replace(/[^a-z]/g, '')
  var carte = voulu && boite.querySelector('[data-type~="' + voulu + '"]')
  if (carte) { rep.type = carte.getAttribute('data-valeur'); vue = 'taille' }
  var choix = q.get('choix')
  if (choix === 'rappel' || choix === 'creneau') vue = choix
  var garde = history.state
  if (garde && PAS[garde.demo]) { vue = garde.demo; rep.type = garde.type; rep.taille = garde.taille } // page rechargée
  history.replaceState(etat(), '')
  montrer(vue, true)
})()
