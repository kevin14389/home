"""Même pas peur ! (2026-12-28)."""
from decors import *

TITRE = 'Même pas peur !'
TEXTES = [
    "Lundi 28 décembre, journée du court métrage. Le soir dans le salon, un drap blanc est tendu sur une corde en guise d'écran, et un projecteur à l'ancienne, à deux bobines, attend sur un guéridon. Papa lève la main : « Il y a 131 ans : la toute première séance de cinéma ! ». Fiston, des étoiles dans les yeux et les bras en l'air : « Du cinéma à la maison ? Youpi ! »",
    "La lumière est éteinte. Sur le drap, le projecteur montre un vieux film muet en noir et blanc : une locomotive à vapeur qui arrive en gare, de face. Papa : « Les premiers spectateurs croyaient qu'il allait sortir ! ». Fiston, un bol de pop-corn dans les mains, rit les yeux fermés : « Ha ha ! Rien ne sort d'un écran ! »",
    "Sur l'écran, la locomotive est maintenant toute proche. Sous l'ourlet du drap, on aperçoit quatre petites pattes, et une queue en tire-bouchon passe par la fente au milieu du drap. Fiston, son bol de pop-corn à la main : « Et toi, papa, tu aurais eu peur ? ». Papa, les yeux fermés, l'air fier : « Moi ? Jamais ! Même pas peur ! »",
    "Le sanglier passe la tête à travers le drap, juste devant la locomotive du film, et fait coucou : « Moien ! Tchou tchou ! ». Papa fait un bond, les cheveux dressés, les yeux ronds et en sueur : « AAAH ! ». Fiston, des étoiles dans les yeux, fait sauter son pop-corn : « Papa a eu peur, comme les premiers spectateurs ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PX, FX = 346, 256
X0, X1, FENTE, BAS = 12, 180, 96, 334   # le drap-écran, fait de deux pans qui se rejoignent en x=96, ourlet en y=334
IMG = (22, 90, 148, 111)                # l'image projetée : x, y, largeur, hauteur
GX = 190                                # guéridon du projecteur
OBJECTIF = (GX - 34.1, 300 - 16.5)      # centre de l'objectif de projecteur(GX, 300, 1.1)
QP, QF = (346, 200), (256, 252)


def piece(noir=False):
    s = salon(fenetre=None)
    if noir:
        s += penombre() + f'<ellipse cx="{(X0 + X1) / 2}" cy="346" rx="118" ry="16" fill="#FFF6CC" opacity=".34"/>'
    return s


def ecran(avance=None, cache='', devant=''):
    """Le drap, l'image du film s'il passe (avance = proximité de la locomotive), le guéridon et le projecteur.
    cache : ce qui se trouve derrière le drap (dessiné avant lui) ; devant : ce qui passe à travers la fente."""
    noir = avance is not None
    s = cache + drap_ecran(X0, X1, 74, BAS, fente=FENTE, sombre=noir)
    if noir:
        x, y, w, h = IMG
        s += faisceau(OBJECTIF, x, y, x + w, y + h) + film_train(x, y, w, h, avance)
    s += devant
    return s + gueridon(GX, 300, SOL, 56) + projecteur(GX, 300, 1.1, allume=noir)


def fiston_popcorn(yeux='ouverts', bouche='sourire', vole=False):
    """Fiston qui tient son bol de pop-corn à deux mains (repère de fiston)."""
    return fiston('clap', yeux, bouche) + bol_popcorn(0, 52, .9, vole)


def cases():
    # Case 1 : la séance se prépare
    c1 = (piece() + ecran()
          + g(fiston('haut', 'etoiles', 'ouverte'), FX, FY, 1.4)
          + g(papa(bras_d='coucou', bras_g='bas', bouche='parle', sourcils='hauts'), PX, PY, 1.5, sx=-1.5)
          + recitatif(12, 12, 322, 'Lundi 28 décembre : journée du court métrage', 13)
          + bulle(188, 50, 204, ['Il y a 131 ans : la', 'toute première séance', 'de cinéma !'], QP)
          + bulle(30, 150, 160, ['Du cinéma à la', 'maison ? Youpi !'], QF))

    # Case 2 : le train arrive en gare
    c2 = (piece(True) + ecran(.62)
          + g(fiston_popcorn('fermes', 'ouverte'), FX, FY, 1.4)
          + g(papa(bras_d='haut', bras_g='bas', bouche='parle', sourcils='hauts'), PX, PY, 1.5, sx=-1.5)
          + bulle(188, 24, 204, ['Les premiers', 'spectateurs croyaient', "qu'il allait sortir !"], QP)
          + bulle(190, 136, 128, ['Ha ha ! Rien', "ne sort d'un", 'écran !'], QF))

    # Case 3 : quelqu'un derrière le drap
    # le sanglier, tourné vers la gauche derrière le drap : ses pattes dépassent sous l'ourlet, sa queue passe par la fente
    derriere = ('<defs><clipPath id="derriere-drap"><rect x="' + str(X0) + '" y="0" width="' + str(X1 - X0) + '" height="400"/></clipPath></defs>'
                '<g clip-path="url(#derriere-drap)">' + g(sanglier(), 54, 348, 2.6) + '</g>')
    queue = ('<defs><clipPath id="queue-fente"><rect x="' + str(FENTE) + '" y="0" width="200" height="400"/></clipPath></defs>'
             '<g clip-path="url(#queue-fente)">' + g('<path d="M16 -15 q5 -2 3 3" stroke="#444441" stroke-width="1.5" fill="none" stroke-linecap="round"/>', 54, 348, 2.6) + '</g>')
    c3 = (piece(True) + ecran(.82, derriere, queue)
          + g(fiston_popcorn('ouverts', 'sourire'), FX, FY, 1.4)
          + g(papa(bras_d='haut', bras_g='bas', yeux='fermes', bouche='parle', sourcils='hauts'), PX, PY, 1.5, sx=-1.5)
          + bulle(30, 24, 186, ['Et toi, papa,', 'tu aurais eu peur ?'], QF)
          + bulle(240, 110, 152, ['Moi ? Jamais !', 'Même pas peur !'], QP))

    # Case 4 : il sort de l'écran
    # le sanglier passe la tête et la patte par la fente : un liseré clair le détache de la locomotive du film
    halo = '<g stroke="#FFF6CC" stroke-width="1.5" stroke-linejoin="round">' + sanglier(coucou=True) + '</g>'
    sortie = ('<defs><clipPath id="sortie-drap"><rect x="' + str(FENTE) + '" y="0" width="300" height="400"/></clipPath></defs>'
              f'<g clip-path="url(#sortie-drap)">{g(halo, 72, 208, 3.4, sx=-3.4)}{g(sanglier(coucou=True), 72, 208, 3.4, sx=-3.4)}</g>'
              f'<path d="M{FENTE} 128 Q{FENTE + 5} 168 {FENTE} 212" stroke="#EFEDE6" stroke-width="1.6" fill="none" opacity=".8"/>')
    bond = '<path d="M326 380 L320 392 M350 382 L350 396 M374 380 L380 392" stroke="#B5D4F4" stroke-width="2.5" stroke-linecap="round"/>'
    c4 = (piece(True) + ecran(1.0) + sortie
          + g(fiston_popcorn('etoiles', 'ouverte', vole=True), FX, FY, 1.4)
          + bond + g(papa(bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='inquiets', ebouriffe=True, sueur=True), PX, PY - 18, 1.5, sx=-1.5)
          + onomatopee(334, 168, 'AAAH !', 30, '#E8473F', 6)
          + bulle(14, 18, 135, ['Moien !', 'Tchou tchou !'], (124, 124))
          + bulle(196, 30, 177, ['Papa a eu peur,', 'comme les premiers', 'spectateurs !'], QF))
    return [c1, c2, c3, c4]
