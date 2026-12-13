#!/usr/bin/env python3
"""Installe (ou met à jour) le potager dans la pile Dockge « jeux-delatte » du Raspberry Pi.

À lancer depuis le dossier de la pile, en tant que kevin :
    cd ~/docker/jeux-delatte && python3 /chemin/vers/installer.py <version>

- télécharge potager.py (→ api/) et index.html (→ site/potager/) depuis GitHub, à la version donnée ;
- la première fois : garde une copie *.avant-potager.* puis ajoute le service « potager » à compose.yaml,
  le chemin /potager/api/ au nginx et la carte du jeu sur la page d'accueil (avant la carte « Bientôt… »).
Ensuite, dans Dockge : « Mettre à jour » la pile (crée le conteneur), puis « Redémarrer » (le nginx relit sa config).
"""
import os, re, shutil, sys, urllib.request

VERSION = sys.argv[1] if len(sys.argv) > 1 else 'main'
DEPOT = f'https://raw.githubusercontent.com/kevin14389/home/{VERSION}/_jeux/potager/'

SERVICE = '''  # Le potager des Delatte (jeux.delatte.lu/potager/) : le serveur du jeu, Python sans dépendance + SQLite.
  # Comme « scores », il n'est joignable que par le nginx ci-dessus (réseau interne de la pile).
  potager:
    image: python:3.13-alpine
    container_name: jeux-potager
    restart: unless-stopped
    command: ["python", "-u", "/app/potager.py"]
    user: "1000:1000"          # kevin : la base appartient à l'utilisateur du Pi
    environment:
      - POTAGER_BASE=/donnees/potager.db
      - SCORES_BASE=/donnees/scores.db   # lue seulement, pour les pseudos
      - PYTHONDONTWRITEBYTECODE=1
    volumes:
      - ./api/potager.py:/app/potager.py:ro
      - ./donnees:/donnees     # potager.db à côté de scores.db (à garder dans les sauvegardes)
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/potager/api/sante', timeout=3)"]
      interval: 60s
      timeout: 5s
      retries: 3

'''

NGINX = '''    # Le potager : son petit serveur Python, conteneur « potager » (réseau interne de la pile)
    location /potager/api/ {
        resolver 127.0.0.11 valid=30s ipv6=off;
        set $potager http://potager:8000;
        proxy_pass $potager;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        client_max_body_size 4k;
        proxy_connect_timeout 5s;
        proxy_read_timeout 10s;
    }

'''

VIGNETTE = ('<svg class="vignette" viewBox="0 0 160 90" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<rect width="160" height="90" fill="#97C459"/><path d="M72 0h16l4 90H68z" fill="#E3D3B0"/>'
            '<g fill="#9A6332"><rect x="10" y="8" width="54" height="34" rx="3"/><rect x="96" y="8" width="54" height="34" rx="3"/>'
            '<rect x="10" y="50" width="54" height="34" rx="3"/><rect x="96" y="50" width="54" height="34" rx="3"/></g>'
            '<g fill="#5A3818"><rect x="13" y="11" width="48" height="26" rx="2"/><rect x="99" y="11" width="48" height="26" rx="2"/>'
            '<rect x="13" y="53" width="48" height="26" rx="2"/><rect x="99" y="53" width="48" height="26" rx="2"/></g>'
            '<g stroke="#3B7D23" stroke-width="2" stroke-linecap="round"><path d="M22 34V14M37 34V14M52 34V14"/></g>'
            '<g fill="#E8473F"><circle cx="19" cy="20" r="3.5"/><circle cx="26" cy="27" r="3.5"/><circle cx="34" cy="19" r="3.5"/><circle cx="41" cy="28" r="3.5"/><circle cx="49" cy="21" r="3.5"/><circle cx="56" cy="28" r="3.5"/></g>'
            '<g fill="#D6336C"><circle cx="106" cy="20" r="3"/><circle cx="116" cy="20" r="3"/><circle cx="126" cy="20" r="3"/><circle cx="136" cy="20" r="3"/>'
            '<circle cx="106" cy="30" r="3"/><circle cx="116" cy="30" r="3"/><circle cx="126" cy="30" r="3"/><circle cx="136" cy="30" r="3"/></g>'
            '<g fill="#8FD14F"><circle cx="22" cy="66" r="7"/><circle cx="37" cy="66" r="7"/><circle cx="52" cy="66" r="7"/></g>'
            '<ellipse cx="128" cy="68" rx="15" ry="10" fill="#E8792B"/><path d="M128 58v20" stroke="#C25A14" stroke-width="1.5"/>'
            '<path d="M104 60c4-6 10-6 12 0-6 2-9 2-12 0z" fill="#4E9A2A"/></svg>')


def telecharger(nom, destination):
    with urllib.request.urlopen(DEPOT + nom, timeout=30) as r:
        donnees = r.read()
    if len(donnees) < 1000:
        sys.exit(f'{nom} : fichier trop court, rien n’est changé')
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    tmp = destination + '.tmp'
    with open(tmp, 'wb') as f:
        f.write(donnees)
    os.replace(tmp, destination)
    print(f'  {destination} ({len(donnees)} octets)')


def ajouter(chemin, sauvegarde, repere, bloc, deja):
    texte = open(chemin, encoding='utf-8').read()
    if deja in texte:
        print(f'  {chemin} : déjà prêt')
        return
    i = texte.find(repere)
    if i < 0:
        sys.exit(f'{chemin} : repère introuvable ({repere.strip()[:40]}…), rien n’est changé')
    if not os.path.exists(sauvegarde):
        shutil.copy2(chemin, sauvegarde)
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write(texte[:i] + bloc + texte[i:])
    print(f'  {chemin} : ajouté (copie d’avant : {sauvegarde})')


def main():
    if not (os.path.exists('compose.yaml') and os.path.isdir('site') and os.path.isdir('nginx')):
        sys.exit('À lancer depuis ~/docker/jeux-delatte')
    print(f'Potager, version {VERSION}')
    telecharger('potager.py', 'api/potager.py')
    telecharger('index.html', 'site/potager/index.html')

    ajouter('compose.yaml', 'compose.avant-potager.yaml', '  # Les scores des jeux', SERVICE, '\n  potager:\n')
    ajouter('nginx/default.conf', 'default.avant-potager.conf', '    # Les scores des jeux', NGINX, 'location /potager/api/')

    accueil = open('site/index.html', encoding='utf-8').read()
    top = re.search(r'<a class="top" href="tower-defense/#classement">(<svg.*?</svg>)', accueil)
    coupe = top.group(1) if top else ''
    carte = ('<div class="carte jeu">\n      ' + VIGNETTE + '\n      <div class="texte">\n'
             '        <b><a class="lien" href="potager/">Le potager</a></b>\n'
             '        <p>Plante, arrose, récolte et vends tes légumes au marché. Ils poussent en vrai, même quand tu n’es pas là&#8239;!</p>\n'
             '        <div class="etiquettes"><span>Jardinage</span><span>En temps réel</span><span>Ordinateur et téléphone</span></div>\n'
             f'        <div class="bas"><span></span><a class="top" href="potager/#classement">{coupe}Classement</a><span class="jouer">Jouer</span></div>\n'
             '      </div>\n    </div>\n    ')
    ajouter('site/index.html', 'index.avant-potager.html', '<div class="carte bientot"', carte, 'href="potager/"')
    print('Fini. Dans Dockge : « Mettre à jour » la pile jeux-delatte, puis « Redémarrer ».')


if __name__ == '__main__':
    main()
