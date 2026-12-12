#!/usr/bin/env python3
"""Votes 👍 / 👎 pour les BD « Chez les Delatte » (delatte.lu).

Un seul fichier, Python standard + SQLite, aucune dépendance à installer.
Tourne dans un conteneur sur le Raspberry Pi, derrière le proxy inversé du NAS.

Un vote par personne et par BD, au mieux de ce qu'un site sans compte permet :
  1. un numéro de votant aléatoire, gardé dans un cookie (votes.delatte.lu) et dans
     le stockage local de delatte.lu, écrit seulement au premier vote ;
  2. même réseau + même navigateur (fenêtre privée, cookies effacés) = même votant ;
  3. au plus MAX_PAR_RESEAU votants différents par réseau (adresse IP) et par BD.
Les adresses IP ne sont jamais enregistrées en clair : seulement une empreinte HMAC
liée à une BD, effacée au bout de GARDE_EMPREINTES_JOURS jours.

Routes :
  GET  /api/votes?date=AAAA-MM-JJ   compteurs + mon vote
  POST /api/vote {date, valeur}     valeur : 1 (j'aime), -1 (je n'aime pas), 0 (retirer)
  GET  /stats                       tableau de bord (mot de passe)
  GET  /sante                       contrôle de santé
"""
import base64, hashlib, hmac, html, http.cookies, http.server, ipaddress, json, os, re
import secrets, sqlite3, threading, time, urllib.request
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs, urlsplit

DOSSIER = os.environ.get('DOSSIER', '/donnees')
PORT = int(os.environ.get('PORT', '8787'))
ORIGINES = {o.strip().rstrip('/') for o in os.environ.get('ORIGINES', 'https://delatte.lu,https://www.delatte.lu').split(',') if o.strip()}
MAX_PAR_RESEAU = max(1, int(os.environ.get('MAX_PAR_RESEAU', '3')))
GARDE_EMPREINTES_JOURS = int(os.environ.get('GARDE_EMPREINTES_JOURS', '90'))
EPISODES_URL = os.environ.get('EPISODES_URL', 'https://delatte.lu/bd/episodes.json')
PREMIERE_BD = '2026-12-01'
COOKIE = 'votant'
DUREE_COOKIE = 365 * 86400
DATE_RE = re.compile(r'20\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])')
VOTANT_RE = re.compile(r'[0-9a-f]{32}')


