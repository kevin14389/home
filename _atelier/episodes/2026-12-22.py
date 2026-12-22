"""Échange de biscuits (2026-12-22)."""
from decors import *

TITRE = 'Échange de biscuits'
TEXTES = [
    "Mardi 22 décembre, journée de l'échange de biscuits. Dans la cuisine, une assiette de biscuits tout chauds, découpés en forme de sanglier, fume sur la table. Papa la montre du doigt : « Biscuits tout chauds pour l'échange avec le voisin ! ». Fiston brandit fièrement un des biscuits : « En forme de sanglier, comme lui ! »",
    "Dehors, dans la neige, au bord de la forêt, fiston tend l'assiette de biscuits au sanglier : « Pour toi : des biscuits sangliers ! ». Papa sourit derrière lui. Le sanglier, ravi : « Moien ! Que je suis beau ! Moi aussi, j'ai fait des biscuits ! »",
    "Le sanglier présente l'assiette posée sur son dos : des biscuits ronds en forme de tête de papa, avec les cheveux et la barbe en chocolat. Papa, les bras en l'air et les yeux ronds : « Des biscuits… en forme de moi ?! ». Le sanglier : « Échange : des papas contre des sangliers ! ». Fiston, son assiette à la main, ouvre de grands yeux.",
    "L'échange est fait. Fiston, les yeux fermés et du chocolat autour de la bouche, tient l'assiette de biscuits-papas, dont un déjà croqué : « Miam ! Papa, je te préfère en biscuit ! ». Papa, le doigt pointé et les sourcils froncés : « Hé ! Et le vrai papa, alors ?! ». À côté, son assiette posée dans la neige, le sanglier croque un biscuit-sanglier : « CROC ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
FEN = (24, 54)


def fiston_assiette(yeux, bouche, forme, croque=0, choco=False):
    """Fiston qui tient une assiette de biscuits à deux mains, dans son repère."""
    s = fiston('clap', yeux, bouche) + assiette_biscuits(0, 50, .52, forme, croque)
    s += f'<circle cx="-20" cy="47" r="3.6" fill="{PEAU}"/><circle cx="20" cy="47" r="3.6" fill="{PEAU}"/>'
    return s + (chocolat_bouche() if choco else '')


def lisiere():
    """Paysage enneigé avec quelques sapins de la forêt à droite."""
    return ext_neige() + pin_neige(352, 300, 1.25) + pin_neige(386, 292, 1.5) + pin_neige(318, 290, .9)


def cases():
    # Case 1 : les biscuits sortent du four
    c1 = (cuisine(FEN) + table_cuisine(130, 246) + assiette_biscuits(188, 296, 1.15, 'sanglier', vapeur=True)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), 318, PY, 1.5, sx=-1.5)
          + g(fiston('cote', 'ouverts', 'ouverte') + biscuit_sanglier(26, 27, .62) + f'<circle cx="23.1" cy="36" r="3.6" fill="{PEAU}"/>', 74, FY, 1.4)
          + recitatif(12, 12, 376, "Mardi 22 décembre : journée de l'échange de biscuits", 12)
          + bulle(186, 50, 196, ['Biscuits tout chauds', "pour l'échange avec", 'le voisin !'], (312, 194))
          + bulle(10, 170, 203, ['En forme de', 'sanglier, comme lui !'], (80, 252)))

    # Case 2 : la livraison
    c2 = (lisiere()
          + g(papa(bras_d='bas', bras_g='cote'), 80, PY, 1.5)
          + g(fiston_assiette('ouverts', 'ouverte', 'sanglier'), 182, FY, 1.4)
          + g(sanglier(), 330, SOL, 3.2)
          + bulle(176, 28, 211, ['Moien ! Que je suis', "beau ! Moi aussi, j'ai", 'fait des biscuits !'], (270, 306))
          + bulle(14, 128, 194, ['Pour toi : des', 'biscuits sangliers !'], (186, 252)))

    # Case 3 : la surprise du sanglier
    c3 = (lisiere()
          + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts'), 78, PY, 1.5)
          + g(fiston_assiette('grands', 'ouverte', 'sanglier'), 172, FY, 1.4)
          + g(sanglier(), 312, SOL, 3.2) + assiette_biscuits(328, 305, 1.2, 'papa')
          + bulle(12, 110, 177, ['Des biscuits…', 'en forme de moi ?!'], (84, 194))
          + bulle(176, 22, 211, ['Échange : des papas', 'contre des sangliers !'], (250, 308)))

    # Case 4 : le verdict de fiston
    c4 = (lisiere()
          + assiette_biscuits(262, 388, .75, 'sanglier', croque=1)
          + g(papa(bras_d='pointe', bras_g='bas', bouche='parle', sourcils='fronces'), 72, PY, 1.5)
          + g(fiston_assiette('fermes', 'sourire', 'papa', croque=1, choco=True), 182, FY, 1.4)
          + g(sanglier(), 338, SOL, 3.2) + biscuit_sanglier(232, 344, .95, croque=True) + miettes(214, 332, 1.2)
          + onomatopee(304, 278, 'CROC !', 24, '#E8873A', -8)
          + bulle(150, 34, 196, ['Miam ! Papa, je te', 'préfère en biscuit !'], (184, 254))
          + bulle(10, 112, 152, ['Hé ! Et le vrai', 'papa, alors ?!'], (80, 194)))
    return [c1, c2, c3, c4]
