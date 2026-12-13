#!/usr/bin/env python3
"""Le potager des Delatte (jeux.delatte.lu/potager/) : le serveur du jeu.

Un seul fichier, bibliothèque standard + SQLite, derrière le nginx de jeux.delatte.lu.
Tout se décide ici : le navigateur ne fait qu'afficher. On ne peut donc pas tricher en
avançant l'horloge du téléphone, et le classement reste juste.

- Le joueur est le même que pour les autres jeux : sa clé secrète (en-tête X-Joueur,
  64 caractères hexadécimaux) ; on ne garde que son empreinte SHA-256. Le nom affiché
  (pseudo ou « Anonyme #XXXX ») est lu dans la base des scores, gérée par app.py.
- Les légumes poussent en temps réel, seulement quand la terre est humide : arrosoir,
  ou vraie pluie à Louftémont (Open-Meteo, relevée toutes les 10 minutes).
- L'argent ne vient que des ventes au marché ; les prix changent chaque matin.
- La nuit (3 h), un sanglier mange un bac de légumes mûrs, sauf si le potager a une clôture.

Routes (JSON, sous /potager/api/) :
  GET  sante
  GET  etat                         X-Joueur → tout le potager (le crée la première fois)
  POST planter   {bac, legume}      X-Joueur
  POST arroser   {bac?}             X-Joueur   (sans bac : tous)
  POST recolter  {bac?}             X-Joueur   (sans bac : tous les bacs mûrs)
  POST vendre    {legume?}          X-Joueur   (sans légume : tout le cellier)
  POST acheter   {objet}            X-Joueur   (graines non : on paie en plantant ; objet = bac, cloture, arrosoir, compost, arroseur)
  POST lu                           X-Joueur   (les nouvelles ont été lues)
  GET  classement?periode=mois|toujours   (X-Joueur facultatif : ajoute « moi »)
"""
import hashlib, json, math, os, re, sqlite3, threading, time, urllib.request
from contextlib import contextmanager
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

BASE = os.environ.get('POTAGER_BASE', '/donnees/potager.db')
SCORES = os.environ.get('SCORES_BASE', '/donnees/scores.db')
PORT = int(os.environ.get('POTAGER_PORT', '8000'))
METEO = os.environ.get('POTAGER_METEO', 'https://api.open-meteo.com/v1/forecast?latitude=49.79&longitude=5.63&current=precipitation,weather_code&timezone=Europe%2FBrussels')
PREFIXE = '/potager/api/'
# Pour les tests seulement : un fichier qui contient un décalage d'horloge en secondes
HORLOGE_TEST = os.environ.get('POTAGER_HORLOGE_TEST')

# --------------------------------------------------------------------------- règles du jeu
LEGUMES = {  # durée de pousse (s), prix des graines, prix de vente de base d'une récolte
    'radis':    {'nom': 'Radis',           'duree': 30 * 60,      'graine': 2,  'vente': 5,   'unite': 'botte'},
    'salade':   {'nom': 'Salades',         'duree': 2 * 3600,     'graine': 5,  'vente': 14,  'unite': 'cagette'},
    'carotte':  {'nom': 'Carottes',        'duree': 4 * 3600,     'graine': 8,  'vente': 24,  'unite': 'botte'},
    'patate':   {'nom': 'Pommes de terre', 'duree': 6 * 3600,     'graine': 12, 'vente': 38,  'unite': 'sac'},
    'tomate':   {'nom': 'Tomates',         'duree': 8 * 3600,     'graine': 15, 'vente': 50,  'unite': 'cagette'},
    'potiron':  {'nom': 'Potiron',         'duree': 24 * 3600,    'graine': 40, 'vente': 150, 'unite': 'potiron'},
}
ORDRE = ['radis', 'salade', 'carotte', 'patate', 'tomate', 'potiron']
PIECES_DEPART = 50
BACS_DEPART = 6
BACS_MAX = 16
PRIX_BACS = [150, 250, 400, 600, 900, 1300, 1800, 2400, 3100, 4000]   # 7e, 8e, … 16e bac
EAU_PLANTATION = 3 * 3600       # on arrose en plantant
EAU_ARROSOIR = 6 * 3600
EAU_GRAND_ARROSOIR = 10 * 3600
PLUIE_HUMIDE = 3 * 3600         # après une averse, la terre reste humide 3 h
VITESSE_COMPOST = 1.2
AMELIORATIONS = {
    'cloture':  {'nom': 'Clôture',             'prix': 300,  'texte': 'Les sangliers ne passent plus la nuit.'},
    'arrosoir': {'nom': 'Grand arrosoir',      'prix': 250,  'texte': "L'eau tient 10 h au lieu de 6 h."},
    'compost':  {'nom': 'Bac à compost',       'prix': 600,  'texte': 'Les légumes poussent 20 % plus vite.'},
    'arroseur': {'nom': 'Arroseur automatique', 'prix': 2500, 'texte': "Plus besoin d'arroser : tout reste humide."},
}
HEURE_SANGLIER = 3              # 3 h du matin, heure belge

