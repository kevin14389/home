"""Thé ou été ? (2026-12-15)."""
from decors import *

TITRE = 'Thé ou été ?'
TEXTES = [
    "Mardi 15 décembre, journée internationale du thé. Dans la cuisine, à côté de la table où attendent la théière, une tasse et la boîte à thé, papa lève sa tasse : « Aujourd'hui, c'est la journée du thé ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Une journée d'été ?! Youpi ! »",
    "Dehors, il neige. Fiston, lunettes de soleil sur le nez et bouée autour de la taille, se tient les bras en l'air sur une serviette de plage étalée dans la neige, à côté de son seau : « Vive l'été ! ». Papa, sa tasse à la main, les yeux ronds : « J'ai dit : du THÉ ! Pas d'été ! Il neige ! »",
    "De retour dans la cuisine, fiston est emmitouflé dans un plaid, une tasse de thé fumante entre les mains. Par la fenêtre, on voit la bouée et le seau oubliés dans la neige. Papa, la théière à la main : « Voilà un vrai thé, bien chaud ! ». Fiston, les yeux fermés : « Mmmh… Finalement, l'hiver, c'est bien aussi. »",
    "Dehors, le sanglier s'est installé sur la serviette de plage, avec les lunettes de soleil et la bouée, à côté du seau et d'un château de neige. Papa, la théière à la main, reste bouche bée ; fiston, emmitouflé dans son plaid, éclate de rire. Le sanglier : « Moien ! Un thé glacé, s'il vous plaît ! »",
]

FEN = (270, 44)
PAPA_IN = (82, 225, 1.5)
FISTON_IN = (200, 265.6, 1.4)


def theiere_en_main(px, py, ps, s=.9, couleur='#4FA3E0'):
    """Théière tenue par la main droite de papa (bras_d='cote'), papa dessiné en (px, py, ps)."""
    mx, my = px + 43 * ps, py + 58 * ps
    return theiere(mx + 24 * s, my + 16 * s, s, couleur, miroir=True)


def cases():
    table = table_cuisine(240, 410) + theiere(292, 296, 1.05, vapeur=True) + tasse_the(338, 296, 1.1, vapeur=False) + boite_the(382, 296, 1)
    c1 = (cuisine(FEN) + table
          + g(papa(bras_d='tasse', bras_g='cote', bouche='parle', sourcils='hauts') + sachet_the_papa(), *PAPA_IN)
          + g(fiston('haut', 'etoiles', 'ouverte'), *FISTON_IN)
          + recitatif(12, 12, 376, 'Mardi 15 décembre : journée internationale du thé', 12)
          + bulle(12, 52, 190, ["Aujourd'hui, c'est", 'la journée du thé !'], (92, 196))
          + bulle(176, 150, 196, ["Une journée d'été ?!", 'Youpi !'], (212, 248)))

    ar, av = bouee()
    c2 = (ext_neige() + serviette(262, 382, 124) + seau(352, 384, .95)
          + g(papa(bras_d='tasse', bras_g='cote', yeux='grands', bouche='parle', sourcils='inquiets') + sachet_the_papa(), 86, 225, 1.5)
          + g(ar + fiston('haut', 'ouverts', 'ouverte') + av + lunettes_soleil(), 258, 265.6, 1.4)
          + flocons(46, 8)
          + bulle(12, 34, 206, ["J'ai dit : du THÉ !", "Pas d'été ! Il neige !"], (96, 196))
          + bulle(238, 168, 134, ["Vive l'été !"], (262, 250)))

    vue = ('<ellipse cx="300" cy="118" rx="11" ry="3.6" fill="none" stroke="#E8473F" stroke-width="3.4"/>'
           '<ellipse cx="300" cy="118" rx="11" ry="3.6" fill="none" stroke="#F7F5EF" stroke-width="3.4" stroke-dasharray="4 4"/>'
           + seau(352, 120, .5))
    c3 = (cuisine(FEN) + vue + table_cuisine(240, 410) + boite_the(382, 296, 1)
          + theiere_en_main(*PAPA_IN)
          + g(papa(bras_d='cote', bras_g='cote', bouche='parle'), *PAPA_IN)
          + g(fiston('clap', 'fermes', 'sourire') + couverture(), 234, 265.6, 1.4)
          + bulle(12, 52, 180, ['Voilà un vrai thé,', 'bien chaud !'], (92, 196))
          + bulle(182, 144, 196, ['Mmmh… Finalement,', "l'hiver, c'est bien", 'aussi.'], (238, 250)))

    ar, av = bouee_sanglier()
    c4 = (ext_neige() + serviette(308, 384, 150) + chateau_neige(380, 344, .75)
          + theiere_en_main(70, 235, 1.4, .8)
          + g(papa(bras_d='cote', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts'), 70, 235, 1.4)
          + g(fiston('clap', 'fermes', 'ouverte') + couverture(), 200, 273.2, 1.3)
          + g(ar + sanglier() + av + lunettes_sanglier(), 318, 374, 2.6)
          + seau(384, 394, .8)
          + bulle(208, 150, 172, ['Moien !', 'Un thé glacé,', "s'il vous plaît !"], (262, 300)))
    return [c1, c2, c3, c4]
