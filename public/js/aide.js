/*
  LA BULLE D'AIDE, en bas à droite de toutes les pages (sauf /demo, /en et la présentation) :
  demander une démo, être rappelé, lire les guides. Trois liens, aucun service tiers.
*/
(function () {
  'use strict'
  var es = document.documentElement.lang === 'es', p = es ? '/es' : ''
  var T = es
    ? { ouvrir: 'Ayuda', fermer: 'Cerrar', bonjour: 'Hola 👋 ¿Te ayudamos?', liens: ['Solicitar una demo', 'Que me llamen', 'Leer las guías'] }
    : { ouvrir: 'Aide', fermer: 'Fermer', bonjour: 'Bonjour 👋 Besoin d’aide ?', liens: ['Demander une démo', 'Être rappelé', 'Lire les guides'] }
  var LIENS = [p + '/demo', p + '/demo?choix=rappel', p + '/ressources#guides']
  var svg = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>' }
  var ICONES = ['<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/>', '<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2.5 2.5 0 0 1-2.7 2.5A16.5 16.5 0 0 1 4 6.2 2.5 2.5 0 0 1 6.5 3.5z"/>', '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.8 10.6c.8.7 1.3 1.5 1.3 2.4h5c0-.9.5-1.7 1.3-2.4A6 6 0 0 0 12 3z"/>']
  var style = document.createElement('style')
  style.textContent = '.aide{position:fixed;right:20px;bottom:20px;z-index:55;font-family:inherit;color:#101714}.aide *{box-sizing:border-box}.aide svg{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}' +
    '.aide-bulle{width:60px;height:60px;border:0;border-radius:50%;display:grid;place-items:center;background:#0F3B27;color:#fff;cursor:pointer;box-shadow:0 14px 30px -10px rgb(15 59 39/.6);transition:transform .2s}.aide-bulle:hover{transform:scale(1.06)}' +
    '.aide-carte{position:absolute;right:0;bottom:76px;width:min(340px,calc(100vw - 32px));border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 30px 70px -24px rgb(15 59 39/.5),0 0 0 1px rgb(16 23 20/.06);animation:aide-monte .3s cubic-bezier(.2,.7,.2,1)}.aide-carte[hidden]{display:none}@keyframes aide-monte{from{opacity:0;transform:translateY(14px)}}' +
    '.aide-tete{display:flex;align-items:center;justify-content:space-between;padding:12px 12px 12px 22px;background:#0F3B27;color:#fff;font-weight:700;font-size:19px;letter-spacing:-.02em}.aide-tete span{display:flex;align-items:center;gap:10px}.aide-tete img{width:34px;height:17px}.aide-tete button{width:44px;height:44px;border:0;border-radius:50%;background:none;color:inherit;cursor:pointer;display:grid;place-items:center}.aide-tete button:hover{background:rgb(255 255 255/.12)}' +
    '.aide-corps{padding:22px;display:grid;gap:12px}.aide-corps p{margin:0 0 6px;font-size:17px;line-height:1.4;font-weight:500;text-align:center}.aide-corps a{display:flex;align-items:center;gap:14px;min-height:56px;padding:8px 16px;border-radius:16px;border:1.5px solid #D8DED7;color:inherit;text-decoration:none;font-size:16px;font-weight:500;transition:border-color .15s,background .15s}.aide-corps a:hover{border-color:#087C43;background:#F6FBF7}.aide-corps a svg{color:#087C43}' +
    '.aide :focus-visible{outline:2.5px solid #20C76B;outline-offset:3px}' +
    '@media (max-width:759px){.aide{right:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px))}.aide-bulle{width:54px;height:54px}body:has(.demo-fixe.montre) .aide{bottom:calc(84px + env(safe-area-inset-bottom,0px))}body:has(.mesure) .aide,.consentement-ouvert .aide,.aide.sur-chat{display:none}}@media (prefers-reduced-motion:reduce){.aide *{animation:none!important;transition:none!important}}@media print{.aide{display:none}}'
  document.head.appendChild(style)
  var a = document.createElement('div')
  a.className = 'aide'
  a.innerHTML = '<div class="aide-carte" id="aide-carte" role="region" aria-label="' + T.ouvrir + '" hidden><div class="aide-tete"><span><img src="/v4/img/logo.svg" alt="" width="34" height="17">OnCluby</span><button type="button" aria-label="' + T.fermer + '">' + svg('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div><div class="aide-corps"><p>' + T.bonjour + '</p>' +
    T.liens.map(function (nom, i) { return '<a href="' + LIENS[i] + '">' + svg(ICONES[i]) + nom + '</a>' }).join('') + '</div></div>' +
    '<button type="button" class="aide-bulle" aria-controls="aide-carte" aria-expanded="false" aria-label="' + T.ouvrir + '">' + svg('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>') + '</button>'
  document.body.appendChild(a)
  var carte = a.querySelector('.aide-carte'), bulle = a.querySelector('.aide-bulle')
  function bascule(ouvert, rendreFocus) {
    carte.hidden = !ouvert
    bulle.setAttribute('aria-expanded', String(ouvert))
    if (ouvert) carte.querySelector('.aide-corps a').focus({ preventScroll: true })
    else if (rendreFocus) bulle.focus()
  }
  bulle.addEventListener('click', function () { bascule(carte.hidden, true) })
  a.querySelector('.aide-tete button').addEventListener('click', function () { bascule(false, true) })
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !carte.hidden) bascule(false, true) })
  document.addEventListener('click', function (e) { if (!carte.hidden && !a.contains(e.target)) bascule(false) })
  // Sur téléphone, la bulle s'efface quand le chat Cluby passe dessous : elle cacherait son bouton d'envoi.
  var chats = document.querySelectorAll('form.boite'), dessous = new Set()
  if (chats.length && 'IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) dessous.add(e.target); else dessous.delete(e.target) })
      a.classList.toggle('sur-chat', dessous.size > 0)
    }, { rootMargin: '-82% 0px 0px 0px' })
    chats.forEach(function (c) { obs.observe(c) })
  }
})()
