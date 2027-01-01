"""Plus de chocolat ! (2027-01-01)."""
from decors import *

TITRE = 'Plus de chocolat !'
TEXTES = [
    "Vendredi 1er janvier 2027, jour de l'An. Le matin dans la cuisine, à côté de l'éphéméride accrochée au mur, qui affiche « 1 JANV », un ballotin de pralines fermé par un ruban rouge attend sur la table. Papa, les yeux encore fatigués, tient sa tasse de café : « Bonne année ! C'est l'heure des bonnes résolutions ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « J'en ai une : plus de chocolat ! »",
    "Papa, les yeux fermés et tout ému, lève la main : « Plus de chocolat ? Quelle volonté ! Bravo, fiston ! ». Fiston, les yeux fermés, l'air sage : « C'est décidé ! Dès maintenant ! »",
    "Dix minutes plus tard. Le ballotin est ouvert sur la table et il n'y reste plus que deux pralines au milieu des caissettes vides. Fiston, du chocolat autour de la bouche et une praline à la main, l'air ravi : « Je la tiens : PLUS de chocolat. Beaucoup plus ! ». Papa, les bras en l'air et les yeux ronds : « Hé ! Et ta résolution ?! »",
    "Le sanglier est entré dans la cuisine : devant lui, le ballotin est vide et des caissettes traînent par terre. Du chocolat autour du groin, il lance : « Moien ! Je t'aide : plus de chocolat du tout ! ». Fiston, les bras en l'air et les yeux ronds, pousse un cri : « Mon chocolat ! ». Papa, les yeux fermés, rit de bon cœur : « Ça, c'est de la volonté ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PS, FS = 1.5, 1.4
PX, FX = 86, 200
FEN = (270, 52)
TABLE = (236, 410)
BX = 340                 # ballotin posé sur la table


def piece():
    """La cuisine du matin du jour de l'An, avec l'éphéméride au 1er janvier et la table."""
    return cuisine(fenetre=FEN) + calendrier_mural(206, 98, '1', 'JANV') + table_cuisine(*TABLE)


def cases():
    # Case 1 : les bonnes résolutions
    c1 = (piece() + ballotin(BX, 296, 1.1, ferme=True)
          + g(papa(bras_d='tasse', bras_g='cote', yeux='fatigues', bouche='parle', sourcils='hauts'), PX, PY, PS)
          + g(fiston('haut', 'etoiles', 'ouverte'), FX, FY, FS)
          + recitatif(12, 12, 318, "Vendredi 1er janvier 2027 : jour de l'An", 13)
          + bulle(12, 48, 180, ["Bonne année ! C'est", "l'heure des bonnes", 'résolutions !'], (96, 200))
          + bulle(150, 172, 178, ["J'en ai une :", 'plus de chocolat !'], (204, 252)))

    # Case 2 : quelle volonté
    c2 = (piece() + ballotin(BX, 296, 1.1, ferme=True)
          + g(papa(bras_d='coucou', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts'), PX, PY, PS)
          + g(fiston('bas', 'fermes', 'sourire'), FX, FY, FS)
          + bulle(12, 40, 180, ['Plus de chocolat ?', 'Quelle volonté !', 'Bravo, fiston !'], (96, 200))
          + bulle(176, 174, 152, ["C'est décidé !", 'Dès maintenant !'], (204, 252)))

    # Case 3 : plus de chocolat, beaucoup plus
    f3 = 250
    c3 = (piece() + ballotin(BX, 296, 1.1, ferme=False, reste=2)
          + caissette(276, 296, 1) + caissette(300, 296, .9)
          + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts'), PX, PY, PS)
          + g(fiston('cote', 'fermes', 'sourire') + chocolat_bouche(), f3, FY, FS, sx=-FS)
          + praline(f3 - 23.1 * FS, FY + 36 * FS - 3, 1.1, '#5A3317')
          + recitatif(12, 12, 190, 'Dix minutes plus tard…', 13)
          + bulle(12, 110, 172, ['Hé ! Et ta', 'résolution ?!'], (92, 198))
          + bulle(196, 160, 168, ['Je la tiens :', 'PLUS de chocolat.', 'Beaucoup plus !'], (252, 252)))

    # Case 4 : le sanglier aide à tenir la résolution
    sx4, ss = 272, 2.9
    c4 = (piece()
          + g(papa(bras_d='cote', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts'), PX - 10, PY, PS)
          + ballotin(150, SOL, .9, ferme=False, reste=0)
          + caissette(214, 384, .9, -12) + caissette(120, 390, .85, 20) + caissette(330, 386, .9, 8)
          + g(sanglier() + chocolat_groin(), sx4, SOL, ss)
          + g(fiston('haut', 'grands', 'cri'), 362, FY, FS, sx=-FS)
          + bulle(10, 96, 150, ["Ça, c'est de", 'la volonté !'], (80, 198))
          + bulle(150, 178, 178, ["Moien ! Je t'aide :", 'plus de chocolat', 'du tout !'], (206, 300))
          + bulle(256, 110, 136, ['Mon chocolat !'], (356, 254), cri=True))
    return [c1, c2, c3, c4]
