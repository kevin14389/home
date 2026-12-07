"""Fabrique la BD d'un jour pour delatte.lu.

    python3 _atelier/fabriquer.py 2026-12-11 --apercu /tmp/apercu.png
    python3 _atelier/fabriquer.py --tous          (refait toutes les cases, après un changement de persos.py ou decors.py)

Lit _atelier/episodes/<date>.py (TITRE, TEXTES, cases()), écrit bd/<date>/1.svg … 4.svg,
met à jour bd/episodes.json, et dessine un aperçu PNG en 2 × 2 pour vérifier le rendu.
"""
import argparse, glob, importlib.util, json, os, re, sys
import xml.etree.ElementTree as ET

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, ICI)

DEFS = ('<defs>'
        '<pattern id="clad" width="4" height="10" patternUnits="userSpaceOnUse"><rect width="4" height="10" fill="#BA7517"/><rect x="3.3" width="0.7" height="10" fill="#854F0B"/></pattern>'
        '<pattern id="cladN" width="5" height="10" patternUnits="userSpaceOnUse"><rect width="5" height="10" fill="#854F0B"/><rect x="4.2" width="0.8" height="10" fill="#633806"/></pattern>'
        '<pattern id="batt" width="8" height="10" patternUnits="userSpaceOnUse"><rect width="8" height="10" fill="#2C2C2A"/><rect width="1.6" height="10" fill="#D3D1C7"/></pattern>'
        '<pattern id="pyj" width="7" height="10" patternUnits="userSpaceOnUse"><rect width="7" height="10" fill="#B5D4F4"/><rect width="2.5" height="10" fill="#85B7EB"/></pattern>'
        '</defs>')
STYLE = ('<style>.bulb{animation:s 1.8s ease-in-out infinite alternate}@keyframes s{from{opacity:1}to{opacity:.35}}'
         '@media (prefers-reduced-motion:reduce){.bulb{animation:none}}</style>')
INDEX = os.path.join(RACINE, 'bd', 'episodes.json')


def compacte(s):
    # Arrondit les décimales longues : même dessin, fichier plus léger
    return re.sub(r'(\d+\.\d{2})\d+', r'\1', s)


def charger(date):
    chemin = os.path.join(ICI, 'episodes', date + '.py')
    if not os.path.exists(chemin):
        sys.exit(f'Introuvable : {chemin}')
    spec = importlib.util.spec_from_file_location('episode_' + date.replace('-', '_'), chemin)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def svg_case(contenu):
    style = STYLE if 'class="bulb"' in contenu else ''
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">'
            + DEFS + style + compacte(contenu) + '</svg>\n')


def verifier(date, m):
    erreurs = []
    titre = getattr(m, 'TITRE', '')
    textes = getattr(m, 'TEXTES', [])
    # Le titre s'affiche sur la banderole de l'avion, à côté des cases : il doit rester court
    if not isinstance(titre, str) or not titre.strip() or len(titre.strip()) > 32:
        erreurs.append('TITRE doit être un texte de 1 à 32 caractères (il s\'affiche sur la banderole)')
    elif max(len(m) for m in titre.split()) > 16:
        erreurs.append('TITRE : aucun mot de plus de 16 lettres (il s\'affiche sur la banderole)')
    if len(textes) != 4 or not all(isinstance(t, str) and len(t) > 20 for t in textes):
        erreurs.append('TEXTES doit contenir 4 descriptions (une par case)')
    if any('"' in t for t in textes if isinstance(t, str)):
        erreurs.append('TEXTES : pas de guillemets droits " (utiliser « »)')
    cases = m.cases()
    if len(cases) != 4:
        erreurs.append('cases() doit renvoyer 4 cases')
    for i, c in enumerate(cases, 1):
        s = svg_case(c)
        try:
            ET.fromstring(s)
        except ET.ParseError as e:
            erreurs.append(f'case {i} : SVG invalide ({e})')
        if re.search(r'<script|<foreignObject|<image|href="http|javascript:', s, re.I):
            erreurs.append(f'case {i} : contenu interdit (script, image externe, lien)')
        if len(s) > 60000:
            erreurs.append(f'case {i} : trop lourde ({len(s)} octets)')
    if erreurs:
        sys.exit(f'{date} : ' + ' ; '.join(erreurs))
    return titre.strip(), list(textes), cases


def ecrire(date, cases):
    dossier = os.path.join(RACINE, 'bd', date)
    os.makedirs(dossier, exist_ok=True)
    for i, c in enumerate(cases, 1):
        with open(os.path.join(dossier, f'{i}.svg'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(svg_case(c))


def mettre_a_jour_index(date, titre, textes):
    donnees = {'episodes': []}
    if os.path.exists(INDEX):
        donnees = json.load(open(INDEX, encoding='utf-8'))
    eps = [e for e in donnees['episodes'] if e['date'] != date]
    eps.append({'date': date, 'titre': titre, 'cases': textes})
    eps.sort(key=lambda e: e['date'])
    with open(INDEX, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'episodes': eps}, f, ensure_ascii=False, indent=1)
        f.write('\n')


def apercu(date, chemin):
    from playwright.sync_api import sync_playwright
    cases = ''.join(f'<img src="file://{RACINE}/bd/{date}/{i}.svg" width="400" height="400">' for i in range(1, 5))
    html = ('<html><body style="margin:0;background:#888;display:grid;grid-template-columns:400px 400px;gap:8px;padding:8px;width:816px">'
            + cases + '</body></html>')
    tmp = os.path.join('/tmp', f'apercu-{date}.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 816, 'height': 824})
        pg.goto('file://' + tmp)
        pg.wait_for_timeout(300)
        pg.screenshot(path=chemin, animations='disabled')
        b.close()
    print(f'Aperçu : {chemin}')


def fabriquer(date, chemin_apercu=None):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date):
        sys.exit('Date attendue au format AAAA-MM-JJ')
    m = charger(date)
    titre, textes, cases = verifier(date, m)
    ecrire(date, cases)
    mettre_a_jour_index(date, titre, textes)
    print(f'{date} : « {titre} » prêt dans bd/{date}/')
    if chemin_apercu:
        apercu(date, chemin_apercu)


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('date', nargs='?')
    a.add_argument('--apercu', help='chemin du PNG de vérification')
    a.add_argument('--tous', action='store_true')
    args = a.parse_args()
    if args.tous:
        for f in sorted(glob.glob(os.path.join(ICI, 'episodes', '*.py'))):
            fabriquer(os.path.basename(f)[:-3])
    elif args.date:
        fabriquer(args.date, args.apercu)
    else:
        a.print_help()
