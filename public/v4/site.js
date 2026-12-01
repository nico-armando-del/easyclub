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
    const pas = (t) => { const k = Math.min(1, (t - t0) / duree), v = Math.round(fin * (1 - Math.pow(1 - k, 3))); el.textContent = 'milliers' in el.dataset ? v.toLocaleString('fr-FR') : v; if (k < 1) requestAnimationFrame(pas) }
    requestAnimationFrame(pas)
  })
  const lancer = (m) => { m.classList.remove('joue'); void m.offsetWidth; m.classList.add('joue'); compter(m) }
  window.lancerEcran = lancer
  const vusEcrans = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting && !e.target.closest('.scene:not(.actif)')) { lancer(e.target); vusEcrans.unobserve(e.target) } }), { threshold: .35 })
  $$('.mini, .mini-tel').forEach((m) => vusEcrans.observe(m))

  /* Le site du club : choisir un type de club, le site se génère (clubs de démonstration) */
  const SITES = {
    volley: { nom: 'Volley Club Démo', logo: 'VC', adresse: 'volley-club-demo', c: ['#1E2DDB', '#D7F93B', '#fff'], photo: 'sport-volley.webp', titre: 'Servir.<br><em>Gagner.</em>', phrase: 'Du baby volley aux seniors, onze équipes vous attendent.', g: 'Équipes', voir: 'Voir les équipes', inscrits: 186, places: 14, jour: '14', mois: 'déc.', rdv: 'Seniors R2 à domicile', rdv2: 'Samedi, 20 h, gymnase du club', puces: ['Baby volley', 'M13', 'M15', 'M18', 'Seniors', 'Loisirs'], boutique: 'Boutique du club', produits: [['b-maillot-1.jpg', 'Maillot', '35 €'], ['b-sweat-1.jpg', 'Sweat', '42 €']], groupe: 'M13' },
    foot: { nom: 'Football Club Démo', logo: 'FC', adresse: 'football-club-demo', c: ['#14213D', '#F07A2A', '#fff'], photo: 'sport-football.webp', titre: 'Du U9<br><em>aux seniors.</em>', phrase: 'Huit équipes, une licence comprise dans la cotisation.', g: 'Équipes', voir: 'Voir les équipes', inscrits: 242, places: 8, jour: '7', mois: 'déc.', rdv: 'U15 contre Étoile Démo', rdv2: 'Dimanche, 10 h 30, stade municipal', puces: ['U9', 'U11', 'U13', 'U15', 'U18', 'Seniors', 'Vétérans'], boutique: 'Boutique du club', produits: [['b-maillot-2.jpg', 'Maillot', '30 €'], ['b-short-1.jpg', 'Short', '18 €']], groupe: 'U11' },
    danse: { nom: 'Studio Danse Démo', logo: 'SD', adresse: 'studio-danse-demo', c: ['#7A1F3D', '#FFC2D4', '#fff'], photo: 'sport-danse.webp', titre: 'La scène<br><em>vous attend.</em>', phrase: 'Classique, jazz et hip-hop, avec un cours d’essai offert.', g: 'Cours', voir: 'Voir les cours', inscrits: 154, places: 11, jour: '21', mois: 'juin', rdv: 'Gala de fin d’année', rdv2: 'Samedi, 18 h, salle des fêtes', puces: ['Éveil', 'Classique', 'Jazz', 'Hip-hop', 'Contemporain', 'Adultes'], boutique: 'Gala et tenues', produits: [['b-sweat-1.jpg', 'Sweat du studio', '38 €'], ['b-sac-1.jpg', 'Sac', '22 €']], groupe: 'Jazz, 8-10 ans' },
    judo: { nom: 'Judo Club Démo', logo: 'JC', adresse: 'judo-club-demo', c: ['#111111', '#E63946', '#fff'], photo: 'sport-judo.webp', titre: 'Le respect,<br><em>puis la technique.</em>', phrase: 'Six groupes, du baby judo aux adultes.', g: 'Groupes', voir: 'Voir les groupes', inscrits: 118, places: 6, jour: '18', mois: 'janv.', rdv: 'Passage de grades', rdv2: 'Samedi, 14 h, au dojo', puces: ['Baby judo', 'Poussins', 'Benjamins', 'Minimes', 'Ados', 'Adultes'], boutique: 'Boutique du dojo', produits: [['b-sac-1.jpg', 'Sac de sport', '25 €'], ['b-sweat-1.jpg', 'Sweat', '40 €']], groupe: 'Poussins' },
    musique: { nom: 'École de musique Démo', logo: 'EM', adresse: 'ecole-musique-demo', c: ['#3B2667', '#F2C14E', '#fff'], photo: 'sport-musique.webp', titre: 'Chaque élève<br><em>a sa voix.</em>', phrase: 'Vingt-deux cours pour les enfants, les ados et les adultes.', g: 'Cours', voir: 'Voir les cours', inscrits: 201, places: 9, jour: '13', mois: 'déc.', rdv: 'Concert de Noël', rdv2: 'Samedi, 17 h, auditorium', puces: ['Éveil musical', 'Piano', 'Guitare', 'Chant', 'Batterie', 'Chorale'], boutique: 'Boutique de l’école', produits: [['b-sweat-1.jpg', 'Sweat de l’école', '36 €'], ['b-sac-1.jpg', 'Sac à partitions', '20 €']], groupe: 'Piano, débutant' },
    natation: { nom: 'Club Nautique Démo', logo: 'CN', adresse: 'club-nautique-demo', c: ['#0B5C66', '#7FE3E0', '#fff'], photo: 'sport-natation.webp', titre: 'Dans le<br><em>grand bain.</em>', phrase: 'Neuf groupes, de l’école de natation aux masters.', g: 'Groupes', voir: 'Voir les groupes', inscrits: 264, places: 12, jour: '11', mois: 'janv.', rdv: 'Meeting du club', rdv2: 'Dimanche, 9 h, piscine municipale', puces: ['École de nage', 'Avenirs', 'Jeunes', 'Juniors', 'Masters', 'Aquaforme'], boutique: 'Boutique du club', produits: [['b-sac-1.jpg', 'Sac de piscine', '24 €'], ['b-sweat-1.jpg', 'Sweat', '39 €']], groupe: 'École de nage' },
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
      const etat = $('#site-etat'); etat.textContent = 'Création du site…'; etat.classList.add('encours')
      clearTimeout(minuteurSite)
      minuteurSite = setTimeout(() => {
        ;[sg, tel].forEach((x) => { if (!x) return; x.style.setProperty('--c1', s.c[0]); x.style.setProperty('--c2', s.c[1]); x.style.setProperty('--c3', s.c[2]) })
        ecrire('sg-nom', s.nom); ecrire('ts-nom', s.nom); ecrire('sg-logo', s.logo); ecrire('ts-logo', s.logo)
        ecrire('site-adresse', s.adresse + '.oncluby.com')
        $('#sg-photo').src = '/v4/img/' + s.photo; const tp = $('#ts-photo'); if (tp) tp.src = '/v4/img/' + s.photo
        $('#sg-titre').innerHTML = s.titre; const tt = $('#ts-titre'); if (tt) tt.innerHTML = s.titre
        ecrire('sg-phrase', s.phrase); ecrire('sg-groupes', s.g); ecrire('sg-voir', s.voir); ecrire('sg-t-groupes', s.g === 'Cours' ? 'Nos cours' : 'Nos ' + s.g.toLowerCase())
        ecrire('sg-inscrits', s.inscrits + ' inscrits'); ecrire('sg-places', s.places + ' places encore libres')
        $('#sg-barre').style.width = Math.round(100 * s.inscrits / (s.inscrits + s.places)) + '%'
        ecrire('sg-jour', s.jour); ecrire('sg-mois', s.mois); ecrire('sg-rdv', s.rdv); ecrire('sg-rdv2', s.rdv2)
        $('#sg-puces').innerHTML = s.puces.map((p) => '<span>' + echap(p) + '</span>').join('')
        ecrire('sg-t-boutique', s.boutique)
        $('#sg-produits').innerHTML = s.produits.map(([img, n, prix]) => '<span><img src="/v4/img/' + img + '" alt="" width="80" height="80"><b>' + echap(n) + '</b><small>' + echap(prix) + '</small></span>').join('')
        ecrire('ts-groupe-t', s.g === 'Cours' ? 'Cours' : s.g.replace(/s$/, '')); ecrire('ts-groupe', s.groupe)
        rejouer(sg); rejouer(tel)
        etat.textContent = 'Site prêt'; etat.classList.remove('encours')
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
    setTimeout(() => { v.classList.add('fait'); v.lastChild.textContent = 'Validé par le bureau' }, calme ? 0 : 900 + k * 500)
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
      compte.textContent = n + (n > 1 ? ' activités' : ' activité'); vide.style.display = n ? 'none' : 'block'
    }
    champAz.addEventListener('input', filtrer); filtrer()
  }

  /* Demander une démo : un formulaire simple, puis la personne envoie elle-même sa demande par WhatsApp
     ou par e-mail (rien n'est stocké sur le site, comme la page /demo). L'équipe recontacte ensuite. */
  const ecrireDemande = (c) => ['Bonjour, je voudrais une démo d’OnCluby pour notre association.',
    c.club && ('Association : ' + c.club), (c.prenom || c.nom) && ('Nom : ' + [c.prenom, c.nom].filter(Boolean).join(' ').replace(/^(\S+) \1 /, '$1 ')),
    c.role && ('Rôle : ' + c.role), c.coordonnees && ('Pour me recontacter : ' + c.coordonnees), c.message && ('Message : ' + c.message)].filter(Boolean).join('\n')
  const lienWhatsApp = (m) => 'https://wa.me/33645049227?text=' + encodeURIComponent(m)
  const lienEmail = (m) => 'mailto:onclub.contact@gmail.com?subject=' + encodeURIComponent('Démo OnCluby') + '&body=' + encodeURIComponent(m)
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
    { nom: 'Les inscriptions', mots: ['inscri', 'dossier', 'adh', 'rentr', 'pièce', 'piece', 'certificat', 'licence', 'formulaire', 'famille'],
      dit: 'Les familles s’inscrivent seules, avec <b>un seul formulaire pour toute la famille</b>. Le dossier arrive complet au bureau, et ce qui manque se voit tout de suite.' },
    { nom: 'Les paiements', mots: ['cotis', 'paie', 'paye', 'argent', 'encaiss', 'retard', 'relance', 'tréso', 'treso', 'chèque', 'cheque', 'impay', 'échéance', 'echeance', 'fois'],
      dit: 'Carte, chèque ou espèces, <b>en 1 à 10 fois</b>, aux dates fixées par le club. Vous voyez qui a payé, et la relance des retards part en un clic.' },
    { nom: 'Le planning', mots: ['planning', 'créneau', 'creneau', 'salle', 'horaire', 'entraîn', 'entrain', 'terrain', 'gymnase', 'emploi du temps'],
      dit: 'Créneaux, salles et coachs sur une même semaine. <b>Un conflit se voit avant d’être confirmé</b>, et le planning part aux familles quand vous le décidez.' },
    { nom: 'Les familles et WhatsApp', mots: ['mail', 'message', 'whatsapp', 'convoc', 'communi', 'parent', 'info', 'coach', 'match', 'prévenir', 'prevenir'],
      dit: 'Chaque équipe a <b>son groupe WhatsApp relié</b>, les convocations partent par équipe et les familles répondent présent ou absent, sans compte.' },
    { nom: 'La boutique', mots: ['boutique', 'maillot', 'vente', 'vendre', 'stock', 'équipement', 'equipement', 'stand'],
      dit: 'Maillots et équipements <b>vendus en ligne ou au stand</b>, avec le stock qui suit tout seul.' },
    { nom: 'Le site du club', mots: ['site', 'web', 'page', 'photo', 'internet', 'vitrine'],
      dit: 'Le site du club est inclus, à vos couleurs. <b>Il se modifie en cliquant dessus</b> et il est branché sur les inscriptions.' },
  ]
  const ECRANS = ['inscriptions', 'paiements', 'planning', 'whatsapp', 'boutique', 'site']
  const MOTS_TARIF = ['prix', 'coût', 'cout', 'coûte', 'tarif', 'combien', 'cher', 'abonnement', 'devis', 'formule']
  const MOTS_CONTACT = ['démo', 'demo', 'contact', 'appel', 'rappel', 'rendez', 'essayer', 'tester', 'parler', 'oui']
  const ROLES = ['Président ou présidente', 'Trésorier ou trésorière', 'Secrétaire', 'Coach ou encadrant', 'Autre']
  let etape = 'libre', contact = {}
  const echapper = (x) => x.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]))
  const descendre = () => { fil.scrollTop = fil.scrollHeight }
  const ouvrir = () => { if (!boite.classList.contains('ouverte')) { boite.classList.add('ouverte'); champ.placeholder = 'Écrivez votre message…' } }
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
  const relance = (phrase) => elle(phrase, { choix: [['Oui, être rappelé', commencerContact, true], ['Une autre question', () => elle('Je vous écoute. Posez-la ici, ou choisissez :', { choix: SUJETS.slice(0, 4).map((s, k) => [s.nom, () => parler(k)]) })]] })
  async function parler(i) {
    etape = 'libre'
    await elle(SUJETS[i].dit, { image: ECRANS[i] })
    relance('Le plus parlant, c’est de vous le montrer sur votre club, en vingt minutes. <b>On vous rappelle pour caler la démo ?</b>')
  }
  function tarif() { etape = 'libre'; relance('Le tarif dépend de votre club et de la formule : Mini, Pro ou Pro Max IA. <b>Pour vous le donner, on vous rappelle ?</b> Il me faut juste quelques informations.') }
  function commencerContact() { etape = 'nom'; elle('Avec plaisir. <b>Votre prénom et votre nom ?</b>'); champ.placeholder = 'Prénom et nom'; champ.focus({ preventScroll: true }) }
  function demanderClub() { etape = 'club'; elle(`Merci ${echapper(contact.prenom)}. <b>Le nom de votre club ou de votre association ?</b>`); champ.placeholder = 'Nom du club' }
  function demanderRole() {
    etape = 'role'; champ.placeholder = 'Votre rôle au club'
    elle(`Noté pour ${echapper(contact.club)}. <b>Quel est votre rôle au club ?</b>`, { choix: ROLES.map((r) => [r, () => { contact.role = r; demanderCoordonnees() }]) })
  }
  function demanderCoordonnees() { etape = 'coordonnees'; elle('Dernière chose : <b>un e-mail ou un numéro de téléphone</b> pour vous rappeler ?'); champ.placeholder = 'E-mail ou téléphone'; champ.focus({ preventScroll: true }) }
  function conclure() {
    etape = 'fini'; champ.placeholder = 'Ajouter un mot à votre demande ? (facultatif)'
    const m = ecrireDemande({ prenom: '', nom: contact.nom, club: contact.club, role: contact.role, coordonnees: contact.coordonnees })
    elle(`Merci ${echapper(contact.prenom)}. Votre demande pour <b>${echapper(contact.club)}</b> est prête : envoyez-la-nous d’un geste, et l’équipe OnCluby vous recontacte pour fixer la démo.<span class="envois-chat"><a class="bouton plein petit" href="${lienWhatsApp(m)}" target="_blank" rel="noopener">Envoyer par WhatsApp</a><a class="bouton clair petit" href="${lienEmail(m)}">Envoyer par e-mail</a></span>`)
  }
  function comprendre(texte) {
    const t = texte.toLowerCase()
    if (etape === 'nom') { contact.prenom = texte.trim().split(/\s+/)[0].slice(0, 40); contact.nom = texte.trim().slice(0, 80); demanderClub(); return }
    if (etape === 'club') { contact.club = texte.trim().slice(0, 80); demanderRole(); return }
    if (etape === 'role') { contact.role = texte.trim().slice(0, 60); demanderCoordonnees(); return }
    if (etape === 'coordonnees') {
      const ok = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(texte.trim()) || texte.replace(/[\s.+()-]/g, '').match(/^\d{9,13}$/)
      if (!ok) { elle('Je n’ai pas reconnu un e-mail ou un numéro. Vous pouvez réessayer ?'); return }
      contact.coordonnees = texte.trim().slice(0, 80); conclure(); return
    }
    if (etape === 'fini') { contact.message = texte.slice(0, 500); const m = ecrireDemande({ prenom: '', nom: contact.nom, club: contact.club, role: contact.role, coordonnees: contact.coordonnees, message: contact.message }); elle(`C’est ajouté à votre demande.<span class="envois-chat"><a class="bouton plein petit" href="${lienWhatsApp(m)}" target="_blank" rel="noopener">Envoyer par WhatsApp</a><a class="bouton clair petit" href="${lienEmail(m)}">Envoyer par e-mail</a></span>`); return }
    if (MOTS_TARIF.some((m) => t.includes(m))) { tarif(); return }
    if (MOTS_CONTACT.some((m) => t.includes(m))) { commencerContact(); return }
    const i = SUJETS.findIndex((s) => s.mots.some((m) => t.includes(m)))
    if (i !== -1) { parler(i); return }
    relance('Bonne question. OnCluby est <b>la plateforme en ligne qui gère l’administratif du club</b> : inscriptions, paiements, planning, familles et site. Le plus simple est d’en parler avec votre club en tête. <b>On vous rappelle ?</b>')
  }
  boite.addEventListener('submit', (e) => { e.preventDefault(); const texte = champ.value.trim(); if (!texte) return; champ.value = ''; ouvrir(); moi(texte); comprendre(texte) })
  $$('[data-question]', boite).forEach((q) => q.addEventListener('click', () => { ouvrir(); moi(q.dataset.question); comprendre(q.dataset.question) }))
  }
  $$('form.boite').forEach(demarrerChat)
})()
