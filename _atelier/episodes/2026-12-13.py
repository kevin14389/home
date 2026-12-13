"""Le roi des forêts (2026-12-13)."""
from decors import *

TITRE = 'Le roi des forêts'
TEXTES = [
    "13 décembre, journée mondiale du chant choral. Dans le salon, à côté du sapin éteint et de l'enceinte connectée posée sur un guéridon, papa lève la main : « Journée du chant choral : on chante en chœur ! ». Fiston, perplexe : « À deux, ça fait une chorale ? »",
    "Papa et fiston chantent ensemble, les yeux fermés : « Mon beau sapin… ». L'enceinte s'allume et répond « Sapin allumé ! » : le sapin brille de toutes ses lumières.",
    "Papa, ravi, chante encore plus fort, les bras en l'air : « …roi des forêêêts ! ». L'enceinte répond « J'appelle le roi des forêts… ». Fiston, surpris, a un point d'interrogation au-dessus de la tête.",
    "« DING DONG ! » La porte d'entrée s'ouvre sur la neige : le sanglier, bonnet rouge sur la tête, est sur le seuil : « Moien ! Le roi des forêts, c'est moi. On chante ? ». Papa reste bouche bée ; fiston applaudit : « À trois, ça fait une chorale ! »",
]

PAPA = (82, 225, 1.5)
FISTON = (188, 265.6, 1.4)
VOIX = '#E3F0FB'   # fond des bulles de l'enceinte


def piece(allume, active):
    return (salon() + sapin_salon(346, 360, 2.0, allume) + gueridon(262, 300)
            + enceinte(262, 300, 1.3, active))


def cases():
    c1 = (piece(False, False)
          + g(papa(bras_d='haut', bras_g='cote', bouche='parle', sourcils='hauts'), *PAPA)
          + g(fiston('cote', 'ouverts', 'plate'), *FISTON)
          + recitatif(12, 12, 376, '13 décembre : journée mondiale du chant choral', 12)
          + bulle(12, 54, 236, ['Journée du chant choral :', 'on chante en chœur !'], (92, 196))
          + bulle(196, 150, 150, ['À deux, ça fait', 'une chorale ?'], (198, 248)))

    c2 = (piece(True, True)
          + etincelles([(300, 226), (392, 252), (386, 318)])
          + g(papa(bras_d='cote', bras_g='cote', yeux='fermes', bouche='parle'), *PAPA)
          + g(fiston('bas', 'fermes', 'ouverte'), *FISTON)
          + note(34, 64, 1.2) + note(118, 82, 1, '#E8473F') + note(200, 70, 1.1, '#5CC98A')
          + bulle_choeur(18, 120, 172, ['Mon beau sapin…'], [(90, 198), (182, 250)], taille=17)
          + bulle(226, 172, 158, ['Sapin allumé !'], (262, 258), fond=VOIX))

    c3 = (piece(True, True)
          + g(papa(bras_d='haut', bras_g='haut', yeux='fermes', bouche='parle', sourcils='hauts'), *PAPA)
          + g(fiston('bas', 'grands', 'plate'), *FISTON)
          + note(26, 48, 1.5) + note(116, 30, 1.3, '#E8473F') + note(206, 52, 1.4, '#5CC98A') + note(160, 76, 1, '#4FA3E0')
          + marque(190, 246, '?', '#4FA3E0', 32)
          + bulle(10, 112, 238, ['…roi des forêêêts !'], (92, 196), taille=19)
          + bulle(226, 160, 164, ["J'appelle le roi", 'des forêts…'], (262, 258), fond=VOIX))

    c4 = (salon(fenetre=(236, 62)) + porte_ouverte(16)
          + g(sanglier(bonnet=True), 84, 372, 3.2, sx=-3.2)
          + g(papa(bras_d='cote', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts'), 330, 225, 1.5)
          + g(fiston('clap', 'etoiles', 'ouverte'), 232, 265.6, 1.4)
          + marque(330, 194, '!', '#E8473F', 30)
          + onomatopee(96, 50, 'DING DONG !', 26, '#E8473F', -6)
          + bulle(12, 74, 180, ['Moien ! Le roi des', "forêts, c'est moi.", 'On chante ?'], (156, 286))
          + bulle(206, 100, 168, ['À trois, ça fait', 'une chorale !'], (236, 248)))
    return [c1, c2, c3, c4]
