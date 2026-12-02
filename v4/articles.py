# Les articles et les guides du site actuel (dépôt easyclub, fichiers MDX), mis en page avec les composants du site v4.
# On garde le texte tel quel, en écrivant « OnCluby » au lieu d'« OnClub ». Les composants d'estimation d'heures sont laissés de côté.
import pathlib, re, html, json, sys
# En espagnol (--es) : les mêmes pages depuis src/content/es, écrites dans v4/src-es.
ES = '--es' in sys.argv
SRC = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'content'
OUT = pathlib.Path(__file__).resolve().parent / ('src-es' if ES else 'src')
if ES: SRC = SRC / 'es'; OUT.mkdir(exist_ok=True)
MOTS = {
    'fr': {'lecture': 'min de lecture', 'guide': 'Guide pratique', 'article': 'Article', 'retenir': 'À retenir', 'faq': 'Questions fréquentes', 'guides': 'Les guides', 'articles': 'Les articles',
           'question': 'Une question sur votre club ?', 'montre': 'On vous montre OnCluby avec vos activités et vos tarifs.', 'demo': 'Demander une démo', 'lire': 'À lire aussi'},
    'es': {'lecture': 'min de lectura', 'guide': 'Guía práctica', 'article': 'Artículo', 'retenir': 'Lo esencial', 'faq': 'Preguntas frecuentes', 'guides': 'Las guías', 'articles': 'Los artículos',
           'question': '¿Una pregunta sobre tu club?', 'montre': 'Te enseñamos OnCluby con tus actividades y tus precios.', 'demo': 'Solicitar una demo', 'lire': 'Para seguir leyendo'},
}['es' if ES else 'fr']
PHOTOS = {'relancer-sans-se-facher': 'vie-telephone.jpg', 'convocations-du-week-end': 'vie-coach-filles.jpg', 'dossier-complet-avant-la-rentree': 'vie-classeurs.jpg',
          'du-papier-au-telephone': 'vie-inscription.jpg', 'garder-ses-benevoles': 'vie-benevole.jpg', 'cotisation-en-plusieurs-fois': 'vie-famille.jpg',
          'forum-des-associations': 'vie-parents.jpg', 'vendre-les-maillots-du-club': 'b-maillot-1.jpg', 'une-association-qui-respire': 'vie-tope.jpg',
          'soirees-du-tresorier': 'vie-tresorier.jpg'}
if ES: PHOTOS['garder-ses-benevoles'] = 'vie-benevole-es.jpg'  # sans le mot français sur la veste
LIENS_FONC = {'inscription-en-ligne': 'inscrire', 'pieces-justificatives': 'inscrire', 'seances-essai': 'inscrire', 'reinscriptions': 'inscrire', 'liste-attente': 'inscrire',
              'paiement-en-ligne': 'encaisser', 'relance-un-clic': 'encaisser', 'aides-deduites': 'encaisser', 'saison-suivante': 'organiser', 'espace-encadrant': 'organiser',
              'convocations': 'organiser', 'compo-du-match': 'organiser', 'messages-familles': 'communiquer', 'site-association': 'communiquer', 'assistant-cluby': 'communiquer',
              'boutique-en-ligne': 'vendre', 'vente-au-comptoir': 'vendre', 'evenements-stages': 'vendre', 'suivi-des-paiements': 'piloter', 'exports-comptables': 'piloter',
              'liste-des-licences': 'piloter', 'reprise-des-fichiers': 'piloter', 'formulaire-sur-mesure': 'inscrire'}

