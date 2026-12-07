"""Gudde Moien (2026-12-10)."""
from decors import *

TITRE = 'Gudde Moien'
TEXTES = [
    "Un matin dehors. Papa : « Leçon de luxembourgeois ! Bonjour, c'est Moien. ». Fiston répète : « Moien ! »",
    "Papa : « Et merci, c'est Merci villmools. ». Fiston, perplexe : « Merci… vill-quoi ? »",
    'Papa : « Et les beignets de pommes de terre, ce sont des Gromperekichelcher. ». Fiston a des étoiles dans les yeux et rêve de beignets.',
    "Le lendemain, le sanglier passe et dit « Moien ! ». Fiston crie, bras en l'air : « GROMPEREKICHELCHER ! ». Papa se tape le front : « Il n'a retenu que celui-là… »",
]


def cases():
    c1 = (ext_matin() + g(papa(bras_d='pointe', bras_g='cote', bouche='parle'), 115, 250, 1.45)
          + g(fiston('bas', 'ouverts', 'ouverte'), 285, 275, 1.45)
          + bulle(12, 16, 262, ['Leçon de luxembourgeois !', 'Bonjour, c\'est « Moien ».'], (112, 234))
          + bulle(246, 150, 110, ['Moien !'], (284, 262)))
    c2 = (ext_matin() + g(papa(bras_d='cote', bras_g='cote', bouche='parle'), 115, 250, 1.45)
          + g(fiston('bas', 'ouverts', 'plate'), 285, 275, 1.45)
          + marque(318, 262, '?', '#2C2C2A', 30)
          + bulle(12, 16, 236, ['Et merci, c\'est', '« Merci villmools ».'], (112, 234))
          + bulle(196, 150, 194, ['Merci… vill-quoi ?'], (282, 262)))
    c3 = (ext_matin() + g(papa(bras_d='pointe', bras_g='cote', bouche='parle'), 115, 250, 1.45)
          + g(fiston('haut', 'etoiles', 'ouverte'), 285, 275, 1.45)
          + etincelles([(240, 270), (334, 262), (322, 312)])
          + bulle_pensee(318, 176, 66, 34, (292, 258)) + gromperekichelcher(318, 176)
          + bulle(10, 12, 300, ['Et les beignets de pommes', 'de terre, ce sont des', '« Gromperekichelcher ».'], (112, 234)))
    c4 = (ext_matin() + g(papa(bras_d='facepalm', bras_g='cote', bouche='plat'), 80, 255, 1.4)
          + g(fiston('haut', 'fermes', 'cri'), 205, 268, 1.5)
          + g(sanglier(), 340, 374, 2.6)
          + recitatif(12, 12, 132, 'Le lendemain')
          + bulle(286, 40, 104, ['Moien !'], (304, 304))
          + bulle(34, 104, 266, ['GROMPEREKICHELCHER !'], (206, 254), taille=19, cri=True)
          + bulle(8, 172, 168, ["Il n'a retenu que", 'celui-là…'], (82, 240)))
    return [c1, c2, c3, c4]
