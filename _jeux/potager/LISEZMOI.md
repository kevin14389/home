# Le potager des Delatte

Deuxième jeu de jeux.delatte.lu : un potager où l'on plante, arrose, récolte et vend ses légumes.
Ils poussent en temps réel, même quand on n'est pas là. Adresse : **https://jeux.delatte.lu/potager/**

## Les fichiers

| Fichier | Où il va sur le Pi | Rôle |
|---|---|---|
| `index.html` | `~/docker/jeux-delatte/site/potager/index.html` | Le jeu (une seule page, sans rien d'extérieur) |
| `potager.py` | `~/docker/jeux-delatte/api/potager.py` | Le serveur du jeu (Python + SQLite, base `donnees/potager.db`) |
| `installer.py` | à lancer depuis `~/docker/jeux-delatte` | Installe ou met à jour les deux fichiers ci-dessus |

## Installer ou mettre à jour

Dans un terminal du Pi :

```sh
cd ~/docker/jeux-delatte
curl -fsSL https://raw.githubusercontent.com/kevin14389/home/main/_jeux/potager/installer.py -o /tmp/installer-potager.py
python3 /tmp/installer-potager.py main
```

Puis dans Dockge, pile **jeux-delatte** : « Mettre à jour » (la première fois, pour créer le conteneur
`jeux-potager`), puis « Redémarrer » (le nginx relit sa configuration). Pour une simple mise à jour du jeu
(`index.html`), rien à redémarrer ; pour `potager.py`, « Redémarrer » suffit.

La première fois, l'installateur garde une copie de ce qu'il modifie : `compose.avant-potager.yaml`,
`default.avant-potager.conf` et `index.avant-potager.html`.

## Les règles

- Tout se décide sur le serveur : on ne peut pas tricher en avançant l'horloge du téléphone.
- Le joueur est le même que pour les autres jeux (clé `jeux-joueur` du navigateur) : même pseudo partout.
- Les légumes ne poussent que quand la terre est humide : arrosoir (6 h, 10 h avec le grand arrosoir),
  ou vraie pluie à Louftémont (Open-Meteo, relevée toutes les 10 minutes ; la terre reste humide 3 h).
- Radis 30 min, salades 2 h, carottes 4 h, pommes de terre 6 h, tomates 8 h, potiron 24 h.
- L'argent ne vient que du marché ; les prix changent chaque matin (de 0,75 à 1,35 fois le prix de base).
- À 3 h du matin, un sanglier mange un bac de légumes mûrs, sauf si le potager a une clôture.
- 6 bacs au départ, jusqu'à 16 : 150, 250, 400, 600, 900, 1 300, 1 800, 2 400, 3 100 et 4 000 pièces.
- Classement : pièces gagnées au marché ce mois-ci (remis à zéro le 1er) et depuis toujours.