def marque(t): return re.sub(r'\bOnClub\b', 'OnCluby', t)
def guillemets(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == '"': return v[1:-1].replace('\\"', '"')
    return v

def entete(texte):
    """Lecture simple de l'en-tête YAML des fichiers (chaînes, listes, faq)."""
    d, cle, liste, faq = {}, None, None, None
    for ligne in texte.splitlines():
        if not ligne.strip(): continue
        m = re.match(r'^([A-Za-z]+):\s*(.*)$', ligne)
        if m and not ligne.startswith(' '):
            cle, val = m.group(1), m.group(2)
            if val.startswith('[') and val.endswith(']'): d[cle] = [x.strip() for x in val[1:-1].split(',') if x.strip()]
            elif val == '': d[cle] = []
            else: d[cle] = guillemets(val)
            continue
        m = re.match(r'^\s+-\s+question:\s*(.*)$', ligne)
        if m: d.setdefault(cle, []).append({'question': guillemets(m.group(1))}); continue
        m = re.match(r'^\s+reponse:\s*(.*)$', ligne)
        if m and d.get(cle): d[cle][-1]['reponse'] = guillemets(m.group(1)); continue
        m = re.match(r'^\s+-\s+(.*)$', ligne)
        if m and isinstance(d.get(cle), list): d[cle].append(guillemets(m.group(1))); continue
        m = re.match(r'^\s+([A-Za-z]+):\s*(.*)$', ligne)
        if m and isinstance(d.get(cle), list) and not d[cle]: d[cle] = {}
        if m and isinstance(d.get(cle), dict): d[cle][m.group(1)] = guillemets(m.group(2))
    return d

def enligne(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)', r'<em>\1</em>', t)
    def lien(m):
        texte, url = m.group(1), m.group(2)
        f = re.match(r'^/fonctionnalites/([a-z-]+)', url)
        if f: url = 'fonctionnalites.html#' + LIENS_FONC.get(f.group(1), 'inscrire')
        elif re.match(r'^/articles/([a-z-]+)', url): url = 'article-' + url.split('/')[2] + '.html'
        elif re.match(r'^/guides/([a-z-]+)', url): url = 'guide-' + url.split('/')[2] + '.html'
        elif url.startswith('/tarifs'): url = 'formules.html'
        elif url.startswith('/'): url = 'https://oncluby.com' + ('/es' if ES else '') + url
        return f'<a class="lien" href="{url}">{texte}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lien, t)

def corps(md):
    md = marque(md)
    # Composants retirés (estimations d'heures, mini-écrans de l'ancien site)
    md = re.sub(r'<(MiniEcran|BarreTache|BlocTemps)\b.*?/>', '', md, flags=re.S)
    md = re.sub(r'<Repli titre="([^"]*)">', lambda m: f'\n@@REPLI {m.group(1)}\n', md)
    md = md.replace('</Repli>', '\n@@/REPLI\n')
    md = re.sub(r'<Encadre[^>]*?(?:titre="([^"]*)")?[^>]*>', lambda m: f'\n@@ENCADRE {m.group(1) or ""}\n', md)
    md = md.replace('</Encadre>', '\n@@/ENCADRE\n')
    out, bloc, liste, table = [], [], None, []
    def vider():
        nonlocal bloc, liste, table
        if bloc: out.append('<p>' + enligne(' '.join(bloc)) + '</p>'); bloc = []
        if liste: out.append(f'<{liste[0]}>' + ''.join(f'<li>{enligne(x)}</li>' for x in liste[1]) + f'</{liste[0]}>'); liste = None
        if table:
            lignes = [[c.strip() for c in l.strip().strip('|').split('|')] for l in table if not re.match(r'^\|?\s*:?-', l.strip())]
            if lignes:
                th = ''.join(f'<th scope="col">{enligne(c)}</th>' for c in lignes[0]); tr = ''.join('<tr>' + ''.join(f'<td>{enligne(c)}</td>' for c in r) + '</tr>' for r in lignes[1:])
                out.append(f'<div class="tableau-art"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            table = []
    for l in md.splitlines():
        s = l.strip()
        if s.startswith('@@REPLI'): vider(); out.append(f'<details class="repli"><summary>{html.escape(s[8:])}</summary><div>'); continue
        if s == '@@/REPLI': vider(); out.append('</div></details>'); continue
        if s.startswith('@@ENCADRE'): vider(); titre = s[10:].strip(); out.append('<aside class="encadre">' + (f'<b>{html.escape(titre)}</b>' if titre else '')); continue
        if s == '@@/ENCADRE': vider(); out.append('</aside>'); continue
        if s.startswith('import ') or s.startswith('export '): continue
        if not s: vider(); continue
        if s.startswith('|'): table.append(s); continue
        m = re.match(r'^(#{2,4})\s+(.*)$', s)
        if m: vider(); n = len(m.group(1)); out.append(f'<h{n}>{enligne(m.group(2))}</h{n}>'); continue
        m = re.match(r'^[-*]\s+(.*)$', s)
        if m:
            if bloc: vider()
            if not liste or liste[0] != 'ul': vider(); liste = ['ul', []]
            liste[1].append(m.group(1)); continue
        m = re.match(r'^\d+[.)]\s+(.*)$', s)
        if m:
            if bloc: vider()
            if not liste or liste[0] != 'ol': vider(); liste = ['ol', []]
            liste[1].append(m.group(1)); continue
        if s.startswith('<'): continue
        bloc.append(s)
    vider()
    return '\n'.join(out)

def titre_deux_tons(t):
    for sep in ([': ', ', ', ' sin ', ' para '] if ES else [' : ', ', ', ' sans ', ' pour ']):
        if sep in t:
            a, b = t.split(sep, 1); lien = sep if sep.strip() in ('sans', 'pour', 'sin', 'para') else sep.rstrip()
            return f'{html.escape(a)}{html.escape(lien)} <span class="second">{html.escape(b)}</span>'
    return html.escape(t)

def page(genre, slug, d, contenu, tous):
    titre = marque(d.get('titre') or d.get('nom') or slug)
    chapo = marque(d.get('chapo') or d.get('description') or '')
    photo = PHOTOS.get(slug)
    meta = ' · '.join(x for x in [d.get('rubrique', ''), f"{d['lecture']} {MOTS['lecture']}" if d.get('lecture') else '', MOTS['guide'] if genre == 'guide' else MOTS['article']] if x)
    retenir = d.get('aRetenir') or []
    bloc_retenir = ('<aside class="a-retenir apparait"><b>' + MOTS['retenir'] + '</b><ul class="coches">' + ''.join(f'<li>{html.escape(marque(x))}</li>' for x in retenir) + '</ul></aside>') if retenir else ''
    faq = d.get('faq') or []
    bloc_faq = ('<section class="faq-art" aria-labelledby="titre-faq"><h2 id="titre-faq">' + MOTS['faq'] + '</h2>' + ''.join(f'<details><summary>{html.escape(marque(q["question"]))}</summary><p>{html.escape(marque(q.get("reponse", "")))}</p></details>' for q in faq) + '</section>') if faq else ''
    lies = [s for s in (d.get('articles') or []) if s in tous][:3]
    if len(lies) < 3: lies += [s for s in tous if s != slug and s not in lies and tous[s][0] == genre][:3 - len(lies)]
    cartes = ''.join(f'<a class="carte-art" href="{tous[s][0]}-{s}.html"><span class="photo"><img src="img/{PHOTOS.get(s, "vie-classeurs.jpg")}" alt=""></span><h3>{html.escape(marque(tous[s][1]))}</h3></a>' for s in lies)
    couverture = f'<div class="couverture-art"><img src="img/{photo}" alt=""></div>' if photo else ''
    return f'''<!doctype html>
<html lang="{'es' if ES else 'fr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(titre)} · OnCluby</title>
<meta name="description" content="{html.escape(marque(d.get('description', chapo)))}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600;12..96,700;12..96,800&display=swap">
<link rel="stylesheet" href="site.css">
</head>
<body>
{{{{ENTETE}}}}
<main id="haut">
  <article class="article">
    <header class="tete-art cadre">
      <a class="retour" href="ressources.html#{'guides' if genre == 'guide' else 'articles'}">← {MOTS['guides'] if genre == 'guide' else MOTS['articles']}</a>
      <h1>{titre_deux_tons(titre)}</h1>
      <p class="chapeau">{html.escape(chapo)}</p>
      <p class="meta-art">{html.escape(meta)}</p>
      {couverture}
    </header>
    <div class="cadre grille-art">
      <div class="texte-art">
        {bloc_retenir}
        {contenu}
        {bloc_faq}
      </div>
      <aside class="cote-art"><div class="carte-cta"><img src="img/cluby.png" alt=""><b>{MOTS["question"]}</b><p>{MOTS["montre"]}</p><a class="bouton plein petit" href="index.html#haut" data-contact>{MOTS["demo"]}</a></div></aside>
    </div>
  </article>
  <section aria-labelledby="titre-lies" style="padding-top:0">
    <div class="cadre"><div class="outils-tete"><h2 id="titre-lies">{MOTS["lire"]}</h2></div><div class="articles-g">{cartes}</div></div>
  </section>
</main>
{{{{PIED}}}}
</body>
</html>
'''

tous = {}
fichiers = []
for genre, dossier in [('article', 'articles'), ('guide', 'guides')]:
    for f in sorted((SRC / dossier).glob('*.mdx')):
        brut = f.read_text(encoding='utf-8')
        m = re.match(r'^---\n(.*?)\n---\n(.*)$', brut, re.S)
        d = entete(m.group(1)); tous[f.stem] = (genre, d.get('titre') or d.get('nom') or f.stem)
        fichiers.append((genre, f.stem, d, m.group(2)))
for genre, slug, d, md in fichiers:
    (OUT / f'{genre}-{slug}.html').write_text(page(genre, slug, d, corps(md), tous), encoding='utf-8')
print(len(fichiers), 'pages')
