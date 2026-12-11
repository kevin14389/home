# Atelier BD « Chez les Delatte »

Chaque jour, une nouvelle BD de 4 cases paraît sur delatte.lu à 9 h, heure belge. Un petit avion la tire dans le ciel de la carte postale. Un clic ouvre le lecteur, qui a un calendrier pour l'historique.

Ce dossier contient tout pour la dessiner :

- `persos.py` : les personnages et accessoires.
- `decors.py` : les décors.
- `episodes/AAAA-MM-JJ.py` : une BD par jour.
- `fabriquer.py` : exporte les cases et met à jour l'index.

## Les personnages

- **Papa** : barbe brune, pull bleu. Passionné de domotique (Home Assistant) et fier de ses panneaux solaires. Il travaille au Luxembourg, glisse des mots de luxembourgeois et se fait souvent dépasser par ses propres automatisations.
- **Fiston** : cheveux blonds, sweat vert sauge. Il a une logique d'enfant implacable et souvent le dernier mot. On l'appelle toujours « fiston », jamais par un prénom.
- **Le sanglier** : le voisin de la forêt. Malicieux, il fait coucou aux caméras, parle un peu luxembourgeois (« Moien ! ») et vole souvent la vedette dans la dernière case. Il reste toujours gentil.
- **Le décor** : une maison en bardage bois avec panneaux solaires et caméras, et une guirlande à Noël. Autour, un paysage d'Ardenne avec collines, sapins, brouillard et neige.

## Le ton

- Humour doux et familial, compréhensible par tout le monde. La chute arrive dans la case 4.
- Français, phrases courtes : au plus 3 lignes par bulle, environ 26 caractères par ligne.
- Thèmes possibles :
  - la maison connectée qui n'en fait qu'à sa tête ;
  - la météo des Ardennes ;
  - les bouchons de frontalier et les mots luxembourgeois ;
  - l'école et les devoirs ;
  - la cuisine et le poêle à bois ;
  - le jardin et les saisons ;
  - le sanglier qui s'invite.
- Ne jamais refaire un gag déjà paru : lire d'abord les titres et les textes de `bd/episodes.json`.

## Chaque BD part de la date du jour

Le gag naît de ce qui rend ce jour particulier. Cette date doit se voir dans la BD : un récitatif (« 1er avril »), un décor ou une réplique. Chercher dans cet ordre et prendre le premier qui s'applique :

1. **Une date personnelle donnée par la consigne du jour**, par exemple un anniversaire. Ces dates ne s'écrivent jamais dans ce dépôt.
   - Dans la BD, ni prénom, ni âge, ni année de naissance.
   - On fête simplement : gâteau, bougies, cadeau, surprise ratée, le sanglier invité.
2. **Une fête ou tradition de Belgique ou du Luxembourg** :
   - **Hiver** : Nouvel An, galette des rois, Chandeleur, Saint-Valentin, Carnaval, Buergbrennen.
   - **Printemps** : Pâques, poisson d'avril, 1er mai, fête des mères.
   - **Été** : fête des pères, fête nationale luxembourgeoise (23 juin), fête nationale belge (21 juillet), Schueberfouer.
   - **Automne** : rentrée, Halloween, Toussaint, Saint-Martin.
   - **Décembre** : Saint-Nicolas, Noël, Saint-Sylvestre.
   - La veille ou le lendemain d'une grande fête compte aussi.
   - Pour une fête dont la date change chaque année, vérifier cette année-là avec une recherche web.
3. **Une journée mondiale ou internationale du jour**, si elle est amusante et familiale.
4. **Sinon** : la saison, la météo d'Ardenne à cette période, le jour de la semaine (lundi difficile, vendredi soir, week-end), les vacances scolaires.

## Ce qu'on ne fait jamais (le site est public)

- Aucun prénom, nom de famille, adresse, nom d'employeur, plaque ou numéro.
- Rien sur la vie privée réelle : garde de l'enfant, maman de fiston, santé, argent, détails du travail.
- Pas de politique ni de religion. Pas de moquerie envers des personnes réelles ou des groupes. Pas de marques ni de personnages connus.
- Pas de violence, pas de scène qui fait peur.

## Fabriquer la BD d'un jour

