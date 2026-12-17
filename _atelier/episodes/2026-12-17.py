"""Lettre par avion (2026-12-17)."""
from decors import *

TITRE = 'Lettre par avion'
TEXTES = [
    "Jeudi 17 décembre : 123 ans du premier vol en avion. Dans le salon, à côté du sapin illuminé, papa explique en levant la main : « Il y a 123 ans, le premier avion a volé : 12 secondes ! ». Fiston, qui tient sa lettre au Père Noël à deux mains : « Super ! J'envoie ma lettre au Père Noël par avion ! »",
    "Dehors, dans la neige, fiston a plié sa lettre en avion de papier, bordé de rayures rouges et bleues, et le tient en l'air, prêt à le lancer. Papa : « Par avion, ça veut dire dans un VRAI avion ! ». Fiston : « C'est un vrai avion. En papier ! »",
    "L'avion de papier file au-dessus des sapins. Papa, le chronomètre du téléphone à la main, les yeux ronds : « 10… 11… 12 secondes ! Record de 1903 battu ! ». Fiston, les bras en l'air et des étoiles dans les yeux : « Cap sur le pôle Nord ! »",
    "Pendant ce temps, dans la forêt : le sanglier, bonnet rouge sur la tête, a déplié la lettre dans la neige, un crayon à côté de lui. On lit : « Cher Père Noël, une luge, des livres, de la neige » et tout en bas, d'une autre écriture : « des glands !! ». Le sanglier : « Moien ! Bien reçu. J'ai juste ajouté une petite ligne ! »",
]

PAPA_IN = (150, 225, 1.5)
FISTON_IN = (285, 265.6)   # tourné vers papa (miroir)


def fiston_lettre(*a):
    """Fiston qui tient sa lettre à deux mains devant lui (pose 'clap'), dans son repère."""
    return (fiston('clap', *a) + lettre(-12, 30, 24, 30, angle=0, taille=6)
            + f'<circle cx="-12.5" cy="45" r="3.6" fill="{PEAU}"/><circle cx="12.5" cy="45" r="3.6" fill="{PEAU}"/>')


def cases():
    # Case 1 : au salon, papa raconte le premier vol
    c1 = (salon(fenetre=(232, 62), soir=False) + sapin_salon(50, 360, 1.6, True)
          + g(papa(bras_d='haut', bras_g='cote', bouche='parle', sourcils='hauts'), *PAPA_IN)
          + g(fiston_lettre('etoiles', 'ouverte'), *FISTON_IN, 1.4, sx=-1.4)
          + recitatif(12, 12, 376, 'Jeudi 17 décembre : 123 ans du premier vol en avion', 12)
          + bulle(14, 52, 196, ['Il y a 123 ans, le', 'premier avion a volé :', '12 secondes !'], (140, 196))
          + bulle(196, 130, 188, ["Super ! J'envoie ma", 'lettre au Père Noël', 'par avion !'], (282, 250)))

    # Case 2 : dehors, la lettre est devenue un avion en papier
    px, py, ps = 86, 225, 1.5
    fx, fy, fs = 270, 265.6, 1.4
    main = (fx + 24.2 * fs, fy + 17.1 * fs)     # main levée de fiston (pose 'coucou' en miroir)
    c2 = (ext_neige()
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), px, py, ps)
          + g(fiston('coucou', 'ouverts', 'sourire'), fx, fy, fs, sx=-fs)
          + avion_papier(main[0] + 11, main[1] - 10.5, 1.15, -25)
          + f'<circle cx="{main[0]:.1f}" cy="{main[1]:.1f}" r="5" fill="{PEAU}"/>'
          + bulle(12, 40, 186, ['Par avion, ça veut', 'dire dans un VRAI', 'avion !'], (96, 196))
          + bulle(196, 150, 194, ["C'est un vrai avion.", 'En papier !'], (264, 250)))

    # Case 3 : l'avion file au-dessus des sapins
    trajet = ('<path d="M232 282 C268 214 296 174 326 126" stroke="#8E9AA6" stroke-width="2" fill="none" '
              'stroke-dasharray="5 6" stroke-linecap="round"/>')
    c3 = (ext_neige() + pin_neige(330, 270, 1.2) + pin_neige(366, 266, 1.45) + pin_neige(396, 274, 1.1)
          + trajet + avion_papier(346, 108, .85, -14, vol=True)
          + g(papa(bras_d='tel', bras_g='cote', yeux='grands', bouche='parle', sourcils='hauts'), 74, 225, 1.5)
          + g(fiston('haut', 'etoiles', 'ouverte'), 200, 265.6, 1.4)
          + bulle(12, 40, 212, ['10… 11… 12 secondes !', 'Record de 1903 battu !'], (84, 196))
          + bulle(110, 160, 120, ['Cap sur le', 'pôle Nord !'], (196, 250)))

    # Case 4 : dans la forêt, le sanglier a reçu le courrier
    neige_devant = '<path d="M18 352 C50 334 150 332 196 348 Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1.5"/>'
    c4 = (ext_neige() + pin_neige(232, 284, 1.2) + pin_neige(300, 276, 1.5) + pin_neige(352, 272, 1.3) + pin_neige(392, 278, 1.6)
          + lettre(26, 150, 156, 196, ['Cher Père Noël,', '– une luge', '– des livres', '– de la neige'],
                   ajout='– des glands !!', angle=-3, plis=True, taille=15)
          + neige_devant + crayon(198, 364, 1, 14)
          + g(sanglier(bonnet=True), 318, 370, 3.5)
          + recitatif(12, 12, 252, 'Pendant ce temps, dans la forêt…', 12)
          + bulle(196, 108, 186, ['Moien ! Bien reçu.', "J'ai juste ajouté", 'une petite ligne !'], (262, 276)))
    return [c1, c2, c3, c4]
