"""Il neige en cuisine (2026-12-27)."""
from decors import *

TITRE = 'Il neige en cuisine'
TEXTES = [
    "Dimanche 27 décembre, journée des flocons en papier. Dans la cuisine, par la fenêtre, la neige a fondu : l'herbe est verte, le ciel est gris et il pleut. Sur la table attendent une pile de feuilles blanches et une paire de ciseaux. Fiston, sous la fenêtre, l'air déçu : « Il pleut ! Toute la neige a fondu… ». Papa montre les feuilles du doigt : « Pas grave ! On va faire neiger nous-mêmes ! »",
    "Papa brandit fièrement un grand flocon de papier découpé : « Plie, coupe, déplie… Un flocon unique ! ». Des flocons de papier sont collés sur la vitre, d'autres volent dans les airs et couvrent tout le sol de la cuisine. Fiston, des étoiles dans les yeux et les bras en l'air : « Il neige dans la cuisine ! »",
    "« VRRRR ! » Le robot aspirateur traverse la cuisine en avalant les flocons : derrière lui, le sol est déjà tout propre. Le robot : « Saleté détectée ! Nettoyage ! ». Papa, les bras en l'air, les yeux ronds et en sueur : « Non ! Ce n'est pas sale : c'est de la neige ! ». Fiston pousse un cri.",
    "Le sol de la cuisine est tout propre : seuls les flocons collés sur la vitre ont échappé au robot, arrêté au milieu de la pièce, d'où débordent des flocons de papier. Le robot fait « BIP ! ». Papa, la main sur le front : « Il a aspiré toute notre neige… ». Fiston applaudit, des étoiles dans les yeux : « Trop fort ! Ton robot, c'est un chasse-neige ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
FEN = (24, 54)
QP, QF = (320, 198), (72, 252)
SOL_FLOCONS = (0, 348, 400, 398)


def piece(flocons_vitre=True):
    """La cuisine un jour de redoux, avec les flocons collés sur la vitre."""
    s = cuisine(FEN, neige=False) + fenetre_pluie(*FEN)
    if flocons_vitre:
        s += (flocon_papier(50, 76, 10, 8) + flocon_papier(108, 75, 9, 30)
              + flocon_papier(52, 123, 9, 45) + flocon_papier(107, 124, 8, 15))
    return s


def par_terre(sauf=()):
    return semis_flocons(*SOL_FLOCONS, n=40, graine=27, rmin=6, rmax=10, aplati=.45, sauf=sauf)


def papa_flocon():
    """Papa (repère non retourné) qui brandit un grand flocon de papier dans la main droite de l'image."""
    return (papa(bras_d='haut', bras_g='haut', yeux='ouverts', bouche='parle', sourcils='hauts')
            + flocon_papier(40, -6, 17, 12))


def cases():
    # Case 1 : la neige a fondu
    c1 = (piece(False) + table_cuisine(124, 270)
          + pile_papier(226, 296, 1.0, 5) + ciseaux(162, 290, 1.0, -8)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), 322, PY, 1.5, sx=-1.5)
          + g(fiston('bas', 'ouverts', 'plate'), 70, FY, 1.4)
          + recitatif(12, 12, 376, 'Dimanche 27 décembre : journée des flocons en papier', 12)
          + bulle(150, 48, 152, ['Il pleut ! Toute', 'la neige a fondu…'], (95, 250))
          + bulle(206, 114, 172, ['Pas grave ! On va', 'faire neiger', 'nous-mêmes !'], QP))

    # Case 2 : il neige dans la cuisine
    volants = ''.join(flocon_papier(x, y, r, a, ramures=1) for x, y, r, a in
                      [(26, 236, 7, 10), (58, 222, 6, 30), (102, 230, 8, 15), (132, 258, 6, 40), (150, 226, 5, 20), (16, 268, 6, 0)])
    c2 = (piece() + table_cuisine(124, 270)
          + chutes_papier(196, 296) + ciseaux(240, 291, 1.0, 10)
          + par_terre()
          + g(papa_flocon(), 322, PY, 1.5, sx=-1.5)
          + g(fiston('haut', 'etoiles', 'ouverte'), 70, FY, 1.4)
          + volants
          + bulle(176, 24, 200, ['Plie, coupe, déplie…', 'Un flocon unique !'], (330, 196))
          + bulle(12, 160, 136, ['Il neige dans', 'la cuisine !'], QF))

    # Case 3 : le robot passe
    trainee = '<path d="M214 362 L240 362 M218 372 L250 372 M214 382 L240 382" stroke="#888780" stroke-width="2" stroke-linecap="round"/>'
    c3 = (piece() + table_cuisine(236, 396) + chutes_papier(270, 296)
          + par_terre(sauf=[(190, 364, 400, 400)])
          + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='inquiets', sueur=True), 330, PY, 1.5, sx=-1.5)
          + g(fiston('bas', 'grands', 'cri'), 64, FY, 1.4)
          + trainee + robot_aspirateur(150, 392, 1.8, actif=True)
          + onomatopee(248, 336, 'VRRRR !', 22, '#4FA3E0', -6)
          + bulle(12, 62, 162, ['Saleté détectée !', 'Nettoyage !'], (146, 348), fond='#E6F1FB')
          + bulle(200, 104, 184, ["Non ! Ce n'est pas", "sale : c'est de", 'la neige !'], (328, 198)))

    # Case 4 : le chasse-neige
    c4 = (piece() + table_cuisine(236, 396) + chutes_papier(270, 296)
          + g(papa(bras_d='facepalm', bras_g='bas', yeux='fermes', bouche='plat', sourcils='inquiets'), 330, PY, 1.5, sx=-1.5)
          + g(fiston('clap', 'etoiles', 'ouverte'), 64, FY, 1.4)
          + robot_aspirateur(184, 392, 1.8, plein=True)
          + onomatopee(250, 322, 'BIP !', 20, '#5CC98A', 6)
          + bulle(196, 56, 176, ['Il a aspiré toute', 'notre neige…'], (328, 198))
          + bulle(12, 158, 164, ['Trop fort ! Ton', "robot, c'est un", 'chasse-neige !'], (66, 252)))
    return [c1, c2, c3, c4]
