"""Quatre bougies (2026-12-20)."""
from decors import *

TITRE = 'Quatre bougies'
TEXTES = [
    "Dimanche 20 décembre, quatrième dimanche de l'Avent. Dans la cuisine, une couronne de sapin est posée sur la table, avec trois bougies allumées. Papa approche une grande allumette de la dernière : « Quatrième dimanche : quatrième bougie ! ». Fiston, les yeux ronds : « Quatre bougies ? Qui a quatre ans ? »",
    "Les quatre bougies brillent. Papa, ravi : « Personne ! Ça veut dire que Noël, c'est vendredi ! ». Fiston n'écoute plus : les yeux fermés et les joues gonflées, il pense très fort à un gros gâteau.",
    "« PFFFOUUU ! » Fiston souffle les quatre bougies d'un seul coup. Papa, tout décoiffé, les yeux ronds : « Non ! Celles-là, ça ne se souffle pas ! »",
    "Le sanglier arrive, un bonnet rouge sur la tête et un énorme gâteau aux glands sur le dos : « Moien ! J'ai vu quatre bougies : voilà le gâteau ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Un gâteau ! Mon vœu est exaucé ! ». Papa reste bouche bée, sa couronne éteinte et toute fumante dans les mains.",
]

FEN = (24, 54)
PAPA = (318, 225, 1.5)      # tourné vers la table (miroir)
FISTON = (74, 265.6, 1.4)
QP = (312, 194)             # pointe des bulles de papa
QF = (78, 250)              # pointe des bulles de fiston


def piece(allumees, fumee=False):
    return cuisine(FEN) + table_cuisine(130, 246) + couronne_avent(188, 296, 1.08, allumees, fumee)


def pap(**k):
    return g(papa(**k), PAPA[0], PAPA[1], PAPA[2], sx=-PAPA[2])


def cases():
    c1 = (piece(3)
          + allumette(249, 275, 226, 236)
          + pap(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts')
          + g(fiston('bas', 'grands', 'plate'), *FISTON)
          + recitatif(12, 12, 376, "20 décembre : quatrième dimanche de l'Avent", 12)
          + bulle(176, 62, 210, ['Quatrième dimanche :', 'quatrième bougie !'], QP)
          + bulle(10, 172, 148, ['Quatre bougies ?', 'Qui a quatre ans ?'], QF))

    c2 = (piece(4)
          + pap(bras_d='bas', bras_g='haut', yeux='fermes', bouche='parle', sourcils='hauts')
          + g(fiston('bas', 'fermes', 'plate') + joues_gonflees(), *FISTON)
          + bulle(168, 40, 220, ['Personne ! Ça veut dire', "que Noël, c'est vendredi !"], QP)
          + bulle_pensee(66, 198, 52, 32, (74, 262)) + gateau(66, 221, .68))

    c3 = (piece(0, True)
          + rafale(84, 297, 176, 258)
          + pap(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='inquiets', ebouriffe=True)
          + g(fiston('bas', 'fermes', 'plate') + joues_gonflees(True), *FISTON)
          + onomatopee(118, 206, 'PFFFOUUU !', 34, '#4FA3E0', -6)
          + bulle(182, 48, 204, ['Non ! Celles-là,', 'ça ne se souffle pas !'], (314, 180)))

    c4 = (cuisine((252, 26))
          + g(sanglier(bonnet=True), 84, 372, 3.2, sx=-3.2) + gateau(62, 309, 1.05)
          + g(fiston('haut', 'etoiles', 'ouverte'), 228, 265.6, 1.4)
          + g(papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts'), 330, 225, 1.5)
          + couronne_avent(330, 341, .92, 0, True)
          + f'<circle cx="288" cy="329" r="6.5" fill="{PEAU}"/><circle cx="372" cy="329" r="6.5" fill="{PEAU}"/>'
          + bulle(14, 92, 172, ["Moien ! J'ai vu", 'quatre bougies :', 'voilà le gâteau !'], (150, 294))
          + bulle(208, 132, 166, ['Un gâteau ! Mon', 'vœu est exaucé !'], (230, 250)))
    return [c1, c2, c3, c4]