ALPHABET = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ'   # comme app.py, pour « Anonyme #XXXX »


def maintenant():
    t = time.time()
    if HORLOGE_TEST:
        try:
            t += float(open(HORLOGE_TEST).read().strip() or 0)
        except (OSError, ValueError):
            pass
    return t


def decalage_bruxelles(t):
    """Heure belge sans base de fuseaux : été du dernier dimanche de mars au dernier d'octobre (1 h UTC)."""
    u = datetime.fromtimestamp(t, timezone.utc)

    def dernier_dimanche(annee, mois):
        d = datetime(annee, mois + 1, 1, 1, tzinfo=timezone.utc) - timedelta(days=1)
        return d - timedelta(days=(d.weekday() + 1) % 7)
    return 7200 if dernier_dimanche(u.year, 3) <= u < dernier_dimanche(u.year, 10) else 3600


def bruxelles(t):
    return datetime.fromtimestamp(t + decalage_bruxelles(t), timezone.utc).replace(tzinfo=None)


def depuis_bruxelles(dt):
    """Heure belge (naïve) → horodatage."""
    t = dt.replace(tzinfo=timezone.utc).timestamp()
    return t - decalage_bruxelles(t - 3600)


def debut_mois(t):
    b = bruxelles(t)
    return depuis_bruxelles(datetime(b.year, b.month, 1))


