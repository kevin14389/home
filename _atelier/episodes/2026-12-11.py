"""Premiers au sommet (2026-12-11)."""
from decors import *

TITRE = 'Premiers au sommet'
TEXTES = [
    "11 décembre, journée internationale de la montagne. Dans la neige, papa, bonnet et sac à dos, montre la colline derrière la maison : « Journée de la montagne : expédition au sommet ! ». Fiston, bras en l'air : « Youpi ! »",
    "Dans la pente enneigée, papa, épuisé et en sueur, s'appuie sur son bâton : « L'oxygène… se fait rare… ». Fiston, déjà plus haut, montre la maison toute proche en contrebas : « Papa, on voit encore la maison ! »",
    'Au sommet, à côté d\'un panneau « Sommet 512 m », papa plante un drapeau, les bras levés : « Premiers au sommet ! ». Fiston applaudit : « Hourra ! »',
    'Un peu plus loin sur le sommet, le sanglier attend à côté de son bonhomme de neige et de son grand drapeau. Papa et fiston restent bouche bée ; le sanglier : « Moien ! Désolé, premier, c\'était moi. »',
]


def cases():
    dos, bretelles = sac_a_dos()
    bon_papa = bonnet_laine()
    bon_fiston = bonnet_laine('#4FA3E0', 16.5, 3, 22)
    gouttes = ('<g transform="translate(0,-5)">' + '<path d="M25 9 Q29 15 25 17.5 Q21 15 25 9 Z" fill="#85B7EB"/>'
               '<path d="M-24 13 Q-21 18 -24 20 Q-27 18 -24 13 Z" fill="#85B7EB"/>') + '</g>'

    c1 = (ext_neige(colline=True)
          + g(dos + papa(bras_d='pointe', bras_g='cote', bouche='parle') + bretelles + bon_papa, 110, 200, 1.5)
          + g(fiston('haut', 'etoiles', 'ouverte') + bon_fiston, 255, 234, 1.45)
          + recitatif(12, 12, 284, '11 décembre : journée de la montagne')
          + bulle(12, 52, 232, ['Journée de la montagne :', 'expédition au sommet !'], (108, 170))
          + bulle(196, 128, 96, ['Youpi !'], (252, 208)))

    maison_bas = '<g transform="translate(6,262) scale(.5) translate(-360,-168)">' + maison(noel=True) + '</g>'
    traces = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2" fill="#C9D6E3"/>'
                     for x, y in [(24, 393), (40, 390), (58, 386), (74, 382), (92, 376), (108, 372)])
    c2 = (pente_neige() + maison_bas + traces
          + g(dos + baton_marche() + papa(bras_d='cote', bras_g='bas', yeux='fatigues', bouche='parle', sourcils='inquiets')
              + bretelles + bon_papa + gouttes, 150, 214, 1.4)
          + g(fiston('cote', 'ouverts', 'ouverte') + bon_fiston, 300, 186, 1.4, sx=-1.4)
          + bulle(12, 70, 150, ["L'oxygène…", 'se fait rare…'], (140, 186))
          + bulle(196, 40, 186, ['Papa, on voit', 'encore la maison !'], (300, 162)))

    c3 = (sommet_neige() + panneau(44, 342, ['SOMMET', '512 m'])
          + drapeau(204, 338, 190, '#4FA3E0', 'soleil')
          + g(dos + papa(bras_d='haut', bras_g='haut', bouche='parle', sourcils='hauts') + bretelles + bon_papa, 150, 183, 1.55)
          + g(fiston('clap', 'etoiles', 'ouverte') + bon_fiston, 300, 220, 1.55)
          + etincelles([(272, 104), (176, 118), (378, 186)])
          + bulle(12, 40, 150, ['Premiers', 'au sommet !'], (138, 152), taille=18)
          + bulle(278, 120, 110, ['Hourra !'], (300, 194)))

    c4 = (sommet_neige()
          + drapeau(112, 340, 100, '#4FA3E0', 'soleil', .7)
          + drapeau(322, 345, 200, '#5CC98A', 'gland', 1.25)
          + bonhomme_neige(368, 352, .85)
          + g(dos + papa(bras_d='cote', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts') + bretelles + bon_papa, 70, 223, 1.2)
          + g(fiston('bas', 'grands', 'ouverte') + bon_fiston, 190, 243, 1.2)
          + g(sanglier(), 300, 337, 2.6)
          + marque(70, 196, '!', '#E8473F', 28) + marque(190, 222, '!', '#E8473F', 28)
          + bulle(110, 128, 205, ['Moien ! Désolé,', "premier, c'était moi."], (236, 266)))
    return [c1, c2, c3, c4]
