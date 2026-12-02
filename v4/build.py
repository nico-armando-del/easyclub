# Assemble les pages du site v4 : en-tête, pied de page et icônes communs.
import re, pathlib, sys
# python3 build.py       : le français (src/, pages écrites ici)
# python3 build.py es    : l'espagnol (src-es/ fabriqué par es.py, pages écrites dans es/)
ES = 'es' in sys.argv[1:]
ICO = {
 'foot':'<circle cx="12" cy="12" r="9"/><path d="M12 7l3.5 2.5-1.3 4h-4.4l-1.3-4z"/><path d="M12 3v4M15.5 9.5l4.6-1.5M14.2 13.5l2.8 4M9.8 13.5l-2.8 4M8.5 9.5L3.9 8"/>',
 'volley':'<circle cx="12" cy="12" r="9"/><path d="M12 3c-1 4 0 7 4 9.5M21 12c-4-.5-7 1-8.5 5M5 18.5c2.5-3 3-6.5 1.5-10.5"/>',
 'judo':'<path d="M4 9h16v3H4z"/><path d="M10 12l-3 8M14 12l3 8"/><rect x="10" y="7.5" width="4" height="6" rx="1"/>',
 'danse':'<circle cx="13" cy="4.5" r="2"/><path d="M13 7l-1.5 6 3.5 3 1 5M11.5 13l-4 4M13 9l4-2.5M12.5 9.5L8 8"/>',
 'basket':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3v18M5.6 5.6c3 2.5 3 10.3 0 12.8M18.4 5.6c-3 2.5-3 10.3 0 12.8"/>',
 'musique':'<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 'hand':'<circle cx="12" cy="12" r="9"/><path d="M7 5.5c2 3 2 10 0 13M17 5.5c-2 3-2 10 0 13M3.5 10h17M3.5 14h17"/>',
 'tennis':'<ellipse cx="10" cy="9" rx="6" ry="6.5" transform="rotate(-45 10 9)"/><path d="M14.2 13.4L20 19.5M6 6l8 8M9 3.5l-5 5"/>',
 'theatre':'<path d="M4 4h10v6a5 5 0 0 1-10 0z"/><path d="M7 8h.01M11 8h.01M7.5 12a2.5 2.5 0 0 0 3 0"/><path d="M14 9h6v5a5 5 0 0 1-8.5 3.5"/><path d="M16.5 15a2.5 2.5 0 0 1 2 0"/>',
 'natation':'<path d="M3 17c1.5 1.3 3 1.3 4.5 0s3-1.3 4.5 0 3 1.3 4.5 0 3-1.3 4.5 0"/><path d="M3 21c1.5 1.3 3 1.3 4.5 0s3-1.3 4.5 0 3 1.3 4.5 0 3-1.3 4.5 0"/><circle cx="16" cy="6" r="2"/><path d="M5 13l5-5 4 3"/>',
 'chorale':'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6"/>',
 'rugby':'<ellipse cx="12" cy="12" rx="10" ry="6" transform="rotate(-35 12 12)"/><path d="M8.5 15.5l7-7M10 12l2 2M12 10l2 2"/>',
 'escalade':'<path d="M3 20l6.5-12 4 6 2.5-3.5L21 20z"/><path d="M9.5 8l1.5 2.5"/>',
 'gym':'<path d="M7 3v8M17 3v8"/><circle cx="7" cy="15" r="3.5"/><circle cx="17" cy="15" r="3.5"/>',
 'inscrire':'<path d="M9 4h6v3H9zM7 5H5v15h14V5h-2"/><path d="M9 12h6M9 16h4"/>',
 'encaisser':'<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
 'organiser':'<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'communiquer':'<path d="M4 5h16v11H8l-4 4z"/>',
 'vendre':'<path d="M6 7h12l-1 13H7z"/><path d="M9 7a3 3 0 0 1 6 0"/>',
 'piloter':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'site':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
 'cluby':'<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
 'equipe':'<circle cx="9" cy="8" r="3.5"/><path d="M3 20c.8-3.4 3.2-5 6-5s5.2 1.6 6 5M16 4.5a3.5 3.5 0 0 1 0 7M21 20c-.5-2.4-1.8-3.9-3.6-4.6"/>',
 'coach':'<circle cx="12" cy="7" r="3.5"/><path d="M5 21c1-4 3.8-6 7-6s6 2 7 6"/><path d="M12 11v4"/>',
 'tresor':'<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.6-1-1.7-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3.1-1.6M12 6v2M12 16v2"/>',
 'parent':'<circle cx="8" cy="7" r="3"/><circle cx="17" cy="10" r="2.2"/><path d="M3 20c.6-3.4 2.6-5 5-5s4.4 1.6 5 5M14 20c.3-2.2 1.4-3.6 3-3.6s2.7 1.4 3 3.6"/>',
 'fichier':'<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 'reglage':'<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 'attente':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'essai':'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 'reinscrire':'<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 'aide':'<path d="M20 12v8H4v-8M2 7h20v5H2zM12 22V7M12 7H8a2.5 2.5 0 1 1 0-5c3 0 4 5 4 5zM12 7h4a2.5 2.5 0 1 0 0-5c-3 0-4 5-4 5z"/>',
 'compo':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M12 4v16M3 12h4M17 12h4"/><circle cx="12" cy="12" r="2.5"/>',
 'export':'<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
 'licence':'<rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="9" cy="12" r="2.5"/><path d="M14 10h4M14 14h3"/>',
 'reprise':'<path d="M4 4h7v7H4zM13 13h7v7h-7z"/><path d="M15 4h5v5M9 20H4v-5"/>',
 'stripe':'<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
 'bouclier':'<path d="M12 3 4 6v6c0 4.4 3.4 8 8 9 4.6-1 8-4.6 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'langue':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
 'clic':'<path d="M9 9l11 4-5 2-2 5z"/><path d="M5 3v2M3 5h2M9 3l-1 2"/>',
 'maison':'<path d="M4 10l8-6 8 6v10H4z"/>',
 'fleche':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'haut':'<path d="M12 19V5M5 12l7-7 7 7"/>',
 'plus':'<path d="M12 5v14M5 12h14"/>',
 'coche':'<path d="M5 12.5l4.5 4.5L19 7"/>',
 'gauche':'<path d="M15 6l-6 6 6 6"/>','droite':'<path d="M9 6l6 6-6 6"/>',
 'chevron':'<path d="M6 9l6 6 6-6"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
 'etincelle':'<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
 'carte':'<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18"/>',
 'musique':'<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
}
def ico(n, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[n]}</svg>'
FONCS = [
 ('Inscrire', [('Inscription en ligne',1),('Formulaire d’inscription sur mesure',1),('Séances d’essai',1),('Pièces justificatives',1),('Réinscriptions',1),('Liste d’attente',2),('Pièces lues par l’IA',3)]),
 ('Encaisser', [('Paiement en ligne',1),('Relance d’un clic',1),('Aides déduites',1),('Bon ou mauvais payeur',3)]),
 ('Organiser', [('Cours et horaires',1),('Saison suivante',1),('Planning des coachs, salles et terrains',2),('Espace coach',2),('Effectifs',2),('Convocations et compo du match',2),('Événements et stages',2)]),
 ('Communiquer', [('Messages aux familles, e-mail et WhatsApp',1),('Site du club, à vos couleurs',2),('Site modifiable, avec Cluby',3),('Assistant Cluby',3)]),
 ('Vendre', [('Boutique en ligne',3),('Vente au comptoir',3)]),
 ('Piloter', [('Suivi des paiements',1),('Exports comptables',1),('Liste des licences',1),('Reprise des fichiers',1)]),
]
INCLUS, NON = 'Inclus', 'Non inclus'
if ES:
    import textes_es
    FONCS, INCLUS, NON = textes_es.FONCS, 'Incluido', 'No incluido'
