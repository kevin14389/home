"""Le plus beau cadeau (2026-12-25)."""
from decors import *

TITRE = 'Le plus beau cadeau'
TEXTES = [
    "Vendredi 25 décembre, jour de Noël. Le matin dans le salon, à côté du sapin illuminé, un paquet cadeau géant, rouge à pois blancs avec un gros nœud doré, attend au pied du sapin. Papa, en pyjama rayé et bonnet de Noël, lève la main : « Le Père Noël est passé ! Ouvre vite ! ». Fiston, en bonnet de Noël, des étoiles dans les yeux et les bras en l'air : « Il est GÉANT ! »",
    "Le paquet est ouvert : il reste un grand carton aux rabats ouverts et des bouts de papier cadeau par terre. Papa brandit fièrement un petit robot jouet aux yeux allumés : « Un robot à programmer avec mon appli ! ». Fiston, des étoiles dans les yeux, montre du doigt le carton vide : « Waouh… quel carton ! »",
    "Le grand carton est devenu une maison, avec un toit pointu, une porte en arc et une fenêtre découpées, et des panneaux solaires, un soleil, une caméra et un cœur dessinés au feutre. Fiston passe la tête par la fenêtre : « Regarde ma maison ! Avec des panneaux solaires ! ». Papa, le petit robot à la main, les yeux ronds : « Et… mon robot ? »",
    "Fiston est installé dans sa maison en carton, la tête à la fenêtre, et le sanglier, en bonnet rouge, sort la tête par la porte. Fiston : « Garde ton robot, papa : nous, on a le carton ! ». Devant la maison, papa pilote le petit robot avec son téléphone, et le robot avance en faisant « BIP BIP ! ». Papa, les yeux fermés et l'air ravi : « Bon… si vous insistez ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PYJ = dict(pull='url(#pyj)', chapeau='noel')


def piece(sapin=True):
    s = salon(fenetre=(36, 60), soir=False)
    if sapin:
        s += sapin_salon(40, 360, 1.5, True)
    return s


def papa_robot_haut(**kw):
    """Papa qui brandit le robot à bout de bras (bras_d='haut')."""
    return papa(bras_d='haut', **PYJ, **kw) + robot_jouet(34, 20, .85, allume=True) + f'<circle cx="34" cy="15" r="4.5" fill="{PEAU}"/>'


def papa_robot_cote(**kw):
    """Papa qui tient le robot dans la main (bras_d='cote')."""
    return papa(bras_d='cote', **PYJ, **kw) + robot_jouet(43, 63, .85) + f'<circle cx="43" cy="58" r="4.5" fill="{PEAU}"/>'


def maison(dedans):
    return maison_carton(118, SOL, 160, 130, dedans)


def cases():
    # Case 1 : le paquet géant au pied du sapin
    c1 = (piece() + cadeau_geant(152, SOL, 140, 116)
          + g(fiston('haut', 'etoiles', 'ouverte', 'noel'), 262, FY, 1.4)
          + g(papa(bras_d='coucou', bras_g='bas', bouche='parle', sourcils='hauts', **PYJ), 342, PY, 1.5)
          + recitatif(12, 12, 282, 'Vendredi 25 décembre : joyeux Noël !', 13)
          + bulle(164, 50, 228, ['Le Père Noël est passé !', 'Ouvre vite !'], (336, 188))
          + bulle(176, 124, 143, ['Il est GÉANT !'], (262, 240), cri=True))

    # Case 2 : un robot… et un carton
    c2 = (piece() + carton_ouvert(126, SOL, 140, 116)
          + papiers_cadeau(52, 384, .9) + papiers_cadeau(222, 386, .8)
          + g(fiston('cote', 'etoiles', 'ouverte', 'noel'), 238, FY, 1.4, sx=-1.4)
          + g(papa_robot_haut(bras_g='bas', bouche='parle', sourcils='hauts'), 322, PY, 1.5)
          + bulle(124, 46, 203, ['Un robot à programmer', 'avec mon appli !'], (316, 186))
          + bulle(150, 128, 135, ['Waouh…', 'quel carton !'], (236, 242)))

    # Case 3 : la maison en carton
    gosse3 = g(fiston('coucou', 'ouverts', 'ouverte', 'noel'), 155, FY, 1.4)
    c3 = (piece(sapin=False) + maison(gosse3)
          + g(papa_robot_cote(bras_g='bas', yeux='grands', bouche='O', sourcils='inquiets'), 306, PY, 1.5, sx=-1.5)
          + bulle(12, 46, 186, ['Regarde ma maison !', 'Avec des panneaux', 'solaires !'], (156, 252))
          + bulle(232, 118, 152, ['Et… mon robot ?'], (304, 188)))

    # Case 4 : chacun son cadeau
    # le sanglier sort la tête par la porte : ce qui est encore dedans (à droite de la porte) reste caché
    sanglier_porte = ('<defs><clipPath id="sortie-porte"><rect x="0" y="0" width="98.8" height="400"/></clipPath></defs>'
                      f'<g clip-path="url(#sortie-porte)">{g(sanglier(bonnet=True), 82, SOL, 2.1)}</g>')
    c4 = (piece(sapin=False) + maison(g(fiston('coucou', 'fermes', 'ouverte', 'noel'), 155, FY, 1.4)) + sanglier_porte
          + robot_jouet(236, SOL, 1.3, allume=True)
          + '<path d="M262 352 L276 352 M264 362 L280 362 M262 342 L272 342" stroke="#888780" stroke-width="2" stroke-linecap="round"/>'
          + g(papa(bras_d='tel', bras_g='bas', yeux='fermes', bouche='parle', sourcils='hauts', **PYJ), 322, PY, 1.5)
          + onomatopee(236, 292, 'BIP BIP !', 20, '#4FA3E0', -6)
          + bulle(12, 46, 220, ['Garde ton robot, papa :', 'nous, on a le carton !'], (158, 252))
          + bulle(250, 118, 128, ['Bon… si vous', 'insistez !'], (322, 188)))
    return [c1, c2, c3, c4]
