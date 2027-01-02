"""Combien de bises ? (2027-01-02)."""
from decors import *

TITRE = 'Combien de bises ?'
TEXTES = [
    "Samedi 2 janvier, lendemain du jour de l'An. Dehors, dans la neige, devant la porte d'entrée ouverte de la maison, papa et fiston portent leur bonnet de laine. Papa lève la main : « Bonne année, fiston ! Viens, on se fait la bise ! ». Fiston : « Combien de bises ? »",
    "Papa, les yeux fermés et l'air savant, lève la main : « En Belgique, une bise. Au Luxembourg, trois ! ». Fiston, l'air malin, lève le bras : « Et chez les sangliers ? »",
    "Le sanglier sort de la forêt et lance : « Moien ! Chez nous, c'est une bise par jour de l'année ! ». Papa, les bras en l'air et les yeux ronds, s'écrie : « 365 bises ?! ». Fiston, des étoiles dans les yeux, applaudit.",
    "365 bises plus tard… Papa, les yeux ronds et la mine inquiète, a les joues et le pull couverts de traces de groin. Le sanglier, entouré de petits cœurs, est ravi : « … et 365 ! Bonne année ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Ouf ! 2027 n'est pas bissextile ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PS, FS = 1.5, 1.4
BONNET_F = bonnet_laine('#4FA3E0', 16.5, 3, 22)


def dehors():
    """Devant la maison, un matin de janvier sous la neige : façade et porte ouverte à gauche, lisière de la forêt à droite."""
    return (ext_neige() + facade_jour(0, 112, 128, SOL) + porte_entree_ouverte(20, 184, 74, SOL)
            + grand_sapin(392, 346, 1.25))


def p(x, **kw):
    return g(papa(**kw) + bonnet_laine(), x, PY, PS)


def f(x, *a):
    return g(fiston(*a) + BONNET_F, x, FY, FS)


def cases():
    # Case 1 : la bise de bonne année
    c1 = (dehors()
          + p(160, bras_d='coucou', bras_g='cote', bouche='parle', sourcils='hauts')
          + f(296, 'bas', 'ouverts', 'ouverte')
          + recitatif(12, 12, 318, "Samedi 2 janvier : lendemain du jour de l'An", 12.5)
          + bulle(16, 52, 204, ['Bonne année, fiston !', 'Viens, on se fait', 'la bise !'], (150, 178))
          + bulle(222, 176, 166, ['Combien de bises ?'], (296, 236)))

    # Case 2 : une bise ou trois
    c2 = (dehors()
          + p(160, bras_d='coucou', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts')
          + f(296, 'cote', 'ouverts', 'sourire')
          + bulle(14, 40, 214, ['En Belgique, une bise.', 'Au Luxembourg, trois !'], (150, 178))
          + bulle(256, 150, 122, ['Et chez les', 'sangliers ?'], (300, 236)))

    # Case 3 : une bise par jour de l'année
    c3 = (dehors()
          + p(78, bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts')
          + f(184, 'clap', 'etoiles', 'ouverte')
          + g(sanglier(), 320, SOL, 3)
          + bulle(150, 30, 236, ["Moien ! Chez nous, c'est", 'une bise par jour', "de l'année !"], (272, 290))
          + bulle(12, 128, 128, ['365 bises ?!'], (80, 180), cri=True))

    # Case 4 : 365 bises plus tard
    coeurs = (petit_coeur(236, 272, 1.3, angle=-14) + petit_coeur(262, 252, 1, '#F0998A', 10)
              + petit_coeur(300, 262, 1.15, angle=8) + petit_coeur(214, 300, .9, '#F0998A', -6))
    c4 = (dehors()
          + f(56, 'haut', 'etoiles', 'ouverte')
          + g(papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='grimace', sourcils='inquiets', sueur=True)
              + bonnet_laine() + bises_papa(), 172, PY, PS)
          + g(sanglier(), 326, SOL, 3) + coeurs
          + recitatif(12, 12, 194, '365 bises plus tard…', 13)
          + bulle(252, 52, 136, ['… et 365 !', 'Bonne année !'], (292, 250))
          + bulle(12, 124, 156, ["Ouf ! 2027 n'est", 'pas bissextile !'], (58, 236)))
    return [c1, c2, c3, c4]
