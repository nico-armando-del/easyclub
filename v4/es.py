#!/usr/bin/env python3
"""LE SITE V4 EN ESPAGNOL : les mêmes pages que le français, traduites phrase par phrase.

Les sources espagnoles (v4/src-es/) sont fabriquées depuis les sources françaises (v4/src/) :
la mise en page reste donc identique d'une langue à l'autre. Les phrases viennent de
v4/textes_es.py. Une phrase française sans traduction arrête le script : on ne publie
jamais une page espagnole avec un morceau de français.

    python3 v4/es.py             (lancé par scripts/v4.py)
    python3 v4/es.py --manque    (liste les phrases à traduire)
"""
import pathlib, re, sys, unicodedata
ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import textes_es as T  # noqa: E402

FR, ES = ICI / 'src', ICI / 'src-es'
PAGES = ['_entete', '_pied', 'index', 'fonctionnalites', 'formules', 'pour-qui', 'ressources']
MORCEAU = re.compile(r'(<!--.*?-->|<style.*?</style>|<script.*?</script>|<[^>]+>|\{\{[^}]+\}\})', re.S)
ATTRS = re.compile(r'\b(aria-label|alt|placeholder|data-question|data-court|content)="([^"]*)"')
LETTRE = re.compile(r'[A-Za-zÀ-ÿ]')
manque = []


def phrase(s, ou):
    brut = s.strip()
    if not brut or not LETTRE.search(brut):
        return s
    cle = re.sub(r'\s+', ' ', brut)
    d = T.PAR_FICHIER.get(ou, {})
    if cle in d:
        t = d[cle]
    elif cle in T.TEXTES:
        t = T.TEXTES[cle]
    elif cle in T.IDENTIQUES:
        t = cle
    else:
        manque.append((ou, cle))
        t = cle
    g, dr = s[:len(s) - len(s.lstrip())], s[len(s.rstrip()):]
    return g + t + dr


def traduire(t, ou):
    if ou == 'pour-qui':  # le catalogue vient des pages espagnoles, pas d'une traduction
        t, n = re.subn(r'<div class="az apparait">.*?</ul></div></div>', '{{AZ}}', t, flags=re.S)
        assert n == 1
    for a, b in T.STRUCTURE.get(ou, []):
        if t.count(a) != 1:
            raise SystemExit(f'es.py : {ou} a changé, « {a[:70]} » trouvé {t.count(a)} fois')
        t = t.replace(a, b)
    out = []
    for m in MORCEAU.split(t):
        if not m:
            continue
        if m.startswith('<!--') or m.startswith('{{') or m.startswith('<script') or m.startswith('<style'):
            out.append(m)
        elif m.startswith('<'):
            if 'data-fr=' not in m:
                m = ATTRS.sub(lambda x: x.group(0) if x.group(1) == 'content' and not LETTRE.search(x.group(2).replace('width=device-width,initial-scale=1,viewport-fit=cover', ''))
                              else f'{x.group(1)}="{phrase(x.group(2), ou)}"', m)
            m = m.replace('<html lang="fr">', '<html lang="es">').replace(' data-fr="1"', '')
            out.append(m)
        else:
            out.append(phrase(m, ou))
    return re.sub(r'\{\{BRUT:([^}]*)\}\}', r'\1', ''.join(out)).replace('{{AZ}}', '<div class="az apparait">' + liste_az() + '</div>')


def liste_az():
    """Les sports de A à Z, depuis src/content/es/sports (nom espagnol, lien vers la page du sport)."""
    plat = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    noms = []
    for f in (ICI.parent / 'src/content/es/sports').glob('*.mdx'):
        m = re.search(r'^nom:\s*"?(.*?)"?\s*$', f.read_text(encoding='utf-8'), re.M)
        noms.append((m.group(1), f.stem))
    out, lettre = [], ''
    for nom, slug in sorted(noms, key=lambda x: plat(x[0]).lower()):
        l = plat(nom)[0].upper()
        if l != lettre:
            out.append(('</ul></div>' if lettre else '') + f'<div class="lettre"><h3>{l}</h3><ul>')
            lettre = l
        out.append(f'<li><a href="https://oncluby.com/es/sport/{slug}">{nom}</a></li>')
    return ''.join(out) + '</ul></div>'


def main():
    (ES / 'mini').mkdir(parents=True, exist_ok=True)
    sorties = {}
    for p in PAGES:
        sorties[ES / f'{p}.html'] = traduire((FR / f'{p}.html').read_text(encoding='utf-8'), p)
    for f in sorted((FR / 'mini').glob('*.html')):
        sorties[ES / 'mini' / f.name] = traduire(f.read_text(encoding='utf-8'), 'mini/' + f.stem)
    js = (ICI / 'site.js').read_text(encoding='utf-8')
    for regle in T.JS:
        if len(regle) == 3:  # un bloc entier, de son début à la ligne qui le suit
            d = js.find(regle[0]); f = js.find(regle[1], d)
            if d < 0 or f < 0:
                manque.append(('site.js', regle[0])); continue
            js = js[:d] + regle[2] + js[f + len(regle[1]):]
        elif regle[0] not in js:
            manque.append(('site.js', regle[0]))
        else:
            js = js.replace(*regle)
    reste = re.findall(r"'[^'\n]*[àâçêëîïôùûœ’][^'\n]*'", re.sub(r'/\*.*?\*/|//.*', '', js, flags=re.S))
    manque.extend(('site.js', x) for x in reste)
    if '--manque' in sys.argv:
        vus = set()
        for ou, c in manque:
            if c not in vus:
                vus.add(c); print(f'{ou}\t{c}')
        return
    if manque:
        raise SystemExit('es.py : phrases sans traduction (v4/textes_es.py) :\n' + '\n'.join(f'  {o} : {c}' for o, c in manque))
    for f, t in sorties.items():
        f.write_text(t, encoding='utf-8')
    (ICI / 'site-es.js').write_text(js, encoding='utf-8')


main()