1. **Créer le fichier de l'épisode.** Copier un épisode existant vers `_atelier/episodes/AAAA-MM-JJ.py` et le remplir :
   - `TITRE` : court, 2 à 5 mots, au plus 32 caractères et aucun mot de plus de 16 lettres. Il s'affiche sur la banderole de l'avion, à côté des cases ; `fabriquer.py` refuse un titre trop long.
   - `TEXTES` : 4 descriptions, une par case, pour les lecteurs d'écran. Chacune dit ce qu'on voit et reprend les répliques exactes, citées avec « ». Jamais de guillemets droits `"`.
   - `cases()` : renvoie 4 chaînes SVG, des cases de 400 × 400.
2. **Dessiner avec la boîte à outils.** Lire les signatures dans `persos.py` et `decors.py` avant d'écrire.
   - **Personnages, déjà placés et mis à l'échelle** : `g(papa(...), x, y, échelle)`. Papa a les pieds à `y + 98 × échelle` ; fiston à `y + 76 × échelle`.
   - **Papa se dessine toujours avec `papa()`**, jamais en recopiant son dessin : il porte des Converse et ses jambes vont de y = 75 à 98. Dans son repère, la tête est vers (0, 13), les épaules vers y = 35, et la main « cote » vers (±43, 58). Un accessoire qu'il porte (bonnet, sac, bâton…) se place d'après ces repères.
   - **Le sanglier** regarde à gauche, pieds en `y` : `g(sanglier(), x, y_sol, 3.2)`. Avec `sx=-3.2`, il regarde à droite.
   - **Les poses** : bras de papa `bas`, `cote`, `haut`, `coucou`, `pointe`, `tasse`, `tel`, `lampe`, `facepalm` ; yeux `ouverts`, `fermes`, `grands`, `fatigues` ; bouche `sourire`, `O`, `grimace`, `plat`, `parle` ; sourcils `normal`, `hauts`, `fronces`, `inquiets` ; chapeau `nuit` ou `noel` ; `pull='url(#pyj)'` pour le pyjama. Fiston : `bas`, `coucou`, `haut`, `clap`, `cote` ; yeux `ouverts`, `fermes`, `etoiles`, `grands` ; bouche `sourire`, `ouverte`, `cri`, `plate`.
   - **La voiture de papa** est sa BMW gris argent (Série 3 Touring hybride rechargeable) : `voiture(x, y, s, charge=False)` la montre de profil, tournée vers la droite, et `bmw_face(phares=False)` de face, roues en y = 0, avec un appel de phare si `phares=True`. La plaque n'est jamais lisible.
   - **Les bulles** : `bulle(x, y, largeur, ['ligne 1', 'ligne 2'], queue=(qx, qy))`. Largeur ≈ 8,5 × la plus longue ligne + 24. Écrire `&amp;` pour « & ». Sont aussi disponibles `recitatif`, `onomatopee`, `ecran`, `bulle_pensee` et `marque`.
   - **Un nouveau décor ou accessoire** : l'ajouter dans `decors.py` pour le réutiliser plus tard. Ne pas modifier le comportement des fonctions existantes : les anciennes BD en dépendent.
3. **Exporter et produire l'aperçu** : `python3 _atelier/fabriquer.py AAAA-MM-JJ --apercu /tmp/apercu.png`. La commande refuse un épisode mal formé (SVG invalide, textes manquants…).
4. **Regarder l'aperçu et vérifier** :
   - chaque bulle contient tout son texte et ne sort pas de la case ;
   - aucune bulle ne cache un visage ;
   - chaque queue de bulle pointe vers celui qui parle ;
   - les personnages sont entiers, les pieds au sol ;
   - la chute de la case 4 se comprend sans explication.
   Corriger et recommencer, 3 essais au plus.
5. **Si ce n'est toujours pas propre, ne rien publier.** Mieux vaut un jour sans BD qu'une BD cassée.

## Publier

```sh
git add bd/AAAA-MM-JJ bd/episodes.json _atelier
git commit -m "BD du jour : <titre>"
git push origin main
```

La page affiche une BD le jour de sa date, à partir de 9 h, heure belge. Les BD des jours précédents restent dans le calendrier du lecteur.

Pour tester la page à une autre date ou une autre heure : `?date=2026-12-24&h=10`.
