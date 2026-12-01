#!/usr/bin/env python3
"""LE SITE V4 (accueil, fonctionnalités, formules, pour qui, ressources, articles, guides).

Depuis le 1er décembre 2026, ces pages françaises ne sont plus des pages Astro : elles
viennent du dossier v4/ (le site refait sur le modèle de linearity.io, DA de l'appli).

    python3 scripts/v4.py

  1. lance v4/build.py (en-tête, pied de page, icônes, mini-écrans) ;
  2. écrit chaque page dans public/ à son adresse d'avant (/tarifs pour les formules,
     /articles/<slug>, /guides/<slug>) : Astro les recopie telles quelles dans dist/ ;
  3. reprend l'en-tête SEO de chaque page dans v4/tetes.json (titre, description,
     canonical, hreflang, Open Graph, données structurées), relevé sur les pages Astro
     d'avant pour ne rien perdre côté moteurs ; la FAQ balisée est recalculée depuis la
     FAQ visible de la page v4, le fil d'Ariane est affiché sur les articles et guides ;
  4. recopie site.css (avec la police hébergée sur le site), site.js et les images
     dans public/v4/, en allégeant les images de plus de 120 Ko.

Les pages générées (public/index.html, public/articles/…) ne s'éditent pas à la main :
on modifie v4/src/, puis on relance ce script. Les pages espagnoles restent en Astro.
"""
import hashlib, html, io, json, pathlib, re, shutil, subprocess, sys
from PIL import Image

RACINE = pathlib.Path(__file__).resolve().parent.parent
V4 = RACINE / 'v4'
PUB = RACINE / 'public'
SITE = 'https://oncluby.com'
POIDS_MAX = 118_000

subprocess.run([sys.executable, 'build.py'], cwd=V4, check=True, stdout=subprocess.DEVNULL)

PAGES = {'index': 'index.html', 'fonctionnalites': 'fonctionnalites.html', 'formules': 'tarifs.html',
         'pour-qui': 'pour-qui.html', 'ressources': 'ressources.html'}
for f in sorted(V4.glob('article-*.html')):
    PAGES[f.stem] = f'articles/{f.stem[len("article-"):]}.html'
for f in sorted(V4.glob('guide-*.html')):
    PAGES[f.stem] = f'guides/{f.stem[len("guide-"):]}.html'


def adresse(sortie):
    """articles/x.html → /articles/x ; index.html → /"""
    s = sortie[:-5]
    return '/' if s == 'index' else '/' + s


ADRESSES = {f'{nom}.html': adresse(s) for nom, s in PAGES.items()}
TETES = json.loads((V4 / 'tetes.json').read_text(encoding='utf-8'))

# --- les fichiers statiques : images allégées, feuille de style et script
dest = PUB / 'v4'
if dest.exists():
    shutil.rmtree(dest)
(dest / 'img').mkdir(parents=True)
DIMS = {}
for img in sorted((V4 / 'img').iterdir()):
    if img.name.startswith('.'):
        continue
    cible = dest / 'img' / img.name
    if img.suffix.lower() in ('.jpg', '.jpeg', '.webp', '.png') and img.stat().st_size > POIDS_MAX:
        im = Image.open(img)
        im.load()
        largeur = im.width
        for qualite in (82, 76, 70, 64):
            for l in (largeur, 1600, 1400, 1200):
                if l > largeur:
                    continue
                essai = im if l == largeur else im.resize((l, round(im.height * l / largeur)), Image.LANCZOS)
                tampon = io.BytesIO()
                fmt = 'WEBP' if img.suffix.lower() == '.webp' else ('PNG' if img.suffix.lower() == '.png' else 'JPEG')
                if fmt == 'JPEG':
                    essai.convert('RGB').save(tampon, fmt, quality=qualite, optimize=True, progressive=True)
                elif fmt == 'WEBP':
                    essai.save(tampon, fmt, quality=qualite, method=6)
                else:
                    essai.save(tampon, fmt, optimize=True)
                if tampon.tell() <= POIDS_MAX:
                    break
            if tampon.tell() <= POIDS_MAX:
                break
        cible.write_bytes(tampon.getvalue())
    else:
        shutil.copyfile(img, cible)
    if img.suffix.lower() in ('.jpg', '.jpeg', '.webp', '.png'):
        with Image.open(img) as im:
            DIMS[img.name] = im.size

POLICE = ('@font-face{font-family:"Bricolage Grotesque";src:url("/polices/bricolage-grotesque-variable.woff2") format("woff2");'
          'font-weight:200 800;font-style:normal;font-display:swap}\n')
css = POLICE + (V4 / 'site.css').read_text(encoding='utf-8')
(dest / 'site.css').write_text(css, encoding='utf-8')
js = (V4 / 'site.js').read_text(encoding='utf-8').replace("'img/' +", "'/v4/img/' +").replace('src="img/', 'src="/v4/img/')
(dest / 'site.js').write_text(js, encoding='utf-8')
version = lambda s: hashlib.sha1(s.encode()).hexdigest()[:8]
V_CSS, V_JS = version(css), version(js)


