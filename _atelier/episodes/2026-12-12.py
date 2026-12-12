"""Panneaux en chocolat (2026-12-12)."""
from decors import *

TITRE = 'Panneaux en chocolat'
TEXTES = [
    "12 décembre, journée de la maison en pain d'épices. Dans la cuisine, papa montre les morceaux de pain d'épices, le glaçage et le chocolat posés sur la table : « On construit notre maison ! ». Fiston, les yeux qui brillent : « Ouais ! »",
    "La maison en pain d'épices est presque finie, avec son toit, sa guirlande et ses caméras en bonbons. Papa tient le dernier carré de chocolat : « Panneaux solaires en chocolat, caméras en bonbons… ». Fiston la regarde avec des étoiles dans les yeux : « Miam… »",
    "La maison est terminée et brille avec ses six panneaux solaires en chocolat sur le toit. Papa lève le doigt : « Parfaite ! Je vais chercher le téléphone. Pas touche, hein ! ». Fiston, les yeux fermés, l'air sage : « Promis ! »",
    "Papa revient, téléphone en main : sur le toit, il ne reste que les traces de glaçage des panneaux. Papa : « Mes panneaux !! ». Fiston, du chocolat autour de la bouche et un dernier carré à la main : « Tu dis toujours qu'il faut consommer le surplus solaire ! »",
]

FEN = (270, 44)


def cases():
    c1 = (cuisine(FEN) + table_cuisine(214, 410) + pieces_pain_epices(300, 296)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), 72, 225, 1.5)
          + g(fiston('haut', 'etoiles', 'ouverte'), 192, 265.6, 1.4)
          + recitatif(12, 12, 376, "12 décembre : journée de la maison en pain d'épices", 12)
          + bulle(12, 100, 146, ['On construit', 'notre maison !'], (84, 190))
          + bulle(184, 176, 86, ['Ouais !'], (196, 236)))

    c2 = (cuisine(FEN) + table_cuisine(214, 410) + maison_pain_epices(300, 296, 1, panneaux=5)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle'), 72, 225, 1.5)
          + carre_chocolat(150, 272, 1, -12)
          + g(fiston('bas', 'etoiles', 'ouverte'), 192, 265.6, 1.4)
          + bulle(10, 40, 200, ['Panneaux solaires', 'en chocolat, caméras', 'en bonbons…'], (84, 190))
          + bulle(206, 160, 86, ['Miam…'], (200, 248)))

    c3 = (cuisine(FEN) + table_cuisine(214, 410) + maison_pain_epices(300, 296, 1)
          + etincelles([(226, 200), (374, 214), (354, 172)])
          + g(papa(bras_d='coucou', bras_g='cote', bouche='parle', sourcils='fronces'), 72, 225, 1.5)
          + g(fiston('bas', 'fermes', 'sourire'), 192, 265.6, 1.4)
          + bulle(10, 34, 216, ['Parfaite ! Je vais', 'chercher le téléphone.', 'Pas touche, hein !'], (84, 190))
          + bulle(150, 172, 100, ['Promis !'], (192, 246)))

    c4 = (cuisine(FEN) + table_cuisine(214, 410) + maison_pain_epices(300, 296, 1, mangee=True)
          + g(papa(bras_d='tel', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts'), 72, 225, 1.5)
          + g(fiston('cote', 'ouverts', 'sourire') + chocolat_bouche(), 192, 265.6, 1.4)
          + carre_chocolat(227, 312, .9, -18)
          + marque(134, 214, '!', '#E8473F', 30)
          + bulle(10, 118, 148, ['Mes panneaux !!'], (72, 192))
          + bulle(176, 30, 206, ["Tu dis toujours qu'il", 'faut consommer le', 'surplus solaire !'], (198, 252)))
    return [c1, c2, c3, c4]
