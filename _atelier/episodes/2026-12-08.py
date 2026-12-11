"""Le surplus solaire (2026-12-08)."""
from decors import *

TITRE = 'Le surplus solaire'
TEXTES = [
    'Plein soleil, la voiture est branchée à la borne de la maison. Papa, téléphone en main : « Plein soleil : la voiture se recharge au surplus. Gratuit ! »',
    "Des nuages cachent le soleil et l'appli n'affiche plus que 0,2 kW de surplus. Papa transpire : « Non, non, non… »",
    'Fiston fait la danse du soleil, bras levés : « La danse du soleil ! ». Papa se tape le front : « Ça ne marche jamais, ça… »',
    'Le sanglier éternue un énorme « ATCHOUM ! » qui chasse les nuages : le surplus remonte à 6,1 kW. Papa et fiston restent bouche bée ; le sanglier : « De rien. »',
]


def cases():
    decor = mur_maison() + cable() + voiture(150, 372, 1.55, charge=True)
    c1 = (ext_jour() + soleil(330, 72) + decor
          + g(papa(bras_d='tel', bras_g='cote', bouche='sourire'), 75, 250, 1.45)
          + bulle(12, 20, 270, ['Plein soleil : la voiture se', 'recharge au surplus. Gratuit !'], (92, 232)))
    c2 = (ext_jour(gris=True) + soleil(330, 72, 28, False) + nuage(272, 44, 1.7, '#C9D1D9') + nuage(318, 82, 1.35, '#D9DFE5') + decor
          + g(papa(bras_d='tel', bras_g='cote', yeux='grands', bouche='grimace', sourcils='inquiets', sueur=True), 75, 250, 1.45)
          + '<path d="M128 272 L168 262" stroke="#2C2C2A" stroke-width="1.6" stroke-dasharray="3 3"/>'
          + ecran(168, 222, 124, 'Surplus solaire', '0,2 kW', '#E8473F')
          + bulle(12, 20, 172, ['Non, non, non…'], (92, 232)))
    arcs = ('<g stroke="#2C2C2A" stroke-width="2.2" fill="none" stroke-linecap="round">'
            '<path d="M186 262 q-12 10 -6 26"/><path d="M178 250 q-16 14 -9 34"/><path d="M314 262 q12 10 6 26"/><path d="M322 250 q16 14 9 34"/></g>')
    c3 = (ext_jour(gris=True) + soleil(330, 72, 28, False) + nuage(272, 44, 1.7, '#C9D1D9') + nuage(318, 82, 1.35, '#D9DFE5')
          + g(papa(bras_d='facepalm', bras_g='cote', bouche='plat'), 85, 252, 1.4)
          + arcs + g(fiston('haut', 'fermes', 'ouverte'), 250, 236, 1.95)
          + note(300, 210, .9) + note(200, 200, .8, '#E8473F')
          + bulle(12, 20, 178, ['Ça ne marche', 'jamais, ça…'], (88, 238))
          + bulle(196, 124, 196, ['La danse du soleil !'], (252, 220)))
    vitesse = ('<g stroke="#fff" stroke-width="3" stroke-linecap="round">'
               '<path d="M300 40 L356 40"/><path d="M312 56 L362 56"/><path d="M324 100 L378 100"/><path d="M334 116 L382 116"/></g>')
    c4 = (ext_jour() + soleil(236, 92) + vitesse + nuage(372, 30, 1.4, '#C9D1D9') + nuage(392, 94, 1.1, '#D9DFE5')
          + g(sanglier(), 78, 352, 3.2, sx=-3.2)
          + '<g stroke="#888780" stroke-width="2.6" stroke-linecap="round"><path d="M180 320 L214 298"/><path d="M182 327 L224 322"/><path d="M180 334 L214 348"/></g>'
          + onomatopee(196, 266, 'ATCHOUM !', 34, '#E8473F', -12)
          + g(papa(bras_d='cote', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts'), 292, 262, 1.3)
          + g(fiston('bas', 'grands', 'ouverte'), 366, 292, 1.25)
          + ecran(14, 16, 142, 'Surplus solaire', '6,1 kW', '#3B8F2A')
          + bulle(28, 196, 98, ['De rien.'], (114, 266)))
    return [c1, c2, c3, c4]
