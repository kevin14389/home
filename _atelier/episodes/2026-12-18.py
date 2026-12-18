"""Le concours de pulls (2026-12-18)."""
from decors import *

TITRE = 'Le concours de pulls'
TEXTES = [
    "Vendredi 18 décembre, journée du pull de Noël. Dans le salon, à côté du sapin illuminé, fiston, en pull rouge décoré d'un sapin, lève les bras : « Concours du pull le plus moche ! ». Papa, dans son pull bleu de tous les jours, montre une boîte en carton marquée « MON PULL », d'où dépasse une guirlande : « Le mien a 200 ampoules. Je vais gagner ! »",
    "La porte d'entrée s'ouvre sur la neige : le sanglier arrive dans un pull à rayures criardes, couvert de pompons : « Moien ! Je participe ! Tricoté par ma mamie ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Waouh ! Quelle horreur ! Bravo ! »",
    "Papa, toujours en pull bleu, la main sur sa boîte encore fermée : « Attendez ! Je vais enfiler le mien ! ». Fiston, une feuille de notes à la main, à côté du sanglier : « Trop tard ! Le jury a déjà voté ! »",
    "« TADAM ! » Sous une pluie de confettis, fiston tend une coupe dorée à papa : « Premier prix : le pull de papa ! ». Papa, une cocarde « 1er » épinglée sur son pull bleu, les yeux ronds, à côté de sa boîte toujours fermée : « Mais… c'est mon pull de tous les jours ! »",
]

SOL = 372


def boite_sur_gueridon(x):
    return gueridon(x, 320, SOL) + carton_pull(x, 320, .95)


def sanglier_pull(**kw):
    return sanglier(**kw) + pull_sanglier()


def cases():
    # Case 1 : au salon, papa est sûr de gagner
    c1 = (salon(fenetre=(272, 146)) + sapin_salon(44, 360, 1.6, True) + boite_sur_gueridon(350)
          + g(papa(bras_d='pointe', bras_g='cote', yeux='fermes', bouche='sourire', sourcils='hauts'), 238, 225, 1.5)
          + g(fiston_pull_noel('haut', 'ouverts', 'ouverte'), 130, 265.6, 1.4)
          + recitatif(12, 12, 376, 'Vendredi 18 décembre : journée du pull de Noël', 12.5)
          + bulle(14, 56, 172, ['Concours du pull', 'le plus moche !'], (126, 246))
          + bulle(176, 104, 214, ['Le mien a 200 ampoules.', 'Je vais gagner !'], (238, 194)))

    # Case 2 : le sanglier s'inscrit au concours
    c2 = (salon(fenetre=(258, 62)) + porte_ouverte(22)
          + g(sanglier_pull(), 104, SOL, 3.8, sx=-3.8)
          + g(fiston_pull_noel('haut', 'etoiles', 'ouverte'), 306, 265.6, 1.4)
          + bulle(14, 70, 212, ['Moien ! Je participe !', 'Tricoté par ma mamie !'], (172, 266))
          + bulle(216, 136, 172, ['Waouh ! Quelle', 'horreur ! Bravo !'], (304, 246)))

    # Case 3 : papa veut enfiler son pull, mais le jury a voté
    c3 = (salon(fenetre=(96, 62)) + boite_sur_gueridon(356)
          + g(sanglier_pull(), 62, SOL, 3, sx=-3)
          + g(papa(bras_d='pointe', bras_g='haut', yeux='grands', bouche='parle', sourcils='inquiets'), 284, 225, 1.5)
          + lettre(214, 292, 26, 32, angle=8, par_avion=False)
          + g(fiston_pull_noel('cote', 'fermes', 'sourire'), 194, 265.6, 1.4)
          + bulle(204, 30, 184, ['Attendez ! Je vais', 'enfiler le mien !'], (284, 194))
          + bulle(14, 122, 190, ['Trop tard ! Le jury', 'a déjà voté !'], (188, 246)))

    # Case 4 : le gagnant n'a même pas ouvert sa boîte
    c4 = (salon(fenetre=None) + confettis(46) + boite_sur_gueridon(356)
          + g(sanglier_pull(), 55, SOL, 2.7, sx=-2.7)
          + g(papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts') + cocarde(10, 49, .95), 278, 225, 1.5)
          + g(fiston_pull_noel('cote', 'etoiles', 'ouverte'), 168, 265.6, 1.4)
          + trophee(210, 322, 1.05) + f'<circle cx="201" cy="316" r="5" fill="{PEAU}"/>'
          + onomatopee(92, 48, 'TADAM !', 34, '#E8473F', -7)
          + bulle(12, 76, 172, ['Premier prix :', 'le pull de papa !'], (162, 246))
          + bulle(194, 124, 198, ["Mais… c'est mon pull", 'de tous les jours !'], (278, 194)))
    return [c1, c2, c3, c4]
