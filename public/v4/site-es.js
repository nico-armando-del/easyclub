/* OnCluby · site v4 : les mouvements de linearity.io, sans bibliothèque.
   Apparitions au défilement, démo épinglée qui avance avec la page, survols, chat Cluby. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches
  document.documentElement.classList.add('js')
  const $ = (s, r = document) => r.querySelector(s)
  const $$ = (s, r = document) => [...r.querySelectorAll(s)]

  /* En-tête : fond posé dès qu'on descend, tiroir sur mobile */
  const entete = $('.entete')
  const surDefile = () => entete && entete.classList.toggle('defile', scrollY > 8)
  addEventListener('scroll', surDefile, { passive: true }); surDefile()
  const burger = $('.burger'), tiroir = $('.tiroir')
  if (burger && tiroir) burger.addEventListener('click', () => {
    const ouvert = tiroir.classList.toggle('ouvert'); burger.setAttribute('aria-expanded', String(ouvert))
  })

  /* Apparitions : une montée douce, une seule fois */
  const vus = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('vu'); vus.unobserve(e.target) } }), { rootMargin: '0px 0px -8% 0px', threshold: .12 })
  $$('.apparait').forEach((el) => vus.observe(el))

  /* Héros : le mot sélectionné change d'activité, comme un calque qu'on retape */
  const mot = $('#mot-change')
  if (mot && !calme) {
    const mots = JSON.parse(mot.dataset.mots), bloc = mot.parentElement, pause = (ms) => new Promise((r) => setTimeout(r, ms))
    const tourner = async () => {
      for (let i = 0; ; i = (i + 1) % mots.length) {
        await pause(2200)
        while (document.hidden) await pause(500)
        bloc.classList.add('en-frappe')
        const suivant = mots[(i + 1) % mots.length]
        let commun = 0; while (commun < suivant.length && mot.textContent[commun] === suivant[commun]) commun++
        for (let n = mot.textContent.length; n > commun; n--) { mot.textContent = mot.textContent.slice(0, n - 1); await pause(55) }
        await pause(220)
        for (let n = commun + 1; n <= suivant.length; n++) { mot.textContent = suivant.slice(0, n); await pause(80) }
        bloc.classList.remove('en-frappe')
      }
    }
    tourner()
  }

  /* Démo : les onglets avancent avec le défilement quand la section est épinglée, et au clic */
  const piste = $('.piste-demo')
  if (piste) {
    const onglets = $$('.demo .onglets [role=tab]'), scenes = $$('.demo .scene'), legende = $('#legende-demo')
    let actuel = -1
    const montrer = (i) => {
      if (i === actuel) return; actuel = i
      onglets.forEach((o, k) => o.setAttribute('aria-selected', String(k === i)))
      scenes.forEach((s, k) => s.classList.toggle('actif', k === i))
      $$('.mini, .mini-tel', scenes[i]).forEach((m) => window.lancerEcran && window.lancerEcran(m))
      if (legende) legende.innerHTML = '<span>' + scenes[i].dataset.legende + '</span>'
    }
    montrer(0)
    const epinglee = () => getComputedStyle($('.epingle')).position === 'sticky'
    const suivre = () => {
      if (!epinglee()) return
      const r = piste.getBoundingClientRect(), course = piste.offsetHeight - innerHeight + 68
      const p = Math.min(1, Math.max(0, -r.top / course))
      montrer(Math.min(onglets.length - 1, Math.floor(p * onglets.length)))
    }
    addEventListener('scroll', suivre, { passive: true })
    onglets.forEach((o, k) => o.addEventListener('click', () => {
      if (epinglee()) {
        const course = piste.offsetHeight - innerHeight + 68
        scrollTo({ top: piste.offsetTop + course * (k + .5) / onglets.length, behavior: calme ? 'auto' : 'smooth' })
      } else montrer(k)
    }))
  }

  /* Écrans simplifiés : l'animation se joue quand ils arrivent à l'écran, et les chiffres montent */
  const compter = (m) => $$('[data-compte]', m).forEach((el) => {
    if (calme) return
    const fin = Number(el.dataset.compte), t0 = performance.now(), duree = 1200
    const pas = (t) => { const k = Math.min(1, (t - t0) / duree), v = Math.round(fin * (1 - Math.pow(1 - k, 3))); el.textContent = 'milliers' in el.dataset ? v.toLocaleString('es-ES') : v; if (k < 1) requestAnimationFrame(pas) }
    requestAnimationFrame(pas)
  })
  const lancer = (m) => { m.classList.remove('joue'); void m.offsetWidth; m.classList.add('joue'); compter(m) }
  window.lancerEcran = lancer
  const vusEcrans = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting && !e.target.closest('.scene:not(.actif)')) { lancer(e.target); vusEcrans.unobserve(e.target) } }), { threshold: .35 })
  $$('.mini, .mini-tel').forEach((m) => vusEcrans.observe(m))

  /* Le site du club : choisir un type de club, le site se génère (clubs de démonstration) */
  const SITES = {
    volley: { nom: 'Club Voleibol Demo', logo: 'CV', adresse: 'club-voleibol-demo', c: ['#1E2DDB', '#D7F93B', '#fff'], photo: 'sport-volley.webp', titre: 'Sacar.<br><em>Ganar.</em>', phrase: 'Del minivoley al sénior, once equipos te esperan.', g: 'Equipos', voir: 'Ver los equipos', inscrits: 186, places: 14, jour: '14', mois: 'dic.', rdv: 'Sénior en casa', rdv2: 'Sábado, 20:00, pabellón del club', puces: ['Minivoley', 'Infantil', 'Cadete', 'Juvenil', 'Sénior', 'Ocio'], boutique: 'Tienda del club', produits: [['b-maillot-1.jpg', 'Camiseta', '35 €'], ['b-sweat-1.jpg', 'Sudadera', '42 €']], groupe: 'Infantil' },
    foot: { nom: 'Club de Fútbol Demo', logo: 'CF', adresse: 'club-futbol-demo', c: ['#14213D', '#F07A2A', '#fff'], photo: 'sport-football.webp', titre: 'Del benjamín<br><em>al sénior.</em>', phrase: 'Ocho equipos, con la ficha federativa en la cuota.', g: 'Equipos', voir: 'Ver los equipos', inscrits: 242, places: 8, jour: '7', mois: 'dic.', rdv: 'Cadete contra Estrella Demo', rdv2: 'Domingo, 10:30, campo municipal', puces: ['Prebenjamín', 'Benjamín', 'Alevín', 'Infantil', 'Cadete', 'Sénior', 'Veteranos'], boutique: 'Tienda del club', produits: [['b-maillot-2.jpg', 'Camiseta', '30 €'], ['b-short-1.jpg', 'Pantalón', '18 €']], groupe: 'Alevín' },
    danse: { nom: 'Estudio Danza Demo', logo: 'ED', adresse: 'estudio-danza-demo', c: ['#7A1F3D', '#FFC2D4', '#fff'], photo: 'sport-danse.webp', titre: 'El escenario<br><em>te espera.</em>', phrase: 'Clásico, jazz y hip-hop, con una clase de prueba gratis.', g: 'Clases', voir: 'Ver las clases', inscrits: 154, places: 11, jour: '21', mois: 'jun.', rdv: 'Gala de fin de curso', rdv2: 'Sábado, 18:00, teatro municipal', puces: ['Iniciación', 'Clásico', 'Jazz', 'Hip-hop', 'Contemporáneo', 'Adultos'], boutique: 'Gala y vestuario', produits: [['b-sweat-1.jpg', 'Sudadera', '38 €'], ['b-sac-1.jpg', 'Bolsa', '22 €']], groupe: 'Jazz, 8-10 años' },
    judo: { nom: 'Judo Club Demo', logo: 'JC', adresse: 'judo-club-demo', c: ['#111111', '#E63946', '#fff'], photo: 'sport-judo.webp', titre: 'El respeto,<br><em>luego la técnica.</em>', phrase: 'Seis grupos, de los peques a los adultos.', g: 'Grupos', voir: 'Ver los grupos', inscrits: 118, places: 6, jour: '18', mois: 'ene.', rdv: 'Paso de grado', rdv2: 'Sábado, 14:00, en el dojo', puces: ['Peques', 'Benjamín', 'Alevín', 'Infantil', 'Cadete', 'Adultos'], boutique: 'Tienda del dojo', produits: [['b-sac-1.jpg', 'Bolsa', '25 €'], ['b-sweat-1.jpg', 'Sudadera', '40 €']], groupe: 'Benjamín' },
    musique: { nom: 'Escuela de Música Demo', logo: 'EM', adresse: 'escuela-musica-demo', c: ['#3B2667', '#F2C14E', '#fff'], photo: 'sport-musique.webp', titre: 'Cada alumno<br><em>tiene su voz.</em>', phrase: 'Veintidós clases para niños, jóvenes y adultos.', g: 'Clases', voir: 'Ver las clases', inscrits: 201, places: 9, jour: '13', mois: 'dic.', rdv: 'Concierto de Navidad', rdv2: 'Sábado, 17:00, auditorio', puces: ['Iniciación', 'Piano', 'Guitarra', 'Canto', 'Batería', 'Coro'], boutique: 'Tienda de la escuela', produits: [['b-sweat-1.jpg', 'Sudadera', '36 €'], ['b-sac-1.jpg', 'Bolsa', '20 €']], groupe: 'Piano, principiante' },
    natation: { nom: 'Club Natación Demo', logo: 'CN', adresse: 'club-natacion-demo', c: ['#0B5C66', '#7FE3E0', '#fff'], photo: 'sport-natation.webp', titre: 'A la piscina<br><em>grande.</em>', phrase: 'Nueve grupos, de la escuela de natación a los másters.', g: 'Grupos', voir: 'Ver los grupos', inscrits: 264, places: 12, jour: '11', mois: 'ene.', rdv: 'Encuentro del club', rdv2: 'Domingo, 9:00, piscina municipal', puces: ['Escuela', 'Alevín', 'Infantil', 'Júnior', 'Máster', 'Aquagym'], boutique: 'Tienda del club', produits: [['b-sac-1.jpg', 'Bolsa', '24 €'], ['b-sweat-1.jpg', 'Sudadera', '39 €']], groupe: 'Escuela' },
  }
  const typesClub = $$('.types-club [role=tab]'), sg = $('#site-genere'), tel = $('#tel-site')
  if (sg) {
    let minuteurSite = null
    const ecrire = (id, v) => { const e = document.getElementById(id); if (e) e.textContent = v }
    const echap = (s) => String(s).replace(/[&<>"]/g, (x) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[x]))
    const rejouer = (x) => { if (!x) return; x.classList.toggle('genere', false); void x.offsetWidth; x.classList.toggle('genere', true) }
    const montrerSite = (cle) => {
      const s = SITES[cle]; if (!s) return
      typesClub.forEach((b) => b.setAttribute('aria-selected', String(b.dataset.type === cle)))
      const etat = $('#site-etat'); etat.textContent = 'Creando la web…'; etat.classList.add('encours')
      clearTimeout(minuteurSite)
      minuteurSite = setTimeout(() => {
        ;[sg, tel].forEach((x) => { if (!x) return; x.style.setProperty('--c1', s.c[0]); x.style.setProperty('--c2', s.c[1]); x.style.setProperty('--c3', s.c[2]) })
        ecrire('sg-nom', s.nom); ecrire('ts-nom', s.nom); ecrire('sg-logo', s.logo); ecrire('ts-logo', s.logo)
        ecrire('site-adresse', s.adresse + '.oncluby.com')
        $('#sg-photo').src = '/v4/img/' + s.photo; const tp = $('#ts-photo'); if (tp) tp.src = '/v4/img/' + s.photo
        $('#sg-titre').innerHTML = s.titre; const tt = $('#ts-titre'); if (tt) tt.innerHTML = s.titre
        ecrire('sg-phrase', s.phrase); ecrire('sg-groupes', s.g); ecrire('sg-voir', s.voir); ecrire('sg-t-groupes', s.g === 'Clases' ? 'Nuestras clases' : 'Nuestros ' + s.g.toLowerCase())
        ecrire('sg-inscrits', s.inscrits + ' inscritos'); ecrire('sg-places', s.places + ' plazas libres')
        $('#sg-barre').style.width = Math.round(100 * s.inscrits / (s.inscrits + s.places)) + '%'
        ecrire('sg-jour', s.jour); ecrire('sg-mois', s.mois); ecrire('sg-rdv', s.rdv); ecrire('sg-rdv2', s.rdv2)
        $('#sg-puces').innerHTML = s.puces.map((p) => '<span>' + echap(p) + '</span>').join('')
        ecrire('sg-t-boutique', s.boutique)
        $('#sg-produits').innerHTML = s.produits.map(([img, n, prix]) => '<span><img src="/v4/img/' + img + '" alt="" width="80" height="80"><b>' + echap(n) + '</b><small>' + echap(prix) + '</small></span>').join('')
        ecrire('ts-groupe-t', s.g === 'Clases' ? 'Clase' : s.g.replace(/s$/, '')); ecrire('ts-groupe', s.groupe)
        rejouer(sg); rejouer(tel)
        etat.textContent = 'Web lista'; etat.classList.remove('encours')
      }, calme ? 0 : 650)
    }
    typesClub.forEach((b) => b.addEventListener('click', () => montrerSite(b.dataset.type)))
  }

  /* Discussion Cluby : les messages arrivent un par un quand elle est à l'écran */
  $$('.discussion').forEach((d) => {
    const ms = $$('.m', d)
    new IntersectionObserver(([e], o) => {
      if (!e.isIntersecting) return; o.disconnect()
      ms.forEach((m, k) => setTimeout(() => m.classList.add('vu'), calme ? 0 : 350 + k * 750))
    }, { threshold: .4 }).observe(d)
  })

  /* Bascules, filtres, interrupteurs */
  $$('.filtres').forEach((f) => {
    const boutons = $$('button', f), tuiles = $$('.tuile', f.parentElement)
    boutons.forEach((b) => b.addEventListener('click', () => {
      boutons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)))
      tuiles.forEach((t) => t.classList.toggle('eteinte', b.dataset.f !== 'tout' && t.dataset.f !== b.dataset.f))
    }))
  })
  $$('.inter').forEach((b) => b.addEventListener('click', () => b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true'))))
  $$('[data-bascule]').forEach((g) => {
    const bs = $$('button', g), cible = $(g.dataset.bascule)
    bs.forEach((b) => b.addEventListener('click', () => {
      bs.forEach((x) => x.setAttribute('aria-pressed', String(x === b)))
      if (cible) $$('[data-etat]', cible).forEach((n) => { n.hidden = n.dataset.etat !== b.dataset.etat })
    }))
  })

  /* Langues : le même formulaire, en français ou en espagnol */
  const trad = $('#langues')
  if (trad) {
    const bs = $$('button', trad)
    bs.forEach((b) => b.addEventListener('click', () => {
      bs.forEach((x) => x.setAttribute('aria-pressed', String(x === b)))
      $$('.mot-trad').forEach((m) => { m.classList.add('sort'); setTimeout(() => { m.textContent = m.dataset[b.dataset.l]; m.classList.remove('sort') }, calme ? 0 : 180) })
    }))
  }

  /* Rangée de cartes : flèches et « + » qui déplie */
  $$('[data-rangee]').forEach((zone) => {
    const r = $('.rangee', zone), [g, d] = $$('.fleches button', zone)
    const maj = () => { g.disabled = r.scrollLeft < 8; d.disabled = r.scrollLeft + r.clientWidth > r.scrollWidth - 8 }
    const pas = () => r.firstElementChild.getBoundingClientRect().width + 16
    g.addEventListener('click', () => r.scrollBy({ left: -pas() })); d.addEventListener('click', () => r.scrollBy({ left: pas() }))
    r.addEventListener('scroll', maj, { passive: true }); maj()
  })
  $$('.carte-outil .plus').forEach((p) => p.addEventListener('click', () => {
    const c = p.closest('.carte-outil'); const o = c.classList.toggle('ouverte'); p.setAttribute('aria-expanded', String(o))
  }))

  /* Vérifications qui passent au vert (tout le club travaille) */
  $$('.verif').forEach((v, k) => new IntersectionObserver(([e], o) => {
    if (!e.isIntersecting) return; o.disconnect()
    setTimeout(() => { v.classList.add('fait'); v.lastChild.textContent = 'Confirmado por la junta' }, calme ? 0 : 900 + k * 500)
  }, { threshold: .6 }).observe(v))

  /* Fonctionnalités : la barre des familles suit la lecture */
  const liens = $$('.barre-familles a')
  if (liens.length) {
    const sections = liens.map((a) => $(a.getAttribute('href')))
    const lire = () => {
      let i = 0; sections.forEach((s, k) => { if (s && s.getBoundingClientRect().top < 220) i = k })
      liens.forEach((a, k) => a.classList.toggle('ici', k === i))
    }
    addEventListener('scroll', lire, { passive: true }); lire()
  }

  /* Pour qui : chercher une activité */
  const champAz = $('#cherche-az')
  if (champAz) {
    const items = $$('.az li'), lettres = $$('.az .lettre'), compte = $('#compte-az'), vide = $('.vide-az')
    const sansAccent = (t) => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
    const filtrer = () => {
      const q = sansAccent(champAz.value.trim()); let n = 0
      items.forEach((li) => { const ok = !q || sansAccent(li.textContent).includes(q); li.classList.toggle('cache', !ok); if (ok) n++ })
      lettres.forEach((l) => l.classList.toggle('cache', !$$('li:not(.cache)', l).length))
      compte.textContent = n + (n > 1 ? ' actividades' : ' actividad'); vide.style.display = n ? 'none' : 'block'
    }
    champAz.addEventListener('input', filtrer); filtrer()
  }

  /* Demander une démo : un formulaire simple, puis la personne envoie elle-même sa demande par WhatsApp
     ou par e-mail (rien n'est stocké sur le site, comme la page /demo). L'équipe recontacte ensuite. */
  const ecrireDemande = (c) => ['Hola, me gustaría una demo de OnCluby para nuestra asociación.',
    c.club && ('Asociación: ' + c.club), (c.prenom || c.nom) && ('Nombre: ' + [c.prenom, c.nom].filter(Boolean).join(' ').replace(/^(\S+) \1 /, '$1 ')),
    c.role && ('Papel: ' + c.role), c.coordonnees && ('Para contactarme: ' + c.coordonnees), c.message && ('Mensaje: ' + c.message)].filter(Boolean).join('\n')
  const lienWhatsApp = (m) => 'https://wa.me/33645049227?text=' + encodeURIComponent(m)
  const lienEmail = (m) => 'mailto:onclub.contact@gmail.com?subject=' + encodeURIComponent('Demo OnCluby') + '&body=' + encodeURIComponent(m)
  const dlg = $('#demande-demo')
  const ouvrirDemande = (e) => {
    if (e) e.preventDefault()
    if (!dlg) return
    const f = $('#formulaire-demo')
    f.reset(); $('.etape-form', f).hidden = false; $('.merci', f).hidden = true; $('.erreur-form', f).hidden = true
    $$('.invalide', f).forEach((x) => x.classList.remove('invalide'))
    dlg.showModal(); setTimeout(() => $('input[name=prenom]', f).focus(), 50)
  }
  if (dlg) {
    const f = $('#formulaire-demo')
    $$('[data-fermer]', dlg).forEach((b) => b.addEventListener('click', () => dlg.close()))
    dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close() })
    f.addEventListener('submit', (e) => {
      e.preventDefault()
      let ok = true
      $$('[required]', f).forEach((c) => { const vide = !c.value.trim(); c.classList.toggle('invalide', vide); if (vide) ok = false })
      $('.erreur-form', f).hidden = ok
      if (!ok) { $('.invalide', f).focus(); return }
      const v = (n) => (f.elements[n] ? f.elements[n].value.trim() : '')
      const message = ecrireDemande({ prenom: v('prenom'), nom: v('nom'), club: v('club'), role: v('poste'), coordonnees: v('contact'), message: v('message') })
      $('[data-envoi=whatsapp]', f).href = lienWhatsApp(message)
      $('[data-envoi=email]', f).href = lienEmail(message)
      $('.etape-form', f).hidden = true; $('.merci', f).hidden = false
    })
    $$('.champs [required]', f).forEach((c) => c.addEventListener('input', () => c.classList.remove('invalide')))
  }
  $$('[data-contact]').forEach((a) => a.addEventListener('click', ouvrirDemande))

  /* ---------- Le chat Cluby (accueil) ----------
     Réponses écrites à l'avance, ce n'est pas une IA : chaque phrase dit ce que la plateforme fait déjà. */
  const demarrerChat = (boite) => {
  const fil = $('.fil', boite), champ = $('.saisie input', boite)
  const carteDe = (i) => { const t = document.getElementById('carte-' + i); return t ? t.innerHTML : '' }
  /* Chaque réponse est courte, montre l'écran qui va avec, puis mène à la prise de contact :
     prénom et nom, club, rôle, e-mail ou téléphone. Ensuite l'équipe rappelle pour fixer la démo. */
  const SUJETS = [
    { nom: 'Las inscripciones', mots: ['inscri', 'expediente', 'socio', 'justificante', 'certificado', 'formulario', 'familia'],
      dit: 'Las familias se inscriben solas, con <b>un solo formulario para toda la familia</b>. El expediente llega completo a la junta, y lo que falta se ve enseguida.' },
    { nom: 'Los pagos', mots: ['cuota', 'pago', 'pagar', 'dinero', 'cobr', 'retras', 'atras', 'recordatorio', 'tesor', 'transferencia', 'impag', 'plazo'],
      dit: 'Tarjeta, transferencia o efectivo, <b>en 1 a 10 plazos</b>, en las fechas que fija el club. Ves quién ha pagado, y el recordatorio sale con un clic.' },
    { nom: 'Los horarios', mots: ['horario', 'sala', 'entrenamiento', 'campo', 'pabell', 'calendario', 'pista'],
      dit: 'Horarios, salas y entrenadores en una misma semana. <b>Un choque se ve antes de confirmarlo</b>, y los horarios llegan a las familias cuando tú lo decides.' },
    { nom: 'Las familias y WhatsApp', mots: ['correo', 'mail', 'mensaje', 'whatsapp', 'convoc', 'comunic', 'padre', 'madre', 'entrenador', 'partido', 'avisar'],
      dit: 'Cada equipo tiene <b>su grupo de WhatsApp conectado</b>, las convocatorias salen por equipo y las familias responden si vienen o no, sin cuenta.' },
    { nom: 'La tienda', mots: ['tienda', 'camiseta', 'venta', 'vender', 'stock', 'equipaci', 'puesto'],
      dit: 'Camisetas y equipaciones <b>vendidas en línea o en el puesto</b>, con el stock siempre al día.' },
    { nom: 'La web del club', mots: ['web', 'página', 'pagina', 'foto', 'internet', 'sitio'],
      dit: 'La web del club, con tus colores. <b>Se modifica haciendo clic encima</b> y está conectada a las inscripciones.' },
  ]
  const ECRANS = ['inscriptions', 'paiements', 'planning', 'whatsapp', 'boutique', 'site']
  const MOTS_TARIF = ['precio', 'coste', 'cuesta', 'tarifa', 'cuánto', 'cuanto', 'caro', 'suscripci', 'presupuesto', 'plan ', 'planes']
  const MOTS_CONTACT = ['demo', 'contact', 'llam', 'cita', 'probar', 'hablar', 'sí', 'si ']
  const ROLES = ['Presidente o presidenta', 'Tesorero o tesorera', 'Secretario o secretaria', 'Entrenador o entrenadora', 'Otro']
  let etape = 'libre', contact = {}
  const echapper = (x) => x.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]))
  const descendre = () => { fil.scrollTop = fil.scrollHeight }
  const ouvrir = () => { if (!boite.classList.contains('ouverte')) { boite.classList.add('ouverte'); champ.placeholder = 'Escribe tu mensaje…' } }
  if (matchMedia('(max-width:520px)').matches) champ.placeholder = champ.dataset.court
  const enleverChoix = () => $$('.choix', fil).forEach((c) => c.remove())
  const moi = (texte) => { enleverChoix(); const m = document.createElement('div'); m.className = 'msg moi'; const b = document.createElement('div'); b.className = 'texte-msg'; b.textContent = texte; m.append(b); fil.append(m); descendre() }
  const attendre = (ms) => new Promise((r) => setTimeout(r, calme ? 0 : ms))
  async function elle(html, { image = null, choix = [] } = {}) {
    const e = document.createElement('div'); e.className = 'msg'
    e.innerHTML = '<img class="av" src="/v4/img/cluby.png" alt=""><div class="texte-msg ecrit"><i></i><i></i><i></i></div>'
    fil.append(e); descendre(); await attendre(650)
    const t = $('.texte-msg', e); t.className = 'texte-msg'; t.innerHTML = html
    const modele = image && document.getElementById('ecran-' + image)
    if (modele) { const c = modele.content.firstElementChild.cloneNode(true); c.classList.add('msg-carte'); fil.append(c); lancer(c) }
    if (choix.length) {
      await attendre(250)
      const z = document.createElement('div'); z.className = 'choix'
      choix.forEach(([libelle, action, fort]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = libelle; if (fort) b.classList.add('fort'); b.addEventListener('click', () => { moi(libelle); action() }); z.append(b) })
      fil.append(z)
    }
    descendre()
  }
  const relance = (phrase) => elle(phrase, { choix: [['Sí, que me llamen', commencerContact, true], ['Otra pregunta', () => elle('Te escucho. Escríbela aquí, o elige:', { choix: SUJETS.slice(0, 4).map((s, k) => [s.nom, () => parler(k)]) })]] })
  async function parler(i) {
    etape = 'libre'
    await elle(SUJETS[i].dit, { image: ECRANS[i] })
    relance('Lo mejor es enseñártelo con tu club, en veinte minutos. <b>¿Te llamamos para fijar la demo?</b>')
  }
  function tarif() { etape = 'libre'; relance('El precio depende de tu club y del plan: Mini, Pro o Pro Max IA. <b>Para dártelo, ¿te llamamos?</b> Solo necesito unos datos.') }
  function commencerContact() { etape = 'nom'; elle('Con mucho gusto. <b>¿Tu nombre y tus apellidos?</b>'); champ.placeholder = 'Nombre y apellidos'; champ.focus({ preventScroll: true }) }
  function demanderClub() { etape = 'club'; elle(`Gracias, ${echapper(contact.prenom)}. <b>¿El nombre de tu club o de tu asociación?</b>`); champ.placeholder = 'Nombre del club' }
  function demanderRole() {
    etape = 'role'; champ.placeholder = 'Tu papel en el club'
    elle(`Anotado: ${echapper(contact.club)}. <b>¿Cuál es tu papel en el club?</b>`, { choix: ROLES.map((r) => [r, () => { contact.role = r; demanderCoordonnees() }]) })
  }
  function demanderCoordonnees() { etape = 'coordonnees'; elle('Una última cosa: <b>¿un correo o un teléfono</b> para llamarte?'); champ.placeholder = 'Correo o teléfono'; champ.focus({ preventScroll: true }) }
  function conclure() {
    etape = 'fini'; champ.placeholder = '¿Añadir algo a tu solicitud? (opcional)'
    const m = ecrireDemande({ prenom: '', nom: contact.nom, club: contact.club, role: contact.role, coordonnees: contact.coordonnees })
    elle(`Gracias, ${echapper(contact.prenom)}. Tu solicitud para <b>${echapper(contact.club)}</b> está lista: envíanosla con un gesto, y el equipo de OnCluby te contacta para fijar la demo.<span class="envois-chat"><a class="bouton plein petit" href="${lienWhatsApp(m)}" target="_blank" rel="noopener">Enviar por WhatsApp</a><a class="bouton clair petit" href="${lienEmail(m)}">Enviar por correo</a></span>`)
  }
  function comprendre(texte) {
    const t = texte.toLowerCase()
    if (etape === 'nom') { contact.prenom = texte.trim().split(/\s+/)[0].slice(0, 40); contact.nom = texte.trim().slice(0, 80); demanderClub(); return }
    if (etape === 'club') { contact.club = texte.trim().slice(0, 80); demanderRole(); return }
    if (etape === 'role') { contact.role = texte.trim().slice(0, 60); demanderCoordonnees(); return }
    if (etape === 'coordonnees') {
      const ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(texte.trim()) || texte.replace(/[\s.+()-]/g, '').match(/^\d{9,13}$/)
      if (!ok) { elle('No he reconocido un correo ni un teléfono. ¿Puedes probar otra vez?'); return }
      contact.coordonnees = texte.trim().slice(0, 80); conclure(); return
    }
    if (etape === 'fini') { contact.message = texte.slice(0, 500); const m = ecrireDemande({ prenom: '', nom: contact.nom, club: contact.club, role: contact.role, coordonnees: contact.coordonnees, message: contact.message }); elle(`Añadido a tu solicitud.<span class="envois-chat"><a class="bouton plein petit" href="${lienWhatsApp(m)}" target="_blank" rel="noopener">Enviar por WhatsApp</a><a class="bouton clair petit" href="${lienEmail(m)}">Enviar por correo</a></span>`); return }
    if (MOTS_TARIF.some((m) => t.includes(m))) { tarif(); return }
    if (MOTS_CONTACT.some((m) => t.includes(m))) { commencerContact(); return }
    const i = SUJETS.findIndex((s) => s.mots.some((m) => t.includes(m)))
    if (i !== -1) { parler(i); return }
    relance('Buena pregunta. OnCluby es <b>la plataforma en línea que gestiona lo administrativo del club</b>: inscripciones, pagos, horarios, familias y web. Lo más sencillo es hablarlo pensando en tu club. <b>¿Te llamamos?</b>')
  }
  boite.addEventListener('submit', (e) => { e.preventDefault(); const texte = champ.value.trim(); if (!texte) return; champ.value = ''; ouvrir(); moi(texte); comprendre(texte) })
  $$('[data-question]', boite).forEach((q) => q.addEventListener('click', () => { ouvrir(); moi(q.dataset.question); comprendre(q.dataset.question) }))
  }
  $$('form.boite').forEach(demarrerChat)
})()