def facteur_prix(jour, legume):
    """Le cours du jour : entre 0,75 et 1,35 fois le prix de base, le même pour tout le monde."""
    h = int(hashlib.sha256(f'{jour}|{legume}'.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    return 0.75 + 0.6 * h


def prix_du_jour(t, legume):
    jour = bruxelles(t).date().isoformat()
    return max(1, round(LEGUMES[legume]['vente'] * facteur_prix(jour, legume)))


def tag_de(empreinte):
    n = int(empreinte[:10], 16)
    return ''.join(ALPHABET[(n >> (5 * k)) & 31] for k in range(4))


# --------------------------------------------------------------------------- base
verrou = threading.Lock()


@contextmanager
def base():
    c = sqlite3.connect(BASE, timeout=10, isolation_level=None)
    c.row_factory = sqlite3.Row
    c.execute('PRAGMA busy_timeout=5000')
    try:
        yield c
    finally:
        c.close()


def preparer():
    with base() as c:
        c.execute('PRAGMA journal_mode=WAL')
        c.executescript('''
          CREATE TABLE IF NOT EXISTS jardins (
            id TEXT PRIMARY KEY,          -- empreinte SHA-256 de la clé du navigateur
            pieces INTEGER NOT NULL,
            bacs INTEGER NOT NULL,
            cree REAL NOT NULL,
            maj REAL NOT NULL,            -- jusqu'où la pousse a été calculée
            ameliorations TEXT NOT NULL DEFAULT '[]'
          );
          CREATE TABLE IF NOT EXISTS bacs (
            jardin TEXT NOT NULL, n INTEGER NOT NULL,
            legume TEXT, pousse REAL NOT NULL DEFAULT 0, eau REAL NOT NULL DEFAULT 0,
            PRIMARY KEY (jardin, n)
          );
          CREATE TABLE IF NOT EXISTS cellier (
            jardin TEXT NOT NULL, legume TEXT NOT NULL, quantite INTEGER NOT NULL,
            PRIMARY KEY (jardin, legume)
          );
          CREATE TABLE IF NOT EXISTS ventes (
            jardin TEXT NOT NULL, quand REAL NOT NULL, legume TEXT NOT NULL, quantite INTEGER NOT NULL, pieces INTEGER NOT NULL
          );
          CREATE INDEX IF NOT EXISTS ventes_quand ON ventes (quand);
          CREATE TABLE IF NOT EXISTS nouvelles (
            jardin TEXT NOT NULL, quand REAL NOT NULL, texte TEXT NOT NULL, lu INTEGER NOT NULL DEFAULT 0
          );
          CREATE INDEX IF NOT EXISTS nouvelles_jardin ON nouvelles (jardin, lu);
          CREATE TABLE IF NOT EXISTS pluies (debut REAL NOT NULL, fin REAL NOT NULL);
          CREATE TABLE IF NOT EXISTS reglages (cle TEXT PRIMARY KEY, valeur TEXT);
        ''')


# --------------------------------------------------------------------------- météo
meteo = {'pluie': None, 'releve': 0.0}


def relever_meteo():
    """Toutes les 10 minutes : pleut-il à Louftémont ? Une averse mouille le potager de tout le monde."""
    while True:
        try:
            with urllib.request.urlopen(urllib.request.Request(METEO, headers={'User-Agent': 'jeux.delatte.lu potager'}), timeout=10) as r:
                d = json.loads(r.read(200_000))
            cur = d.get('current', {})
            code = int(cur.get('weather_code') or 0)
            pluie = float(cur.get('precipitation') or 0) > 0 or 51 <= code <= 67 or 80 <= code <= 82 or code >= 95
            t = maintenant()
            meteo.update(pluie=pluie, releve=t)
            if pluie:
                noter_pluie(t)
        except Exception as e:  # pas de réseau : on réessaie plus tard, le jeu continue
            print('météo indisponible :', e.__class__.__name__, flush=True)
        time.sleep(600)


def noter_pluie(t):
    with verrou, base() as c:
        dernier = c.execute('SELECT rowid, debut, fin FROM pluies ORDER BY fin DESC LIMIT 1').fetchone()
        if dernier and dernier['fin'] >= t - 900:
            c.execute('UPDATE pluies SET fin = MAX(fin, ?) WHERE rowid = ?', (t + PLUIE_HUMIDE, dernier['rowid']))
        else:
            c.execute('INSERT INTO pluies VALUES (?, ?)', (t, t + PLUIE_HUMIDE))
        c.execute('DELETE FROM pluies WHERE fin < ?', (t - 40 * 86400,))


# --------------------------------------------------------------------------- pousse
def longueur_union(intervalles, a, b):
    """Durée de [a, b] couverte par au moins un des intervalles."""
    morceaux = sorted((max(a, x), min(b, y)) for x, y in intervalles if y > a and x < b)
    total, fin = 0.0, a
    for x, y in morceaux:
        if y <= fin:
            continue
        total += y - max(x, fin)
        fin = y
    return total


def avancer(c, jardin, bacs, pluies, a, b):
    """Fait pousser les bacs de a à b (seulement le temps où la terre est humide)."""
    if b <= a:
        return
    amel = jardin['amel']
    vitesse = VITESSE_COMPOST if 'compost' in amel else 1.0
    for bac in bacs:
        if not bac['legume']:
            continue
        duree = LEGUMES[bac['legume']]['duree']
        if bac['pousse'] >= duree:
            continue
        if 'arroseur' in amel:
            humide = b - a
        else:
            humide = longueur_union(pluies + [(a - 1, bac['eau'])], a, b)
        bac['pousse'] = min(duree, bac['pousse'] + humide * vitesse)


def nuits_entre(a, b):
    """Les passages du sanglier (3 h, heure belge) dans ]a, b], au plus les 30 derniers."""
    res = []
    jour = bruxelles(b).date()
    for _ in range(31):
        t = depuis_bruxelles(datetime(jour.year, jour.month, jour.day, HEURE_SANGLIER))
        if a < t <= b:
            res.append(t)
        if t <= a:
            break
        jour -= timedelta(days=1)
    return sorted(res)


def charger(c, emp, t):
    """Le potager à l'heure t : pousse et passages du sanglier rattrapés."""
    j = c.execute('SELECT * FROM jardins WHERE id = ?', (emp,)).fetchone()
    if j is None:
        return None
    jardin = dict(j)
    jardin['amel'] = json.loads(jardin['ameliorations'])
    bacs = [dict(r) for r in c.execute('SELECT * FROM bacs WHERE jardin = ? ORDER BY n', (emp,))]
    pluies = [(r['debut'], r['fin']) for r in c.execute('SELECT debut, fin FROM pluies WHERE fin > ?', (jardin['maj'] - 1,))]
    debut = jardin['maj']
    for nuit in nuits_entre(debut, t):
        avancer(c, jardin, bacs, pluies, debut, nuit)
        debut = nuit
        if 'cloture' not in jardin['amel']:
            murs = [b for b in bacs if b['legume'] and b['pousse'] >= LEGUMES[b['legume']]['duree']]
            if murs:
                victime = max(murs, key=lambda b: (LEGUMES[b['legume']]['vente'], -b['n']))
                nom = LEGUMES[victime['legume']]['nom'].lower()
                c.execute('INSERT INTO nouvelles VALUES (?, ?, ?, 0)', (emp, nuit,
                          f'Cette nuit, un sanglier est entré dans le potager et a mangé tes {nom}. Une clôture, à l’Atelier, l’en empêchera.'))
                victime.update(legume=None, pousse=0)
    avancer(c, jardin, bacs, pluies, debut, t)
    jardin['maj'] = t
    return jardin, bacs


def enregistrer(c, jardin, bacs):
    c.execute('UPDATE jardins SET pieces = ?, bacs = ?, maj = ?, ameliorations = ? WHERE id = ?',
              (jardin['pieces'], jardin['bacs'], jardin['maj'], json.dumps(sorted(jardin['amel'])), jardin['id']))
    for b in bacs:
        c.execute('UPDATE bacs SET legume = ?, pousse = ?, eau = ? WHERE jardin = ? AND n = ?',
                  (b['legume'], b['pousse'], b['eau'], jardin['id'], b['n']))


def creer(c, emp, t):
    c.execute('INSERT INTO jardins (id, pieces, bacs, cree, maj) VALUES (?, ?, ?, ?, ?)', (emp, PIECES_DEPART, BACS_DEPART, t, t))
    for n in range(BACS_DEPART):
        c.execute('INSERT INTO bacs (jardin, n) VALUES (?, ?)', (emp, n))
    c.execute('INSERT INTO nouvelles VALUES (?, ?, ?, 0)', (emp, t,
              'Bienvenue au potager ! Touche un bac vide pour planter : les radis poussent en 30 minutes.'))


# --------------------------------------------------------------------------- noms (base des scores)
def noms(empreintes):
    res = {e: 'Anonyme #' + tag_de(e) for e in empreintes}
    if not empreintes or not os.path.exists(SCORES):
        return res
    try:
        s = sqlite3.connect(SCORES, timeout=5)
        marques = ','.join('?' * len(empreintes))
        for e, pseudo in s.execute(f'SELECT id, pseudo FROM joueurs WHERE id IN ({marques})', list(empreintes)):
            if pseudo:
                res[e] = pseudo
        s.close()
    except sqlite3.Error:
        pass
    return res


# --------------------------------------------------------------------------- réponses
def etat(c, jardin, bacs, t):
    emp = jardin['id']
    amel = jardin['amel']
    duree_eau = EAU_GRAND_ARROSOIR if 'arrosoir' in amel else EAU_ARROSOIR
    pluie_jusqua = c.execute('SELECT MAX(fin) FROM pluies WHERE debut <= ?', (t,)).fetchone()[0] or 0
    pluie_jusqua = pluie_jusqua if pluie_jusqua > t else 0
    sortie_bacs = []
    for b in bacs:
        d = {'n': b['n'], 'legume': b['legume']}
        if b['legume']:
            duree = LEGUMES[b['legume']]['duree']
            vitesse = VITESSE_COMPOST if 'compost' in amel else 1.0
            humide_jusqua = math.inf if 'arroseur' in amel else max(b['eau'], pluie_jusqua)
            d.update(progres=round(b['pousse'] / duree, 4), mur=b['pousse'] >= duree,
                     reste=max(0, round((duree - b['pousse']) / vitesse)),
                     humide=humide_jusqua > t,
                     eau_reste=None if humide_jusqua == math.inf else max(0, round(humide_jusqua - t)))
        sortie_bacs.append(d)
    cellier = {r['legume']: r['quantite'] for r in c.execute('SELECT legume, quantite FROM cellier WHERE jardin = ? AND quantite > 0', (emp,))}
    hier = t - 86400
    prix = {l: {'prix': prix_du_jour(t, l), 'hier': prix_du_jour(hier, l)} for l in ORDRE}
    nouvelles = [r['texte'] for r in c.execute('SELECT texte FROM nouvelles WHERE jardin = ? AND lu = 0 ORDER BY quand', (emp,))]
    n_bacs = jardin['bacs']
    return {
        'nom': noms([emp])[emp],
        'pieces': jardin['pieces'],
        'bacs': sortie_bacs,
        'prochain_bac': PRIX_BACS[n_bacs - BACS_DEPART] if n_bacs < BACS_MAX else None,
        'bacs_max': BACS_MAX,
        'cellier': cellier,
        'prix': prix,
        'legumes': {l: {k: LEGUMES[l][k] for k in ('nom', 'duree', 'graine', 'unite')} for l in ORDRE},
        'ordre': ORDRE,
        'ameliorations': [{'code': k, **v, 'achete': k in amel} for k, v in AMELIORATIONS.items()],
        'eau': duree_eau,
        'pluie': {'maintenant': bool(meteo['pluie']), 'humide_jusqua': round(pluie_jusqua - t) if pluie_jusqua else 0},
        'nouvelles': nouvelles,
        'heure': t,
    }


def classement(c, periode, emp=None, t=None):
    t = t or maintenant()
    depuis = debut_mois(t) if periode == 'mois' else 0
    lignes = c.execute('SELECT jardin, SUM(pieces) AS total FROM ventes WHERE quand >= ? GROUP BY jardin ORDER BY total DESC, MIN(quand) ASC',
                       (depuis,)).fetchall()
    top = lignes[:10]
    rang_moi = next((i + 1 for i, r in enumerate(lignes) if r['jardin'] == emp), None)
    voulus = {r['jardin'] for r in top} | ({emp} if emp else set())
    n = noms(voulus)
    res = {'periode': periode, 'top': [{'rang': i + 1, 'nom': n[r['jardin']], 'total': r['total'], 'moi': r['jardin'] == emp} for i, r in enumerate(top)]}
    if emp:
        total = next((r['total'] for r in lignes if r['jardin'] == emp), 0)
        res['moi'] = {'rang': rang_moi, 'nom': n[emp], 'total': total}
    return res


# --------------------------------------------------------------------------- actions
class Refus(Exception):
    def __init__(self, message, code=400):
        super().__init__(message)
        self.code = code


def action(c, jardin, bacs, t, quoi, donnees):
    emp = jardin['id']
    amel = jardin['amel']

    def bac_n():
        try:
            n = int(donnees['bac'])
        except (KeyError, TypeError, ValueError):
            raise Refus('Quel bac ?')
        b = next((b for b in bacs if b['n'] == n), None)
        if b is None:
            raise Refus('Ce bac n’existe pas.')
        return b

    if quoi == 'planter':
        b = bac_n()
        legume = donnees.get('legume')
        if legume not in LEGUMES:
            raise Refus('Ces graines n’existent pas.')
        if b['legume']:
            raise Refus('Ce bac est déjà planté.')
        prix = LEGUMES[legume]['graine']
        if jardin['pieces'] < prix:
            raise Refus('Pas assez de pièces pour ces graines.')
        jardin['pieces'] -= prix
        b.update(legume=legume, pousse=0, eau=t + EAU_PLANTATION)

    elif quoi == 'arroser':
        duree = EAU_GRAND_ARROSOIR if 'arrosoir' in amel else EAU_ARROSOIR
        cibles = [bac_n()] if 'bac' in donnees else [b for b in bacs if b['legume']]
        for b in cibles:
            if b['legume']:
                b['eau'] = max(b['eau'], t + duree)

    elif quoi == 'recolter':
        cibles = [bac_n()] if 'bac' in donnees else bacs
        recolte = defaultdict(int)
        for b in cibles:
            if b['legume'] and b['pousse'] >= LEGUMES[b['legume']]['duree']:
                recolte[b['legume']] += 1
                b.update(legume=None, pousse=0, eau=0)
        if 'bac' in donnees and not recolte:
            raise Refus('Ce bac n’est pas encore mûr.')
        for legume, q in recolte.items():
            c.execute('INSERT INTO cellier VALUES (?, ?, ?) ON CONFLICT (jardin, legume) DO UPDATE SET quantite = quantite + excluded.quantite',
                      (emp, legume, q))

    elif quoi == 'vendre':
        legume = donnees.get('legume')
        if legume is not None and legume not in LEGUMES:
            raise Refus('Ce légume n’existe pas.')
        lignes = c.execute('SELECT legume, quantite FROM cellier WHERE jardin = ? AND quantite > 0' + (' AND legume = ?' if legume else ''),
                           (emp, legume) if legume else (emp,)).fetchall()
        if not lignes:
            raise Refus('Rien à vendre au cellier.')
        for r in lignes:
            gain = r['quantite'] * prix_du_jour(t, r['legume'])
            jardin['pieces'] += gain
            c.execute('INSERT INTO ventes VALUES (?, ?, ?, ?, ?)', (emp, t, r['legume'], r['quantite'], gain))
            c.execute('UPDATE cellier SET quantite = 0 WHERE jardin = ? AND legume = ?', (emp, r['legume']))

    elif quoi == 'acheter':
        objet = donnees.get('objet')
        if objet == 'bac':
            if jardin['bacs'] >= BACS_MAX:
                raise Refus('Le potager est déjà au plus grand.')
            prix = PRIX_BACS[jardin['bacs'] - BACS_DEPART]
            if jardin['pieces'] < prix:
                raise Refus('Pas assez de pièces pour ce bac.')
            jardin['pieces'] -= prix
            c.execute('INSERT INTO bacs (jardin, n) VALUES (?, ?)', (emp, jardin['bacs']))
            bacs.append({'jardin': emp, 'n': jardin['bacs'], 'legume': None, 'pousse': 0, 'eau': 0})
            jardin['bacs'] += 1
        elif objet in AMELIORATIONS:
            if objet in amel:
                raise Refus('Déjà acheté.')
            prix = AMELIORATIONS[objet]['prix']
            if jardin['pieces'] < prix:
                raise Refus('Pas assez de pièces.')
            jardin['pieces'] -= prix
            amel.append(objet)
        else:
            raise Refus('Cet objet n’existe pas.')

    elif quoi == 'lu':
        c.execute('UPDATE nouvelles SET lu = 1 WHERE jardin = ?', (emp,))
        c.execute('DELETE FROM nouvelles WHERE jardin = ? AND lu = 1 AND quand < ?', (emp, t - 30 * 86400))
    else:
        raise Refus('Action inconnue.', 404)


# --------------------------------------------------------------------------- serveur HTTP
class Limiteur:
    def __init__(self):
        self.traces = defaultdict(deque)
        self.v = threading.Lock()

    def accepte(self, cle, nombre, fenetre):
        t = time.monotonic()
        with self.v:
            q = self.traces[cle]
            while q and q[0] < t - fenetre:
                q.popleft()
            if len(q) >= nombre:
                return False
            q.append(t)
            if len(self.traces) > 20000:
                for k in [k for k, v in self.traces.items() if not v or v[-1] < t - 3600]:
                    del self.traces[k]
            return True


limiteur = Limiteur()


class Potager(BaseHTTPRequestHandler):
    server_version = 'potager'
    sys_version = ''

    def log_message(self, fmt, *args):  # pas d'adresse IP dans les journaux
        pass

    def ip(self):
        """Le visiteur : le NAS puis le nginx du site ajoutent chacun une adresse à X-Forwarded-For,
        l'avant-dernière est donc celle du visiteur (une adresse ajoutée par lui-même reste devant)."""
        chaine = [x.strip() for x in (self.headers.get('X-Forwarded-For') or '').split(',') if x.strip()]
        if len(chaine) >= 2:
            return chaine[-2]
        return chaine[-1] if chaine else self.client_address[0]

    def repondre(self, code, obj):
        corps = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(corps)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(corps)

    def empreinte(self):
        cle = (self.headers.get('X-Joueur') or '').strip().lower()
        if not re.fullmatch(r'[0-9a-f]{64}', cle):
            return None
        return hashlib.sha256(bytes.fromhex(cle)).hexdigest()

    def do_GET(self):
        url = urlparse(self.path)
        if not url.path.startswith(PREFIXE):
            return self.repondre(404, {'erreur': 'introuvable'})
        route = url.path[len(PREFIXE):]
        if route == 'sante':
            return self.repondre(200, {'ok': True, 'pluie': meteo['pluie']})
        if not limiteur.accepte('lire|' + self.ip(), 240, 60):
            return self.repondre(429, {'erreur': 'Doucement ! Réessaie dans une minute.'})
        emp = self.empreinte()
        if route == 'classement':
            periode = (parse_qs(url.query).get('periode') or ['mois'])[0]
            periode = periode if periode in ('mois', 'toujours') else 'mois'
            with verrou, base() as c:
                return self.repondre(200, classement(c, periode, emp))
        if route == 'etat':
            if not emp:
                return self.repondre(400, {'erreur': 'Joueur inconnu.'})
            t = maintenant()
            with verrou, base() as c:
                c.execute('BEGIN IMMEDIATE')
                try:
                    if not c.execute('SELECT 1 FROM jardins WHERE id = ?', (emp,)).fetchone():
                        if not limiteur.accepte('nouveau|' + self.ip(), 60, 3600):
                            c.execute('ROLLBACK')
                            return self.repondre(429, {'erreur': 'Trop de nouveaux potagers depuis cette connexion. Réessaie plus tard.'})
                        creer(c, emp, t)
                    jardin, bacs = charger(c, emp, t)
                    enregistrer(c, jardin, bacs)
                    reponse = etat(c, jardin, bacs, t)
                    c.execute('COMMIT')
                except Exception:
                    c.execute('ROLLBACK')
                    raise
            return self.repondre(200, reponse)
        self.repondre(404, {'erreur': 'introuvable'})

    def do_POST(self):
        url = urlparse(self.path)
        if not url.path.startswith(PREFIXE):
            return self.repondre(404, {'erreur': 'introuvable'})
        quoi = url.path[len(PREFIXE):]
        emp = self.empreinte()
        if not emp:
            return self.repondre(400, {'erreur': 'Joueur inconnu.'})
        if not limiteur.accepte('agir|' + emp, 120, 60):
            return self.repondre(429, {'erreur': 'Doucement ! Réessaie dans une minute.'})
        try:
            taille = int(self.headers.get('Content-Length') or 0)
            if taille > 2000:
                raise ValueError
            donnees = json.loads(self.rfile.read(taille) or b'{}') if taille else {}
            if not isinstance(donnees, dict):
                raise ValueError
        except (ValueError, json.JSONDecodeError):
            return self.repondre(400, {'erreur': 'Demande illisible.'})
        t = maintenant()
        with verrou, base() as c:
            c.execute('BEGIN IMMEDIATE')
            try:
                charge = charger(c, emp, t)
                if charge is None:
                    c.execute('ROLLBACK')
                    return self.repondre(404, {'erreur': 'Potager introuvable : recharge la page.'})
                jardin, bacs = charge
                action(c, jardin, bacs, t, quoi, donnees)
                enregistrer(c, jardin, bacs)
                reponse = etat(c, jardin, bacs, t)
                c.execute('COMMIT')
            except Refus as r:
                c.execute('ROLLBACK')
                return self.repondre(r.code, {'erreur': str(r)})
            except Exception:
                c.execute('ROLLBACK')
                raise
        self.repondre(200, reponse)


def main():
    preparer()
    threading.Thread(target=relever_meteo, daemon=True).start()
    serveur = ThreadingHTTPServer(('0.0.0.0', PORT), Potager)
    serveur.daemon_threads = True
    print(f'Potager prêt sur le port {PORT}', flush=True)
    serveur.serve_forever()


if __name__ == '__main__':
    main()