def journal(message):
    print(datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S'), message, flush=True)


# ---------------------------------------------------------------- démarrage
def descendre_privileges():
    """Démarre en root le temps de rendre /donnees à « nobody », puis devient « nobody »."""
    os.makedirs(DOSSIER, exist_ok=True)
    if os.getuid() != 0:
        return
    uid = gid = 65534
    for racine, _, fichiers in os.walk(DOSSIER):
        os.chown(racine, uid, gid)
        for f in fichiers:
            os.chown(os.path.join(racine, f), uid, gid)
    os.setgroups([])
    os.setgid(gid)
    os.setuid(uid)


def charger_secrets():
    chemin = os.path.join(DOSSIER, 'secrets.json')
    try:
        with open(chemin, encoding='utf-8') as f:
            s = json.load(f)
    except FileNotFoundError:
        s = {'cle': secrets.token_hex(32), 'stats': secrets.token_urlsafe(15)}
        with open(os.open(chemin, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w', encoding='utf-8') as f:
            json.dump(s, f)
        if not os.environ.get('STATS_MOT_DE_PASSE'):
            journal('Premier démarrage. Mot de passe de la page /stats : ' + s['stats'])
            journal('(il est aussi dans donnees/secrets.json ; STATS_MOT_DE_PASSE le remplace)')
    return bytes.fromhex(s['cle']), os.environ.get('STATS_MOT_DE_PASSE') or s['stats']


def ouvrir_base():
    db = sqlite3.connect(os.path.join(DOSSIER, 'votes.sqlite3'), check_same_thread=False, isolation_level=None)
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('PRAGMA busy_timeout=3000')
    db.executescript('''
      CREATE TABLE IF NOT EXISTS votes(
        date TEXT NOT NULL, votant TEXT NOT NULL, valeur INTEGER NOT NULL CHECK (valeur IN (-1, 1)),
        reseau TEXT, signature TEXT, cree TEXT NOT NULL, maj TEXT NOT NULL,
        PRIMARY KEY (date, votant));
      CREATE INDEX IF NOT EXISTS votes_reseau ON votes(date, reseau);
      CREATE INDEX IF NOT EXISTS votes_signature ON votes(date, signature);
      CREATE TABLE IF NOT EXISTS historique(quand TEXT NOT NULL, date TEXT NOT NULL, votant TEXT NOT NULL, valeur INTEGER NOT NULL);
      CREATE INDEX IF NOT EXISTS historique_quand ON historique(quand);
    ''')
    return db


# ---------------------------------------------------------------- outils
def maintenant():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


def heure_bruxelles(u):
    """Heure belge sans base de fuseaux : heure d'été du dernier dimanche de mars au dernier d'octobre (1 h UTC)."""
    def dernier_dimanche(annee, mois):
        d = datetime(annee, mois + 1, 1, 1, tzinfo=timezone.utc) - timedelta(days=1)
        return d - timedelta(days=(d.weekday() + 1) % 7)
    ete = dernier_dimanche(u.year, 3) <= u < dernier_dimanche(u.year, 10)
    return u + timedelta(hours=2 if ete else 1)


_episodes = {'quand': 0.0, 'titres': None}
_verrou_episodes = threading.Lock()


def titres_episodes():
    """Les BD publiées (date → titre), relues sur delatte.lu toutes les 15 minutes."""
    with _verrou_episodes:
        if time.time() - _episodes['quand'] > 900:
            try:
                req = urllib.request.Request(EPISODES_URL, headers={'User-Agent': 'votes.delatte.lu'})
                with urllib.request.urlopen(req, timeout=5) as r:
                    data = json.loads(r.read(500_000))
                _episodes['titres'] = {str(e['date']): str(e.get('titre', ''))[:80]
                                       for e in data.get('episodes', [])
                                       if isinstance(e, dict) and DATE_RE.fullmatch(str(e.get('date', '')))}
                _episodes['quand'] = time.time()
            except Exception as e:
                journal(f'episodes.json illisible ({e.__class__.__name__}), nouvel essai dans une minute')
                _episodes['quand'] = time.time() - 840
        return _episodes['titres']


def votable(date):
    """Seulement les BD déjà sorties : avant aujourd'hui, ou aujourd'hui après 9 h (heure belge)."""
    if not DATE_RE.fullmatch(date) or date < PREMIERE_BD:
        return False
    b = heure_bruxelles(maintenant())
    auj = b.strftime('%Y-%m-%d')
    if date > auj or (date == auj and b.hour < 9):
        return False
    titres = titres_episodes()
    return date in titres if titres is not None else True


def court(votant):
    """Étiquette anonyme et stable pour la page de stats (« #3fa2c1 »)."""
    return '#' + hashlib.sha256(votant.encode()).hexdigest()[:6]


class Limiteur:
    def __init__(self):
        self.traces = defaultdict(deque)
        self.verrou = threading.Lock()

    def accepte(self, cle, nombre, fenetre):
        t = time.monotonic()
        with self.verrou:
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


# ---------------------------------------------------------------- serveur
class Votes(http.server.BaseHTTPRequestHandler):
    server_version = 'votes'
    sys_version = ''

    # Journaux sans adresse IP
    def log_request(self, code='-', size='-'):
        journal(f'{self.command} {urlsplit(self.path).path} {code}')

    def log_error(self, format, *args):
        journal('erreur : ' + (format % args))

    # -- adresse du visiteur, transmise par le proxy inversé du NAS
    def ip_visiteur(self):
        directe = self.client_address[0]
        try:
            locale = ipaddress.ip_address(directe)
            de_confiance = locale.is_private or locale.is_loopback
        except ValueError:
            de_confiance = False
        if de_confiance:
            reelle = (self.headers.get('X-Real-IP') or '').strip()
            if not reelle:
                reelle = (self.headers.get('X-Forwarded-For') or '').split(',')[-1].strip()
            try:
                return str(ipaddress.ip_address(reelle))
            except ValueError:
                pass
        return directe

    def source_ip(self):
        if self.headers.get('X-Real-IP'):
            return 'X-Real-IP'
        if self.headers.get('X-Forwarded-For'):
            return 'X-Forwarded-For'
        return 'aucune (ajoute l’en-tête X-Real-IP dans le proxy inversé)'

    def votant_connu(self):
        try:
            c = http.cookies.SimpleCookie(self.headers.get('Cookie') or '')
            v = c[COOKIE].value if COOKIE in c else ''
        except http.cookies.CookieError:
            v = ''
        if not VOTANT_RE.fullmatch(v):
            v = (self.headers.get('X-Votant') or '').strip().lower()
        return v if VOTANT_RE.fullmatch(v) else None

    def empreintes(self, date):
        ip = self.ip_visiteur()
        nav = (self.headers.get('User-Agent') or '')[:300] + '|' + (self.headers.get('Accept-Language') or '')[:100]
        cle = self.server.cle
        reseau = hmac.new(cle, f'reseau|{date}|{ip}'.encode(), hashlib.sha256).hexdigest()[:32]
        signature = hmac.new(cle, f'signature|{date}|{ip}|{nav}'.encode(), hashlib.sha256).hexdigest()[:32]
        return reseau, signature

    # -- réponses
    def entetes_cors(self):
        origine = (self.headers.get('Origin') or '').rstrip('/')
        if origine in ORIGINES:
            self.send_header('Access-Control-Allow-Origin', origine)
            self.send_header('Access-Control-Allow-Credentials', 'true')
        self.send_header('Vary', 'Origin')

    def repondre(self, code, corps, type_='application/json; charset=utf-8', entetes=()):
        if isinstance(corps, (dict, list)):
            corps = json.dumps(corps, ensure_ascii=False)
        corps = corps.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', type_)
        self.send_header('Content-Length', str(len(corps)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.entetes_cors()
        for k, v in entetes:
            self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(corps)

    def compteurs(self, date, votant, signature):
        db = self.server.db
        pour, contre = db.execute('SELECT COALESCE(SUM(valeur = 1), 0), COALESCE(SUM(valeur = -1), 0) FROM votes WHERE date = ?', (date,)).fetchone()
        moi = None
        if votant:
            moi = db.execute('SELECT valeur FROM votes WHERE date = ? AND votant = ?', (date, votant)).fetchone()
        if not moi and signature:
            moi = db.execute('SELECT valeur FROM votes WHERE date = ? AND signature = ?', (date, signature)).fetchone()
        return {'date': date, 'pour': pour, 'contre': contre, 'moi': moi[0] if moi else 0}

    # -- routes
    def do_OPTIONS(self):
        if (self.headers.get('Origin') or '').rstrip('/') not in ORIGINES:
            return self.repondre(403, {'erreur': 'origine'})
        self.repondre(204, '', entetes=(('Access-Control-Allow-Methods', 'GET, POST'),
                                        ('Access-Control-Allow-Headers', 'Content-Type, X-Votant'),
                                        ('Access-Control-Max-Age', '600')))

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == '/sante':
            titres = titres_episodes()
            return self.repondre(200, {'ok': True, 'ip_visiteur': self.source_ip(),
                                       'bd_connues': len(titres) if titres is not None else None})
        if url.path == '/api/votes':
            if not self.server.limiteur.accepte('lire|' + self.ip_visiteur(), 120, 60):
                return self.repondre(429, {'erreur': 'trop'})
            date = (parse_qs(url.query).get('date') or [''])[0]
            if not DATE_RE.fullmatch(date):
                return self.repondre(400, {'erreur': 'date'})
            _, signature = self.empreintes(date)
            with self.server.verrou:
                return self.repondre(200, self.compteurs(date, self.votant_connu(), signature))
        if url.path == '/stats':
            return self.stats()
        if url.path == '/':
            return self.repondre(200, 'Votes des BD de delatte.lu. Rien à voir ici : les pouces sont sur https://delatte.lu', 'text/plain; charset=utf-8')
        self.repondre(404, {'erreur': 'introuvable'})

    def do_POST(self):
        if urlsplit(self.path).path != '/api/vote':
            return self.repondre(404, {'erreur': 'introuvable'})
        if (self.headers.get('Origin') or '').rstrip('/') not in ORIGINES:
            return self.repondre(403, {'erreur': 'origine'})
        ip = self.ip_visiteur()
        if not self.server.limiteur.accepte('voter|' + ip, 20, 60):
            return self.repondre(429, {'erreur': 'trop'})
        try:
            taille = int(self.headers.get('Content-Length') or 0)
            if not 0 < taille <= 300:
                raise ValueError
            demande = json.loads(self.rfile.read(taille))
            date, valeur = str(demande['date']), int(demande['valeur'])
            if valeur not in (-1, 0, 1):
                raise ValueError
        except (ValueError, KeyError, TypeError, json.JSONDecodeError):
            return self.repondre(400, {'erreur': 'demande'})
        if not votable(date):
            return self.repondre(400, {'erreur': 'date'})

        connu = self.votant_connu()
        votant = connu or secrets.token_hex(16)
        reseau, signature = self.empreintes(date)
        quand = iso(maintenant())
        db = self.server.db
        refus = False
        with self.server.verrou:
            db.execute('BEGIN IMMEDIATE')
            try:
                cible = None
                if connu and db.execute('SELECT 1 FROM votes WHERE date = ? AND votant = ?', (date, connu)).fetchone():
                    cible = connu
                if cible is None:
                    # Même réseau et même navigateur : fenêtre privée ou cookies effacés, c'est la même personne
                    r = db.execute('SELECT votant FROM votes WHERE date = ? AND signature = ?', (date, signature)).fetchone()
                    cible = r[0] if r else None
                if valeur == 0:
                    if cible:
                        db.execute('DELETE FROM votes WHERE date = ? AND votant = ?', (date, cible))
                elif cible:
                    db.execute('UPDATE votes SET valeur = ?, reseau = ?, signature = ?, maj = ? WHERE date = ? AND votant = ?',
                               (valeur, reseau, signature, quand, date, cible))
                else:
                    deja = db.execute('SELECT COUNT(*) FROM votes WHERE date = ? AND reseau = ?', (date, reseau)).fetchone()[0]
                    if deja >= MAX_PAR_RESEAU:
                        refus = True
                    else:
                        cible = votant
                        db.execute('INSERT INTO votes VALUES (?, ?, ?, ?, ?, ?, ?)', (date, cible, valeur, reseau, signature, quand, quand))
                if cible and not refus:
                    db.execute('INSERT INTO historique VALUES (?, ?, ?, ?)', (quand, date, cible, valeur))
                db.execute('ROLLBACK' if refus else 'COMMIT')
            except Exception:
                db.execute('ROLLBACK')
                raise
            reponse = self.compteurs(date, votant, signature)
        if refus:
            # Déjà assez de votants différents depuis ce réseau pour cette BD
            return self.repondre(429, {'erreur': 'reseau', **reponse})
        self.server.purger()
        if valeur == 0 and not connu:
            return self.repondre(200, reponse)
        reponse['votant'] = votant
        cookie = f'{COOKIE}={votant}; Max-Age={DUREE_COOKIE}; Path=/; Secure; HttpOnly; SameSite=Lax'
        self.repondre(200, reponse, entetes=(('Set-Cookie', cookie),))

    # -- tableau de bord
    def stats(self):
        ip = self.ip_visiteur()
        entete = self.headers.get('Authorization') or ''
        bon = False
        if entete.startswith('Basic '):
            try:
                mot = base64.b64decode(entete[6:]).decode('utf-8').split(':', 1)[1]
                bon = hmac.compare_digest(mot.encode(), self.server.mot_de_passe.encode())
            except Exception:
                bon = False
        if not bon:
            if entete and not self.server.limiteur.accepte('stats|' + ip, 10, 600):
                return self.repondre(429, 'Trop d’essais. Réessaie dans 10 minutes.', 'text/plain; charset=utf-8')
            return self.repondre(401, 'Mot de passe requis.', 'text/plain; charset=utf-8',
                                 (('WWW-Authenticate', 'Basic realm="Votes delatte.lu", charset="UTF-8"'),))
        self.repondre(200, page_stats(self.server.db, self.server.verrou), 'text/html; charset=utf-8',
                      (('Content-Security-Policy', "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'"),
                       ('X-Frame-Options', 'DENY')))


def page_stats(db, verrou):
    titres = titres_episodes() or {}
    with verrou:
        par_bd = db.execute('''SELECT date, SUM(valeur = 1), SUM(valeur = -1), COUNT(*) FROM votes
                               GROUP BY date ORDER BY date DESC''').fetchall()
        total, votants = db.execute('SELECT COUNT(*), COUNT(DISTINCT votant) FROM votes').fetchone()
        semaine = db.execute('SELECT COUNT(DISTINCT votant) FROM historique WHERE quand >= ?',
                             (iso(maintenant() - timedelta(days=7)),)).fetchone()[0]
        fideles = db.execute('''SELECT votant, COUNT(*), SUM(valeur = 1), SUM(valeur = -1), MAX(maj) FROM votes
                                GROUP BY votant ORDER BY COUNT(*) DESC, MAX(maj) DESC LIMIT 15''').fetchall()
        recents = db.execute('SELECT quand, date, votant, valeur FROM historique ORDER BY quand DESC LIMIT 40').fetchall()

    e = html.escape

    def jour(d):
        mois = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']
        return f'{int(d[8:])} {mois[int(d[5:7]) - 1]}'

    def moment(q):
        b = heure_bruxelles(datetime.strptime(q, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc))
        return b.strftime('%d/%m %H:%M')

    def barre(pour, contre):
        n = pour + contre
        p = round(100 * pour / n) if n else 0
        return f'<span class="barre" title="{p} % aiment"><i style="width:{p}%"></i></span>'

    lignes_bd = ''.join(
        f'<tr><td>{jour(d)}</td><td>{e(titres.get(d, "—"))}</td><td class="n haut">{p}</td>'
        f'<td class="n bas">{c}</td><td>{barre(p, c)}</td></tr>' for d, p, c, _ in par_bd
    ) or '<tr><td colspan="5" class="vide">Aucun vote pour l’instant.</td></tr>'
    lignes_fideles = ''.join(
        f'<tr><td><code>{court(v)}</code></td><td class="n">{n}</td><td class="n haut">{p}</td><td class="n bas">{c}</td>'
        f'<td>{moment(m)}</td></tr>' for v, n, p, c, m in fideles
    ) or '<tr><td colspan="5" class="vide">Personne encore.</td></tr>'
    avis = {1: '<span class="haut">👍 aime</span>', -1: '<span class="bas">👎 n’aime pas</span>', 0: 'retire son vote'}
    lignes_recents = ''.join(
        f'<tr><td>{moment(q)}</td><td><code>{court(v)}</code></td><td>{avis.get(val, "")}</td>'
        f'<td>{e(titres.get(d, jour(d)))}</td></tr>' for q, d, v, val in recents
    ) or '<tr><td colspan="4" class="vide">Rien pour l’instant.</td></tr>'

    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Votes des BD — delatte.lu</title>
<style>
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#F3F8EE;color:#1E3A55;line-height:1.5;padding:1.2rem 1rem 3rem}}
  main{{max-width:46rem;margin:0 auto}}
  h1{{color:#0C447C;font-size:1.6rem;margin-bottom:.2rem}}
  .sous{{color:#4A6A87;margin-bottom:1.2rem}}
  .chiffres{{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem;margin-bottom:1.6rem}}
  .chiffres div{{background:#fff;border:1px solid rgba(59,109,17,.2);border-radius:14px;padding:.7rem .8rem}}
  .chiffres b{{display:block;font-size:1.6rem;color:#27500A;font-variant-numeric:tabular-nums}}
  .chiffres span{{font-size:.85rem;color:#4A6A87}}
  h2{{color:#27500A;font-size:1.1rem;margin:1.4rem 0 .5rem}}
  .tableau{{overflow-x:auto;background:#fff;border:1px solid rgba(59,109,17,.2);border-radius:14px}}
  table{{width:100%;border-collapse:collapse;font-size:.92rem}}
  th,td{{text-align:left;padding:.5rem .7rem;border-bottom:1px solid rgba(59,109,17,.12);white-space:nowrap}}
  tr:last-child td{{border-bottom:0}}
  th{{font-size:.8rem;color:#4A6A87;font-weight:600}}
  .n{{text-align:right;font-variant-numeric:tabular-nums}}
  .haut{{color:#2B8A3E;font-weight:600}} .bas{{color:#C92A2A;font-weight:600}}
  .barre{{display:inline-block;width:90px;height:8px;border-radius:4px;background:#F1B5B5;vertical-align:middle;overflow:hidden}}
  .barre i{{display:block;height:100%;background:#2B8A3E}}
  code{{font-family:ui-monospace,Menlo,monospace;font-size:.88em}}
  .vide{{color:#4A6A87;text-align:center}}
  .note{{margin-top:1.4rem;font-size:.85rem;color:#4A6A87}}
</style></head><body><main>
<h1>Votes des BD</h1>
<p class="sous">Chez les Delatte — mis à jour à chaque rechargement de la page.</p>
<div class="chiffres">
  <div><b>{total}</b><span>votes</span></div>
  <div><b>{votants}</b><span>votants différents</span></div>
  <div><b>{semaine}</b><span>votants cette semaine</span></div>
</div>
<h2>Par BD</h2>
<div class="tableau"><table><tr><th>Date</th><th>Titre</th><th class="n">👍</th><th class="n">👎</th><th>Avis</th></tr>{lignes_bd}</table></div>
<h2>Les plus fidèles</h2>
<div class="tableau"><table><tr><th>Votant</th><th class="n">BD notées</th><th class="n">👍</th><th class="n">👎</th><th>Dernier vote</th></tr>{lignes_fideles}</table></div>
<h2>Derniers votes</h2>
<div class="tableau"><table><tr><th>Quand</th><th>Votant</th><th>Avis</th><th>BD</th></tr>{lignes_recents}</table></div>
<p class="note">Les votants sont anonymes : chaque étiquette (#3fa2c1…) correspond à un navigateur, sans nom ni adresse IP.</p>
</main></body></html>'''


class Serveur(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, adresse, cle, mot_de_passe, db):
        super().__init__(adresse, Votes)
        self.cle, self.mot_de_passe, self.db = cle, mot_de_passe, db
        self.verrou = threading.Lock()
        self.limiteur = Limiteur()
        self.derniere_purge = 0.0

    def purger(self):
        """Efface les empreintes IP trop anciennes (le vote, lui, reste compté)."""
        if time.time() - self.derniere_purge < 3600:
            return
        self.derniere_purge = time.time()
        limite = iso(maintenant() - timedelta(days=GARDE_EMPREINTES_JOURS))
        with self.verrou:
            self.db.execute('UPDATE votes SET reseau = NULL, signature = NULL WHERE maj < ? AND reseau IS NOT NULL', (limite,))
            self.db.execute('DELETE FROM historique WHERE quand < ?', (iso(maintenant() - timedelta(days=400)),))


def main():
    descendre_privileges()
    cle, mot_de_passe = charger_secrets()
    serveur = Serveur(('0.0.0.0', PORT), cle, mot_de_passe, ouvrir_base())
    serveur.purger()
    journal(f'Votes prêts sur le port {PORT} ; origines acceptées : {", ".join(sorted(ORIGINES))} ; '
            f'{MAX_PAR_RESEAU} votants max par réseau et par BD')
    serveur.serve_forever()


if __name__ == '__main__':
    main()
