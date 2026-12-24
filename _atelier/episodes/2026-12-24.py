"""Le Père Noël solaire (2026-12-24)."""
from decors import *

TITRE = 'Le Père Noël solaire'
TEXTES = [
    "Jeudi 24 décembre, veille de Noël. Le soir dans le salon, à côté du sapin illuminé, papa, en bonnet de Noël, tient son téléphone : « Grand soleil demain ! Je monte vite déneiger mes panneaux. ». Fiston, en bonnet de Noël lui aussi, lève la main : « Fais vite : cette nuit, le toit est réservé au Père Noël ! »",
    "Un peu plus tard, la nuit, sur le toit plat enneigé de la maison, à côté du tuyau du poêle qui fume. Papa, en bonnet de Noël, balaie la neige des panneaux solaires : le premier est encore tout blanc, le deuxième à moitié, le troisième est propre, et la neige vole. Papa grelotte : « Brrr ! Vite, avant l'arrivée du traîneau ! »",
    "Vue de dehors : sur le toit de la maison, devant la pleine lune, papa pousse la neige avec son balai, en bonnet rouge et avec sa barbe. Derrière la fenêtre éclairée, fiston, des étoiles dans les yeux et les bras en l'air : « LE PÈRE NOËL ! Sur notre toit ! ». Dans la neige, devant la maison, le sanglier observe la scène : « Moien ! Il a rajeuni, le Père Noël ! »",
    "De retour dans le salon, papa, couvert de neige, des glaçons dans la barbe, grelotte, son balai à la main. Fiston, des étoiles dans les yeux et les bras en l'air : « Le Père Noël a déneigé tes panneaux ! Toi, tu étais où ? ». Papa, en claquant des dents : « Euh… pas très loin. »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372


def cases():
    # Case 1 : papa a un plan pour demain matin
    c1 = (salon(fenetre=(146, 158)) + sapin_salon(50, 360, 1.7, True)
          + g(fiston('coucou', 'ouverts', 'ouverte', 'noel'), 148, FY, 1.4)
          + g(papa(bras_d='tel', bras_g='cote', bouche='parle', sourcils='hauts', chapeau='noel'), 306, PY, 1.5)
          + recitatif(12, 12, 376, 'Jeudi 24 décembre : veille de Noël', 13)
          + bulle(177, 50, 211, ['Grand soleil demain !', 'Je monte vite déneiger', 'mes panneaux.'], (300, 184))
          + bulle(12, 140, 220, ['Fais vite : cette nuit,', 'le toit est réservé', 'au Père Noël !'], (146, 240)))

    # Case 2 : sur le toit, en pleine nuit
    PX2 = 286
    c2 = (toit_nuit()
          + tuyau_poele(376, 318, 118)
          + panneau_solaire(14, 322, 84, 64, 1) + panneau_solaire(106, 322, 84, 64, .5) + panneau_solaire(198, 322, 84, 64, 0)
          + g(papa(bras_d='pointe', bras_g='bas', bouche='grimace', sourcils='fronces', chapeau='noel') + balai('pointe'), PX2, PY, 1.5, sx=-1.5)
          + giclee_neige(146, 278, 1.3)
          + recitatif(12, 12, 236, 'Sur le toit, un peu plus tard…', 13)
          + bulle(24, 60, 220, ['Brrr ! Vite, avant', "l'arrivée du traîneau !"], (272, 188)))

    # Case 3 : ce que voit fiston depuis la fenêtre
    PS3 = 1.05
    PY3 = 214 - 98 * PS3
    gosse = g(fiston('haut', 'etoiles', 'ouverte', 'noel'), 321, 272, 1.2)
    chute = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF"/>' for x, y, r in [(292, 224, 5), (300, 238, 4), (288, 250, 3.5), (304, 258, 2.6), (294, 266, 2)])
    c3 = (ext_nuit(neige=True, lune=False) + pleine_lune(230, 140, 58)
          + facade_nuit(170, 400, 234, 346)
          + panneau_solaire(318, 214, 34, 26, 0) + panneau_solaire(356, 214, 34, 26, 0)
          + fenetre_soir(262, 252, 118, 80, gosse)
          + g(papa(bras_d='cote', bras_g='bas', bouche='grimace', sourcils='fronces', chapeau='noel') + balai('cote'), 230, PY3, PS3)
          + chute + giclee_neige(284, 210, .8, -.8)
          + g(sanglier(), 84, 368, 3.0, sx=-3.0)
          + flocons(26, 6)
          + bulle(232, 14, 160, ['LE PÈRE NOËL !', 'Sur notre toit !'], (330, 262), cri=True)
          + bulle(8, 222, 203, ['Moien ! Il a rajeuni,', 'le Père Noël !'], (120, 296)))

    # Case 4 : de retour au chaud
    flaques = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="2.4" fill="#FFFFFF" opacity=".85"/>' for x, y, r in [(58, 376, 7), (136, 378, 6), (182, 374, 4)])
    c4 = (salon(fenetre=(146, 158)) + sapin_salon(356, 360, 1.7, True)
          + flaques
          + g(papa(bras_d='cote', bras_g='bas', yeux='grands', bouche='grimace', sourcils='inquiets', chapeau='noel') + balai('cote') + neige_papa(), 96, PY, 1.5)
          + g(fiston('haut', 'etoiles', 'ouverte', 'noel'), 262, FY, 1.4)
          + recitatif(12, 12, 158, 'De retour au chaud…', 13)
          + bulle(176, 48, 211, ['Le Père Noël a déneigé', 'tes panneaux !', 'Toi, tu étais où ?'], (258, 240))
          + bulle(12, 116, 143, ['Euh…', 'pas très loin.'], (98, 184)))
    return [c1, c2, c3, c4]
