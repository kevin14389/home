"""Enfermé dehors (2026-12-21)."""
from decors import *

TITRE = 'Enfermé dehors'
TEXTES = [
    "Lundi 21 décembre, la Saint-Thomas. Le soir dans le salon, à côté du sapin illuminé, papa lève la main : « Jadis, à la Saint-Thomas, les écoliers enfermaient leur maître dehors ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « J'adore cette tradition ! »",
    "Papa est sorti chercher du bois. Dehors, dans la neige, une brassée de bûches dans les bras, il entend la porte se refermer : « CLAC ! ». Fiston, hilare derrière la fenêtre éclairée : « Joyeuse Saint-Thomas, papa ! ». Papa, les yeux ronds : « Hé ! Je ne suis pas maître d'école ! »",
    "Derrière la vitre, fiston montre une affiche où il a dessiné une gaufre : « 10 gaufres ». Fiston : « Tu corriges mes devoirs : tu es mon maître ! ». Papa, en sueur, ses bûches à ses pieds : « Dix gaufres pour rentrer ?! »",
    "Et c'est la nuit la plus longue de l'année. Dans la forêt, le sanglier attend lui aussi dans la neige, avec ses lunettes de maître d'école, son nœud papillon et son cartable : « Moien, Kolleeg ! Enfermé dehors, toi aussi ? ». Derrière lui, à la fenêtre de leur école en rondins, trois marcassins éclatent de rire au-dessus d'une affiche : « 10 glands ». Papa reste bouche bée.",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372


def cases():
    # Case 1 : papa raconte la tradition, sans se méfier
    c1 = (salon(fenetre=(146, 158)) + sapin_salon(50, 360, 1.7, True)
          + g(fiston('haut', 'etoiles', 'ouverte'), 148, FY, 1.4)
          + g(papa(bras_d='coucou', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts'), 306, PY, 1.5)
          + recitatif(12, 12, 376, 'Lundi 21 décembre : la Saint-Thomas', 13)
          + bulle(156, 50, 232, ['Jadis, à la Saint-Thomas,', 'les écoliers enfermaient', 'leur maître dehors !'], (300, 194))
          + bulle(12, 146, 146, ["J'adore cette", 'tradition !'], (144, 246)))

    # Case 2 : clac !
    c2 = (ext_nuit(neige=True, lune=False) + facade_nuit(172, 400)
          + '<path d="M150 400 L150 350 Q280 338 400 344 L400 400 Z" fill="#C9D6E3"/>'
          + porte_fermee(188)
          + fenetre_soir(294, 204, 92, 92, g(fiston('haut', 'fermes', 'ouverte'), 340, 220, 1.4))
          + g(papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts') + bonnet_laine() + brassee_buches(), 92, PY, 1.5)
          + flocons(34, 8)
          + onomatopee(228, 330, 'CLAC !', 34, '#E8473F', -8)
          + recitatif(12, 12, 232, 'Papa sort chercher du bois…', 13)
          + bulle(182, 52, 206, ['Joyeuse Saint-Thomas,', 'papa !'], (336, 212))
          + bulle(10, 110, 172, ['Hé ! Je ne suis pas', "maître d'école !"], (92, 181)))

    # Case 3 : la rançon
    gosse = g(fiston('bas', 'ouverts', 'ouverte'), 294, 176, 1.75)
    rancon = affiche(236, 240, 116, 62, '10 GAUFRES', 15, gaufre(294, 281, 1.05))
    doigts = ''.join(f'<circle cx="{x}" cy="272" r="6.5" fill="{PEAU}"/>' for x in (238, 350))
    c3 = ('<rect width="400" height="400" fill="#042C53"/>' + facade_nuit(0, 400, 92, 350)
          + '<path d="M0 400 L0 350 Q200 338 400 346 L400 400 Z" fill="#C9D6E3"/>'
          + fenetre_soir(212, 164, 164, 142, gosse + rancon + doigts)
          + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='grimace', sourcils='inquiets', sueur=True) + bonnet_laine(), 96, PY, 1.5)
          + tas_buches(170, 384, 1)
          + flocons(30, 12)
          + bulle(150, 14, 238, ['Tu corriges mes devoirs :', 'tu es mon maître !'], (296, 170))
          + bulle(12, 106, 156, ['Dix gaufres', 'pour rentrer ?!'], (96, 181)))

    # Case 4 : un collègue
    rancon2 = affiche(286, 292, 96, 26, '10 GLANDS', 14)
    c4 = (ext_nuit(neige=True, lune=False) + flocons(40, 21)
          + ecole_foret(330, 332, rancon2)
          + cartable(352, 384, 1.05)
          + g(papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts') + bonnet_laine() + brassee_buches(), 72, PY, 1.5)
          + g(sanglier() + sanglier_maitre(), 232, SOL, 3.1)
          + recitatif(12, 12, 376, "Et c'est la nuit la plus longue de l'année…", 13)
          + bulle(106, 98, 160, ['Moien, Kolleeg !', 'Enfermé dehors,', 'toi aussi ?'], (178, 294))
          + onomatopee(332, 160, 'Hi hi hi !', 24, '#F5C542', -6))
    return [c1, c2, c3, c4]