def texte(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def faq_visible(t):
    """Les questions de la page (details > summary + réponse), pour la FAQ balisée."""
    out = []
    for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', t, re.S):
        q, r = texte(m.group(1)), texte(m.group(2))
        if q and r:
            out.append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}})
    return out


def lien(h):
    """Une adresse des sources v4 → l'adresse du site."""
    if h.startswith(SITE + '/') or h == SITE:
        return h[len(SITE):] or '/'
    base, _, ancre = h.partition('#')
    if base in ADRESSES:
        return ADRESSES[base] + ('#' + ancre if ancre else '')
    return h


for nom, sortie in PAGES.items():
    t = (V4 / f'{nom}.html').read_text(encoding='utf-8')
    tete = TETES[sortie]
    elements = tete['elements']
    es = next((re.search(r'href="([^"]+)"', e).group(1) for e in elements if 'hreflang="es"' in e), SITE + '/es')
    es = es[len(SITE):] if es.startswith(SITE) else es

    # données structurées : celles d'avant, sans la FAQ d'avant (recalculée) ni le fil sur une page de niveau 1
    niveau2 = '/' in sortie
    graphe = [n for n in tete['graphe'] if n.get('@type') != 'FAQPage' and (niveau2 or n.get('@type') != 'BreadcrumbList')]
    faq = faq_visible(t)
    if faq:
        graphe.append({'@type': 'FAQPage', 'mainEntity': faq})
    ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graphe}, ensure_ascii=False).replace('</', '<\\/') + '</script>'

    # l'en-tête : polices de Google retirées, titre et description d'avant, tout l'en-tête SEO
    t = re.sub(r'<link rel="preconnect"[^>]*>', '', t)
    t = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>', '', t)
    t = re.sub(r'<title>.*?</title>\s*', '', t, flags=re.S)
    t = re.sub(r'<meta name="description"[^>]*>\s*', '', t)
    t = t.replace('<link rel="stylesheet" href="site.css">',
                  f'<link rel="preload" href="/polices/bricolage-grotesque-variable.woff2" as="font" type="font/woff2" crossorigin>\n'
                  f'<link rel="stylesheet" href="/v4/site.css?v={V_CSS}">')
    t = re.sub(r'(<meta name="viewport"[^>]*>)', lambda m: m.group(1) + '\n' + '\n'.join(elements) + '\n' + ld, t, count=1)
    t = t.replace('<script src="site.js"></script>', f'<script src="/v4/site.js?v={V_JS}"></script>')

    # fil d'Ariane visible sur les articles et les guides (celui des données structurées)
    if niveau2:
        fil = next(n for n in graphe if n.get('@type') == 'BreadcrumbList')['itemListElement']
        morceaux = []
        for i, x in enumerate(fil):
            if i < len(fil) - 1:
                morceaux.append(f'<a href="{html.escape(lien(x["item"]))}">{html.escape(x["name"])}</a><span aria-hidden="true">›</span>')
            else:
                morceaux.append(f'<span aria-current="page">{html.escape(x["name"])}</span>')
        nav = '<nav class="fil" aria-label="Fil d’Ariane">' + ''.join(morceaux) + '</nav>'
        t, n = re.subn(r'<a class="retour" href="[^"]*">[^<]*</a>', nav, t, count=1)
        assert n == 1, sortie
        # le texte rédigé, que scripts/ressemblance.py compare d'une page à l'autre
        t, n = re.subn(r'<article class="article">', '<article class="article" data-contenu>', t, count=1)
        assert n == 1, sortie

    # liens : adresses propres, « Demander une démo » mène à /demo (la fenêtre s'ouvre par-dessus avec JS)
    tete_html, corps = t.split('</head>', 1)
    corps = re.sub(r'<a ([^>]*?)href="[^"]*"([^>]*\bdata-contact\b[^>]*)>', r'<a \1href="/demo"\2>', corps)
    corps = re.sub(r'href="([^"]+)"', lambda m: f'href="{lien(m.group(1))}"', corps)
    t = tete_html + '</head>' + corps
    t = t.replace('{{ES}}', es)

    # images : chemin absolu, dimensions toujours posées
    def image(m):
        balise = m.group(0)
        balise = re.sub(r'src="img/', 'src="/v4/img/', balise)
        src = re.search(r'src="/v4/img/([^"]+)"', balise)
        if src and src.group(1) in DIMS and not re.search(r'\bwidth=', balise):
            w, h = DIMS[src.group(1)]
            balise = balise.replace('<img ', f'<img width="{w}" height="{h}" ', 1)
        if 'alt=' not in balise:
            balise = balise.replace('<img ', '<img alt="" ', 1)
        return balise
    t = re.sub(r'<img [^>]*>', image, t)
    t = t.replace("url(img/", "url(/v4/img/").replace("url('img/", "url('/v4/img/").replace('url("img/', 'url("/v4/img/')

    out = PUB / sortie
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(t, encoding='utf-8')

print(f'v4 : {len(PAGES)} pages écrites dans public/')
