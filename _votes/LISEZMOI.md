# Votes 👍 / 👎 des BD

Petit service qui compte les pouces des BD de delatte.lu. Il tourne dans Docker sur le
Raspberry Pi, derrière le proxy inversé du NAS, à l'adresse **https://votes.delatte.lu**.

Tant que cette adresse ne répond pas, les pouces restent cachés sur delatte.lu :
rien ne casse avant l'installation.

## Installation actuelle (13 décembre 2026)

| Élément | Où |
|---|---|
| Conteneur | pile Dockge « votes » : `/home/kevin/docker/votes` sur le Pi (192.168.1.235), port 8787 |
| DNS | Hostinger : `votes` CNAME `kevin143.synology.me` (TTL 300) |
| Proxy inversé (DSM) | `votes.delatte.lu` et `votes.kevin143.synology.me` (secours) → 192.168.1.235:8787, en-tête `X-Real-IP: $remote_addr` |
| Certificats (DSM) | Let's Encrypt « Votes des BD (votes.delatte.lu) » et « Votes des BD (votes.kevin143.synology.me) » |

- Santé : https://votes.delatte.lu/sante doit répondre `"ip_visiteur": "X-Real-IP"`
- Stats : https://votes.delatte.lu/stats (ou votes.kevin143.synology.me/stats si delatte.lu est bloqué),
  nom d'utilisateur au choix, mot de passe affiché dans le journal du conteneur au premier démarrage
  (Dockge ou Dozzle) et gardé dans `donnees/secrets.json`.

## Réinstaller ailleurs

1. Dans le dossier des piles de Dockge :
   ```sh
   mkdir -p ~/docker/votes && cd ~/docker/votes
   curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/votes.py
   curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/compose.yaml
   ```
   puis « Démarrer » la pile dans Dockge.
2. DNS : `votes` en CNAME vers `kevin143.synology.me`.
3. DSM → Panneau de configuration → Portail de connexion → Avancé → Proxy inversé :
   HTTPS votes.delatte.lu:443 → HTTP 192.168.1.235:8787, onglet « En-tête personnalisé » :
   `X-Real-IP` = `$remote_addr` (sans lui, tous les visiteurs ont l'adresse du NAS).
4. DSM → Sécurité → Certificat : Let's Encrypt pour votes.delatte.lu, attribué à la règle.

## Mettre à jour

```sh
cd ~/docker/votes
curl -fsSLO https://raw.githubusercontent.com/kevin14389/home/main/_votes/votes.py
```
puis « Redémarrer » la pile dans Dockge.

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
