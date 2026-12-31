"""Minuit partout ! (2026-12-31)."""
from decors import *

TITRE = 'Minuit partout !'
TEXTES = [
    "Jeudi 31 décembre, 21 h : c'est la Saint-Sylvestre. Le soir dans le salon, à côté du sapin illuminé, l'horloge murale marque 9 h. Papa et fiston portent des chapeaux pointus de fête. Papa montre son téléphone, qui affiche « Île Maurice : 00:00 » : « À l'île Maurice, c'est minuit ! Bonne année… et hop, au lit ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Bonne année ! »",
    "Papa, les yeux fermés et l'air savant, lève la main à côté d'un globe terrestre posé sur un guéridon : « Eh oui : minuit fait le tour de la Terre, pays après pays ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Alors on le fête dans TOUS les pays ! »",
    "Minuit pile, chez nous : l'horloge marque minuit et, derrière la fenêtre, des feux d'artifice éclatent dans le ciel : « BOUM ! ». Papa bâille en s'étirant, les yeux fermés : « Ouaaah… Bonne année ! Cette fois, au lit ! ». Fiston, des étoiles dans les yeux, lève la main : « Non ! Dans 1 h, c'est minuit en Angleterre ! »",
    "6 h du matin. Papa dort sur le canapé, la bouche ouverte et son chapeau de fête de travers : « Zzz… ». Des confettis traînent par terre. Fiston, toujours en chapeau de fête, les bras en l'air : « Minuit à New York ! Bonne année ! ». Le sanglier, lui aussi en chapeau pointu, fait coucou de la patte : « Moien ! Prosit Neijoer ! Prochain arrêt : Hawaï ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PS, FS = 1.5, 1.4
PX, FX = 96, 300
FEN = (270, 56)          # vitrage de la fenêtre (110 × 90)
QP, QF = (100, 160), (298, 222)


def piece(heure, minute, feux=()):
    """Le salon du réveillon : fenêtre de nuit, horloge, sapin illuminé."""
    return (salon(fenetre=None) + fenetre_nuit(*FEN, feux=feux)
            + horloge(240, 78, 19, heure, minute) + sapin_salon(374, 362, 1.0, allume=True))


def papa_fete(**kw):
    return papa(**kw) + chapeau_fete(2, -12, 10, 30, 10)


def fiston_fete(*a, **kw):
    return fiston(*a, **kw) + chapeau_fete(1, -3, 8.5, 25, -8, '#4FA3E0', '#F7F5EF')


def confettis_sol(x0, x1, n=26, graine=31):
    import random
    rnd = random.Random(graine)
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A', '#D6409F']
    s = ''
    for i in range(n):
        x, y, a = rnd.uniform(x0, x1), rnd.uniform(376, 396), rnd.uniform(0, 180)
        s += f'<rect x="{x:.0f}" y="{y:.0f}" width="7" height="4" rx="1" fill="{cou[i % 5]}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
    return s


def cases():
    # Case 1 : minuit à l'île Maurice
    c1 = (piece(9, 0)
          + g(papa_fete(bras_d='tel', bras_g='cote', bouche='parle', sourcils='hauts'), PX, PY, PS)
          + g(fiston_fete('haut', 'etoiles', 'ouverte'), FX, FY, FS)
          + ecran_tel(118, 150, 128, 'Île Maurice', '00:00', '#D6409F', (141, 240))
          + recitatif(12, 12, 318, 'Jeudi 31 décembre, 21 h : Saint-Sylvestre', 13)
          + bulle(8, 48, 211, ["À l'île Maurice, c'est", 'minuit ! Bonne année…', 'et hop, au lit !'], QP)
          + bulle(248, 172, 135, ['Bonne année !'], QF))

    # Case 2 : le tour de la Terre
    c2 = (piece(9, 5) + gueridon(200, 300, SOL, 56) + globe(200, 298, 1.15)
          + g(papa_fete(bras_d='coucou', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts'), PX, PY, PS)
          + g(fiston_fete('haut', 'etoiles', 'ouverte'), FX, FY, FS)
          + bulle(8, 48, 194, ['Eh oui : minuit fait', 'le tour de la Terre,', 'pays après pays !'], QP)
          + bulle(192, 166, 194, ['Alors on le fête', 'dans TOUS les pays !'], QF))

    # Case 3 : minuit chez nous
    feux = [(30, 26, 17, '#F5C542'), (80, 20, 14, '#E8473F'), (62, 44, 9, '#5CC98A')]
    c3 = (piece(12, 0, feux) + onomatopee(325, 140, 'BOUM !', 20, '#F5C542', -6)
          + g(papa_fete(bras_d='haut', bras_g='haut', yeux='fermes', bouche='O', sourcils='hauts'), PX, PY, PS)
          + g(fiston_fete('cote', 'etoiles', 'ouverte'), FX, FY, FS, sx=-FS)
          + recitatif(12, 12, 190, 'Minuit pile, chez nous', 13)
          + bulle(8, 50, 203, ['Ouaaah… Bonne année !', 'Cette fois, au lit !'], QP)
          + bulle(178, 164, 211, ["Non ! Dans 1 h, c'est", 'minuit en Angleterre !'], QF))

    # Case 4 : 6 h du matin, minuit à New York
    ls, lx, ly = 1.3, 40, 291.4   # papa allongé sur le canapé, tête à gauche
    papa_dort = (f'<g transform="translate({lx},{ly}) rotate(-90) scale({ls})">'
                 + papa(bras_d='bas', bras_g='bas', yeux='fermes', bouche='O') + chapeau_fete(12, -6, 10, 30, 70) + '</g>')
    serpentin = ('<path d="M150 318 q6 -10 12 0 t12 0 t12 0 q4 8 10 4" stroke="#4FA3E0" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
                 '<path d="M236 384 q5 -8 10 0 t10 0 t10 0" stroke="#D6409F" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    c4 = (salon(fenetre=None) + horloge(60, 92, 24, 6, 0) + sapin_salon(374, 362, 1.0, allume=True)
          + canape(124, SOL, 196) + papa_dort + serpentin + confettis_sol(10, 390)
          + onomatopee(92, 244, 'Zzz…', 22, '#4A6FA5', -12)
          + g(sanglier(coucou=True) + chapeau_fete(-12.5, -20, 5.5, 16, -15, '#5CC98A', '#F7F5EF'), 250, SOL, 2.4, sx=-2.4)
          + g(fiston_fete('haut', 'etoiles', 'ouverte'), 352, FY, FS)
          + recitatif(12, 12, 130, '6 h du matin…', 13)
          + bulle(196, 92, 186, ['Minuit à New York !', 'Bonne année !'], (354, 224))
          + bulle(104, 160, 228, ['Moien ! Prosit Neijoer !', 'Prochain arrêt : Hawaï !'], (288, 282)))
    return [c1, c2, c3, c4]
