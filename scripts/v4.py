#!/usr/bin/env python3
"""LE SITE V4 (accueil, fonctionnalités, formules, pour qui, ressources, articles, guides), français et espagnol.

Depuis le 1er décembre 2026, ces pages ne sont plus des pages Astro : elles viennent du dossier v4/ (le site refait sur le modèle de linearity.io, DA de l'appli).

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
on modifie v4/src/, puis on relance ce script. Les pages espagnoles (public/es.html, public/es/…)
sont fabriquées depuis les mêmes sources : leurs phrases sont dans v4/textes_es.py (v4/es.py), leurs
articles et guides viennent de src/content/es (v4/articles.py --es).
"""
import hashlib, html, io, json, pathlib, re, shutil, subprocess, sys
from PIL import Image

RACINE = pathlib.Path(__file__).resolve().parent.parent
V4 = RACINE / 'v4'
PUB = RACINE / 'public'
SITE = 'https://oncluby.com'
POIDS_MAX = 118_000

# le français (build.py), puis l'espagnol : sources fabriquées par es.py et articles.py --es
for commande in (['build.py'], ['es.py'], ['articles.py', '--es'], ['build.py', 'es']):
    subprocess.run([sys.executable, *commande], cwd=V4, check=True, stdout=subprocess.DEVNULL)


def pages(dossier, prefixe):
    """Les pages d'une langue : nom de la source → fichier de public/."""
    out = {'index': 'index.html' if not prefixe else 'es.html', 'fonctionnalites': f'{prefixe}fonctionnalites.html', 'formules': f'{prefixe}tarifs.html',
           'pour-qui': f'{prefixe}pour-qui.html', 'ressources': f'{prefixe}ressources.html'}
    for f in sorted(dossier.glob('article-*.html')):
        out[f.stem] = f'{prefixe}articles/{f.stem[len("article-"):]}.html'
    for f in sorted(dossier.glob('guide-*.html')):
        out[f.stem] = f'{prefixe}guides/{f.stem[len("guide-"):]}.html'
    return out


def adresse(sortie):
    """articles/x.html → /articles/x ; index.html → /"""
    s = sortie[:-5]
    return '/' if s == 'index' else '/' + s


LANGUES = {'fr': (V4, pages(V4, '')), 'es': (V4 / 'es', pages(V4 / 'es', 'es/'))}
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
JS = {}
for langue, fichier in (('fr', 'site.js'), ('es', 'site-es.js')):
    js = (V4 / fichier).read_text(encoding='utf-8').replace("'img/' +", "'/v4/img/' +").replace('src="img/', 'src="/v4/img/')
    (dest / fichier).write_text(js, encoding='utf-8')
    JS[langue] = (fichier, js)
version = lambda s: hashlib.sha1(s.encode()).hexdigest()[:8]
V_CSS = version(css)
V_MESURE = version((PUB / 'js' / 'mesure.js').read_text(encoding='utf-8'))
V_AIDE = version((PUB / 'js' / 'aide.js').read_text(encoding='utf-8'))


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


def lien(h, ADRESSES):
    """Une adresse des sources v4 → l'adresse du site."""
    if h.startswith(SITE + '/') or h == SITE:
        return h[len(SITE):] or '/'
    base, _, ancre = h.partition('#')
    if base in ADRESSES:
        return ADRESSES[base] + ('#' + ancre if ancre else '')
    return h


for langue, (dossier, PAGES) in LANGUES.items():
    ADRESSES = {f'{nom}.html': adresse(s) for nom, s in PAGES.items()}
    demo = '/demo' if langue == 'fr' else '/es/demo'
    for nom, sortie in PAGES.items():
        t = (dossier / f'{nom}.html').read_text(encoding='utf-8')
        tete = TETES[sortie]
        elements = tete['elements']
        # l'autre langue : la même page, d'après les hreflang
        autre = 'es' if langue == 'fr' else 'fr'
        jumelle = next((re.search(r'href="([^"]+)"', e).group(1) for e in elements if f'hreflang="{autre}"' in e), SITE + ('/es' if langue == 'fr' else '/'))
        jumelle = jumelle[len(SITE):] if jumelle.startswith(SITE) else jumelle

        # données structurées : celles d'avant, sans la FAQ d'avant (recalculée) ni le fil sur une page de niveau 1
        niveau2 = '/' in sortie.removeprefix('es/')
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
        t = t.replace('<script src="site.js"></script>', f'<script src="/v4/{JS[langue][0]}?v={version(JS[langue][1])}"></script>\n<script src="/js/mesure.js?v={V_MESURE}" defer></script>\n<script src="/js/aide.js?v={V_AIDE}" defer></script>')

        # fil d'Ariane visible sur les articles et les guides (celui des données structurées)
        if niveau2:
            fil = next(n for n in graphe if n.get('@type') == 'BreadcrumbList')['itemListElement']
            morceaux = []
            for i, x in enumerate(fil):
                if i < len(fil) - 1:
                    morceaux.append(f'<a href="{html.escape(lien(x["item"], ADRESSES))}">{html.escape(x["name"])}</a><span aria-hidden="true">›</span>')
                else:
                    morceaux.append(f'<span aria-current="page">{html.escape(x["name"])}</span>')
            nav = '<nav class="fil" aria-label="' + ('Ruta de navegación' if langue == 'es' else 'Fil d’Ariane') + '">' + ''.join(morceaux) + '</nav>'
            t, n = re.subn(r'<a class="retour" href="[^"]*">[^<]*</a>', nav, t, count=1)
            assert n == 1, sortie
            # le texte rédigé, que scripts/ressemblance.py compare d'une page à l'autre
            t, n = re.subn(r'<article class="article">', '<article class="article" data-contenu>', t, count=1)
            assert n == 1, sortie

        # liens : adresses propres, « Demander une démo » mène à /demo (le parcours en trois étapes)
        tete_html, corps = t.split('</head>', 1)
        corps = re.sub(r'<a ([^>]*?)href="[^"]*"([^>]*\bdata-contact\b[^>]*)>', r'<a \1href="' + demo + r'"\2>', corps)
        corps = re.sub(r'href="([^"]+)"', lambda m: f'href="{lien(m.group(1), ADRESSES)}"', corps)
        t = tete_html + '</head>' + corps
        t = t.replace('{{ES}}', jumelle)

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

print(f'v4 : {sum(len(p) for _, p in LANGUES.values())} pages écrites dans public/ (français et espagnol)')
