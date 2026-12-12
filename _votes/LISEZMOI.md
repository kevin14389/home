# Votes 👍 / 👎 des BD

Petit service qui compte les pouces des BD de delatte.lu. Il tourne dans Docker sur le
Raspberry Pi, derrière le proxy inversé du NAS, à l'adresse **https://votes.delatte.lu**.

Tant que cette adresse ne répond pas, les pouces restent cachés sur delatte.lu :
rien ne casse avant l'installation.

## Installer (une fois)

### 1. Le conteneur, sur le Raspberry Pi

Dans un terminal du Pi (Raspberry Pi Connect), dans le dossier des piles de Dockge
(`/opt/stacks` par défaut) :

```sh
sudo mkdir -p /opt/stacks/votes && cd /opt/stacks/votes
sudo curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/votes.py
sudo curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/compose.yaml
sudo docker compose up -d
```

La pile « votes » apparaît ensuite dans Dockge. Au premier démarrage, le journal du
conteneur (Dozzle, ou `sudo docker logs votes`) affiche le **mot de passe de la page de stats**.
Il est aussi gardé dans `donnees/secrets.json`.

Vérifier depuis le Pi : `curl http://localhost:8787/sante` doit répondre `{"ok": true, …}`.

### 2. Le nom de domaine, chez Hostinger

Ajouter `votes.delatte.lu` exactement comme `sites.delatte.lu` (même type d'enregistrement,
même cible).

### 3. Le proxy inversé, sur le NAS (DSM)

Panneau de configuration → Portail de connexion → Avancé → Proxy inversé → Créer :

| | Protocole | Nom d'hôte | Port |
|---|---|---|---|
| Source | HTTPS | votes.delatte.lu | 443 |
| Destination | HTTP | adresse IP du Pi | 8787 |

Onglet **En-tête personnalisé** → Créer : `X-Real-IP` = `$remote_addr`
(sans lui, tous les visiteurs auraient l'adresse du NAS et le plafond par réseau ne marcherait pas).

Puis Sécurité → Certificat : ajouter `votes.delatte.lu` au certificat Let's Encrypt (ou en créer un)
et l'attribuer à cette règle.

### 4. Vérifier

- https://votes.delatte.lu/sante → `"ip_visiteur": "X-Real-IP"`
- https://votes.delatte.lu/stats → demande le mot de passe (nom d'utilisateur : n'importe lequel)
- delatte.lu → ouvrir la BD : les pouces apparaissent sous les cases.

## Mettre à jour

```sh
cd /opt/stacks/votes
sudo curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/votes.py
sudo docker compose restart
```

## Comment on limite à un vote par personne

Sans compte, rien n'est infaillible. Le service empile trois barrières :

1. **Un numéro de votant** aléatoire, écrit au premier vote dans un cookie de votes.delatte.lu
   et dans le stockage local de delatte.lu. Revoter change le vote, ça n'en ajoute pas.
2. **Même réseau + même navigateur = même personne** : une fenêtre privée ou des cookies
   effacés retombent sur le vote déjà donné.
3. **Au plus 3 votants différents par réseau et par BD** (`MAX_PAR_RESEAU`) : assez pour une
   famille sur le même Wi-Fi, trop peu pour voter en boucle avec plusieurs navigateurs.

Ce qui passe encore : changer de réseau (4G puis Wi-Fi, VPN). Deux personnes sur le même Wi-Fi
avec exactement le même téléphone et le même navigateur comptent pour une seule.

Les adresses IP ne sont jamais enregistrées : seulement une empreinte HMAC liée à une BD
(impossible à retourner sans la clé de `donnees/secrets.json`), effacée après 90 jours.
Les votes ne sont acceptés que pour les BD déjà sorties, et seulement depuis delatte.lu.

## Sauvegarde

Tout est dans `donnees/` : `votes.sqlite3` (les votes) et `secrets.json` (la clé et le mot de passe).
