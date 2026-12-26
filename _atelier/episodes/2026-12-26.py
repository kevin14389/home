"""Le jour des restes (2026-12-26)."""
from decors import *

TITRE = 'Le jour des restes'
TEXTES = [
    "Samedi 26 décembre, lendemain de Noël. Dans la cuisine, sur la table couverte d'une nappe rouge à carreaux, il reste un bol plein de choux de Bruxelles et une bûche de Noël au chocolat décorée de houx. Papa montre la table du doigt : « Lendemain de Noël : on finit les restes ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Youpi ! Il reste de la bûche ! »",
    "Papa, les sourcils froncés, montre le bol de choux : « D'abord les choux de Bruxelles ! ». Fiston, les yeux ronds devant la montagne de choux : « Beurk ! Mais on n'est pas à Bruxelles ! »",
    "Papa n'est plus là. Fiston, l'air malin, laisse tomber un chou de Bruxelles vers la nappe : le sanglier, caché sous la table, sort la tête de sous la nappe pour l'attraper. Fiston chuchote : « Psst ! Tu aimes les choux ? ». Le sanglier : « Moien ! Des glands verts ? Miam ! ». Sur la table, le bol est déjà à moitié vide.",
    "Papa est revenu : le bol est vide. Papa, les bras en l'air et les yeux ronds : « Tous les choux ?! Bravo ! ». Fiston, les yeux fermés, du chocolat autour de la bouche et une part de bûche à la main : « Facile ! Tu as dit : “on” finit les restes ! ». Sous la nappe, le sanglier sort la tête, l'air gourmand : « Et maintenant, on passe à la bûche ? »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
FEN = (24, 54)


def fiston_part(yeux='fermes', bouche='sourire'):
    """Fiston qui tient une part de bûche dans la main (bras 'cote'), du chocolat autour de la bouche."""
    return (fiston('cote', yeux, bouche) + part_buche(23.1, 28.5, .85)
            + f'<circle cx="23.1" cy="36" r="3.6" fill="{PEAU}"/>' + chocolat_bouche())


def chou_qui_tombe(x, y):
    """Un chou de Bruxelles qui tombe, avec ses traits de chute au-dessus."""
    return (chou_bruxelles(x, y, 1.25, 20)
            + f'<path d="M{x - 6} {y - 12} L{x - 8} {y - 20} M{x + 1} {y - 13} L{x} {y - 22} M{x + 7} {y - 11} L{x + 7} {y - 18}" '
              'stroke="#888780" stroke-width="1.6" stroke-linecap="round"/>')


def cases():
    # Case 1 : le jour des restes
    c1 = (cuisine(FEN) + table_nappe(124, 270)
          + buche_noel(160, 296, .74) + bol_choux(232, 296, 1.0, 15)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), 322, PY, 1.5, sx=-1.5)
          + g(fiston('haut', 'etoiles', 'ouverte'), 70, FY, 1.4)
          + recitatif(12, 12, 300, 'Samedi 26 décembre : lendemain de Noël', 13)
          + bulle(176, 52, 210, ['Lendemain de Noël :', 'on finit les restes !'], (318, 194))
          + bulle(12, 162, 164, ['Youpi ! Il reste', 'de la bûche !'], (72, 252)))

    # Case 2 : d'abord les choux
    c2 = (cuisine(FEN) + table_nappe(124, 270)
          + buche_noel(160, 296, .74) + bol_choux(232, 296, 1.0, 15)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='fronces'), 322, PY, 1.5, sx=-1.5)
          + g(fiston('bas', 'grands', 'plate'), 70, FY, 1.4)
          + bulle(196, 30, 180, ["D'abord les choux", 'de Bruxelles !'], (318, 194))
          + bulle(12, 160, 164, ['Beurk ! Mais on', "n'est pas à", 'Bruxelles !'], (72, 252)))

    # Case 3 : le complice sous la table
    c3 = (cuisine(FEN)
          + g(sanglier(), 200, SOL, 2.4)
          + table_nappe(172, 340)
          + bol_choux(234, 296, 1.0, 5) + buche_noel(300, 296, .7)
          + g(fiston('cote', 'ouverts', 'sourire'), 78, FY, 1.4)
          + chou_qui_tombe(121, 333)
          + bulle(12, 160, 164, ['Psst ! Tu aimes', 'les choux ?'], (80, 252))
          + bulle(196, 150, 150, ['Moien ! Des', 'glands verts ?', 'Miam !'], (148, 320)))

    # Case 4 : « on », c'est qui ?
    c4 = (cuisine(FEN)
          + g(sanglier(), 180, SOL, 2.4)
          + table_nappe(156, 300)
          + bol_choux(204, 296, 1.0, 0) + buche_noel(264, 296, .7, entamee=True)
          + g(fiston_part(), 58, FY, 1.4)
          + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts'), 340, PY, 1.5, sx=-1.5)
          + bulle(196, 16, 176, ['Tous les choux ?!', 'Bravo !'], (338, 192))
          + bulle(10, 80, 196, ['Facile ! Tu as dit :', '« ON » finit', 'les restes !'], (62, 252))
          + bulle(140, 168, 166, ['Et maintenant, on', 'passe à la bûche ?'], (124, 322)))
    return [c1, c2, c3, c4]