def comparatif():
    out = []
    for fam, fs in FONCS:
        out.append(f'<tr class="groupe"><th colspan="4" scope="rowgroup">{fam}</th></tr>')
        for nom, des in fs:
            cases = ''.join(('<td class="col-forte">' if k == 2 else '<td>') + (ico('coche') + f'<span class="sr">{INCLUS}</span>' if k >= des else f'<span class="non" aria-label="{NON}"></span>') + '</td>' for k in (1, 2, 3))
            out.append(f'<tr><th scope="row">{nom}</th>{cases}</tr>')
    return ''.join(out)
src = pathlib.Path('src-es' if ES else 'src')
sortie = pathlib.Path('es' if ES else '.')
sortie.mkdir(exist_ok=True)
communs = {n: (src/f'_{n}.html').read_text(encoding='utf-8') for n in ['entete','pied']}
def rendre(t, page):
    t = t.replace('{{ENTETE}}', communs['entete']).replace('{{PIED}}', communs['pied'])
    t = re.sub(r'\{\{MINI:([a-z]+)\}\}', lambda m: (src/'mini'/f'{m.group(1)}.html').read_text(encoding='utf-8'), t)
    t = re.sub(r'\{\{ICO:([a-z]+)(?::([a-z-]+))?\}\}', lambda m: ico(m.group(1), m.group(2) or 'ico'), t)
    t = t.replace('{{COMPARATIF}}', comparatif())
    t = re.sub(r'\{\{MINI:([a-z]+)\}\}', lambda m: (src/'mini'/f'{m.group(1)}.html').read_text(encoding='utf-8'), t)
    t = re.sub(r'\{\{ICI:'+page+r'\}\}', ' ici', t); t = re.sub(r'\{\{ICI:[a-z-]+\}\}', '', t)
    return t
for p in sorted(src.glob('*.html')):
    f = p.stem
    if not f.startswith('_'):
        (sortie / f'{f}.html').write_text(rendre(p.read_text(encoding='utf-8'), f), encoding='utf-8'); print('ok', f)
