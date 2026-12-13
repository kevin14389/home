#!/usr/bin/env python3
"""Ajoute un écran « Règles » à « Sangliers en vue ! » (jeux.delatte.lu/tower-defense/).

À lancer depuis ~/docker/jeux-delatte, en tant que kevin :
    python3 regles-tower-defense.py
Garde d'abord une copie : tower-defense.avant-regles.html. Rien à redémarrer (fichier statique).
Les chiffres viennent des constantes du jeu (BETES, TOURS, AVION, POINTS, NIVEAUX, calcul des étoiles).
"""
import os, shutil, sys

FICHIER = 'site/tower-defense/index.html'
COPIE = 'tower-defense.avant-regles.html'

CSS = ('.regles-jeu{text-align:left;max-height:min(58vh,520px);overflow:auto;margin:10px 0 4px;padding-right:6px;font-size:.9rem;line-height:1.45}'
       '.regles-jeu h2{font-size:1rem;margin:14px 0 4px;color:#27500A}.regles-jeu h2:first-child{margin-top:0}'
       '.regles-jeu ul{padding-left:1.15rem;margin:0}.regles-jeu li{margin:3px 0}.regles-jeu p{margin:4px 0}\n')

ECRAN = r'''function ecranRegles() {
  ecran(`<h1>Les règles</h1><p class="sous">Défends le potager des Delatte&#8239;!</p>
    <div class="regles-jeu">
      <h2>Le but</h2>
      <p>Les bêtes suivent le chemin jusqu’au potager. Pose des défenses pour leur faire peur et les renvoyer au bois avant qu’elles ne croquent tes 20 carottes. Tiens les 15 vagues et le potager est sauvé.</p>
      <h2>Les chamallows</h2>
      <ul>
        <li>C’est la monnaie du jeu. Tu commences avec 150 chamallows (170 la nuit, 190 l’hiver).</li>
        <li>Chaque bête renvoyée au bois en rapporte&#8239;: marcassin 5, sanglier 8, renard 9, laie 18, chef de harde 100.</li>
        <li>Revendre une défense rend 70 % de ce qu’elle a coûté.</li>
      </ul>
      <h2>Les défenses</h2>
      <p>Pose-les sur les ronds blancs. Touche une défense posée pour l’améliorer (2 fois) ou la revendre.</p>
      <ul>
        <li><b>Épouvantail</b> (45, puis 55 et 85)&#8239;: fait peur à tout ce qui passe autour de lui. Les renards, rusés, ont moins peur.</li>
        <li><b>Feu de camp</b> (60, puis 60 et 90)&#8239;: sa fumée ralentit les bêtes et les décourage peu à peu.</li>
        <li><b>Tracteur</b> (90, puis 90 et 130)&#8239;: fonce sur la bête la plus avancée et la repousse en arrière.</li>
        <li><b>Hugo</b> (120, puis 110 et 160)&#8239;: vise de loin avec son rayon de lune.</li>
        <li><b>L’avion de papa</b> (gratuit)&#8239;: quand il est prêt, appelle-le&#8239;: il arrose les bêtes là où elles sont le plus nombreuses et les ralentit. Il se recharge en 40 secondes.</li>
      </ul>
      <h2>Les bêtes</h2>
      <ul>
        <li><b>Marcassin</b>&#8239;: rapide mais peureux. Croque 1 carotte.</li>
        <li><b>Sanglier</b>&#8239;: croque 1 carotte.</li>
        <li><b>Renard</b>&#8239;: le plus rapide, et rusé. Croque 1 carotte.</li>
        <li><b>Laie</b>&#8239;: lente mais costaude. Croque 2 carottes.</li>
        <li><b>Chef de harde</b>&#8239;: énorme et très lent. Croque 6 carottes.</li>
      </ul>
      <h2>Les points (pour le Top 10)</h2>
      <ul>
        <li>Chaque bête renvoyée au bois&#8239;: 10 fois ce qu’elle rapporte (marcassin 50, sanglier 80, renard 90, laie 180, chef de harde 1&#8239;000).</li>
        <li>Chaque vague repoussée&#8239;: 50 fois son numéro (la 15<sup>e</sup> vaut 750).</li>
        <li>Lancer la vague suivante sans attendre&#8239;: 10 points par seconde gagnée, jusqu’à 150.</li>
        <li>Potager sauvé&#8239;: 1&#8239;000 points, plus 100 par carotte restante.</li>
        <li>Le serveur vérifie que chaque score est possible avant de l’inscrire au Top 10.</li>
      </ul>
      <h2>Les étoiles</h2>
      <p>Potager sauvé&#8239;: 1 étoile. Avec au moins 10 carottes&#8239;: 2 étoiles. Avec au moins 18&#8239;: 3 étoiles.</p>
      <h2>Les niveaux</h2>
      <p>Le potager, puis La nuit des sangliers (des bêtes plus costaudes et plus nombreuses), puis L’hiver (ça glisse&#8239;: elles vont encore plus vite). Chaque niveau se débloque en gagnant le précédent, et chacun a son Top 10.</p>
      <h2>Astuces</h2>
      <p>Le bouton ×1 accélère la partie (×2, ×3). Sur ordinateur&#8239;: 1 à 4 pour les défenses, A pour l’avion, barre d’espace pour lancer la vague, V pour la vitesse, P pour la pause, S pour le son.</p>
    </div>
    <div class="actions"><button class="btn btn-bleu" data-ecran="retour-regles">Retour</button></div>`);
}
'''


def main():
    if not os.path.exists(FICHIER):
        sys.exit('À lancer depuis ~/docker/jeux-delatte')
    t = open(FICHIER, encoding='utf-8').read()
    if 'function ecranRegles' in t:
        # Déjà installées : on remplace seulement le texte des règles
        debut, fin = t.index('function ecranRegles() {'), t.index('function ecranFin(')
        tmp = FICHIER + '.tmp'
        open(tmp, 'w', encoding='utf-8').write(t[:debut] + ECRAN + t[fin:])
        os.replace(tmp, FICHIER)
        print('Règles mises à jour.')
        return
    remplacements = [
        ('Top 10</button></p>', 'Top 10</button><button class="btn btn-clair" data-ecran="regles">Règles</button></p>'),
        ("else if (act === 'retour') (retourClassement || menu)();",
         "else if (act === 'regles') ecranRegles();\n    else if (act === 'retour-regles') menu();\n    else if (act === 'retour') (retourClassement || menu)();"),
        ('function ecranFin(', ECRAN + 'function ecranFin('),
        ('</style>', CSS + '</style>'),
    ]
    for avant, apres in remplacements:
        if t.count(avant) != 1:
            sys.exit(f'Repère introuvable ou en double ({avant[:40]}…) : rien n’est changé.')
        t = t.replace(avant, apres)
    shutil.copy2(FICHIER, COPIE)
    tmp = FICHIER + '.tmp'
    open(tmp, 'w', encoding='utf-8').write(t)
    os.replace(tmp, FICHIER)
    print(f'Règles ajoutées (copie d’avant : {COPIE}).')


if __name__ == '__main__':
    main()
