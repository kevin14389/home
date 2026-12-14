"""Singe qui peut ! (2026-12-14)."""
from decors import *

TITRE = 'Singe qui peut !'
TEXTES = [
    "Lundi 14 décembre, journée mondiale du singe. Le soir dans le salon, à côté du sapin illuminé et d'une peluche de singe posée sur un guéridon, papa lève la main : « Journée du singe ! Tu sais faire le singe ? ». Fiston, malicieux : « Mieux : je vais te singer ! Je copie tout ! »",
    "Papa s'étire en bâillant, les bras en l'air et les yeux fermés : « Ouaaah… dur, le lundi ! ». Fiston fait exactement pareil : « Ouaaah… dur, le lundi ! »",
    "Papa, les sourcils froncés, pointe le doigt vers fiston : « Arrête de me singer ! ». Fiston pointe le doigt vers papa : « Arrête de me singer ! »",
    "Papa, l'air malin, les yeux fermés et le bras levé : « Et maintenant… je fais mes devoirs ! ». Fiston, les yeux ronds et les bras ballants : « Pouce ! Le singe est en pause. »",
]

PAPA = (150, 225, 1.5)
FISTON = (285, 265.6)   # tourné vers papa (miroir)
QP = (140, 192)         # pointe des bulles de papa
QF = (282, 250)         # pointe des bulles de fiston


def piece():
    return (salon(fenetre=(232, 62)) + sapin_salon(50, 360, 1.6, True)
            + gueridon(360, 300) + peluche_singe(360, 300, 1.25))


def fist(*a):
    return g(fiston(*a), *FISTON, 1.4, sx=-1.4)


def cases():
    c1 = (piece()
          + g(papa(bras_d='coucou', bras_g='cote', bouche='parle', sourcils='hauts'), *PAPA)
          + fist('clap', 'ouverts', 'sourire')
          + recitatif(12, 12, 376, 'Lundi 14 décembre : journée mondiale du singe', 12)
          + bulle(12, 52, 228, ['Journée du singe !', 'Tu sais faire le singe ?'], QP)
          + bulle(224, 118, 156, ['Mieux : je vais', 'te singer !', 'Je copie tout !'], QF))

    c2 = (piece()
          + g(papa(bras_d='haut', bras_g='haut', yeux='fermes', bouche='O'), *PAPA)
          + fist('haut', 'fermes', 'cri')
          + bulle(24, 70, 152, ['Ouaaah…', 'dur, le lundi !'], QP)
          + bulle(224, 128, 152, ['Ouaaah…', 'dur, le lundi !'], QF))

    c3 = (piece()
          + g(papa(bras_d='pointe', bras_g='cote', sourcils='fronces', bouche='parle'), *PAPA)
          + fist('cote', 'ouverts', 'ouverte')
          + bulle(56, 84, 124, ['Arrête de', 'me singer !'], QP)
          + bulle(240, 136, 124, ['Arrête de', 'me singer !'], QF))

    c4 = (piece()
          + g(papa(bras_d='haut', bras_g='cote', yeux='fermes', bouche='sourire', sourcils='hauts'), *PAPA)
          + fist('bas', 'grands', 'plate')
          + bulle(14, 66, 194, ['Et maintenant…', 'je fais mes devoirs !'], QP)
          + bulle(218, 136, 162, ['Pouce ! Le singe', 'est en pause.'], QF))
    return [c1, c2, c3, c4]
