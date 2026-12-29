"""Tout est coché ! (2026-12-29)."""
from decors import *

TITRE = 'Tout est coché !'
TEXTES = [
    "Mardi 29 décembre, journée du tic-tac. Dans le salon, à côté du sapin, l'horloge murale fait « TIC TAC ». Papa tient à bout de bras une liste interminable, titrée « 2026 », qui pend jusqu'au sol et se déroule par terre jusqu'aux pieds de fiston : « Journée du tic-tac ! Plus que 2 jours pour finir ma liste 2026 ! ». Fiston, les yeux ronds : « Tout ça ?! »",
    "Papa, en sueur et les sourcils inquiets, lit le haut de sa liste « À faire en 2026 » : « Ranger le garage », « Réparer le volet », « Trier les câbles », « Vider le grenier », et des dizaines d'autres lignes, toutes avec une case vide. L'horloge fait « TIC TAC ! ». Papa : « Garage, volet, câbles… Rien n'est coché ! ». Fiston brandit sa petite liste, dont les trois lignes sont cochées en vert : « Moi, j'ai déjà tout coché ! »",
    "Fiston montre sa liste « Ma liste 2026 » : « Bonhomme de neige », « Manger de la bûche » et « Gagner aux cartes », toutes cochées en vert. Papa la montre du doigt, les yeux ronds : « Tout coché ?! Mais comment tu fais ? ». Fiston, les yeux fermés, l'air malin : « Facile : je l'ai écrite ce matin ! »",
    "Papa a jeté sa longue liste dans la corbeille à papier, d'où elle dépasse. Il brandit fièrement une nouvelle liste, « Ma liste 2026 » : « Lire ma liste », « Paniquer » et « Écouter fiston », toutes cochées en vert. Papa, les yeux fermés et tout content : « Nouvelle liste : tout est coché ! ». Fiston applaudit : « Bravo papa ! Tu apprends vite ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PS, FS = 1.5, 1.4


def main_haut(px):
    """Main levée de papa (bras_d='haut') quand il est en (px, PY) à l'échelle 1,5."""
    return px + 34 * PS, PY + 15 * PS


def main_fiston(fx):
    """Main levée de fiston (pose 'cote', en miroir : tourné vers la gauche) quand il est en (fx, FY)."""
    return fx - 23.1 * FS, FY + 36 * FS


def poing(x, y, r=6.75):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{PEAU}"/>'


def cases():
    # Case 1 : la liste interminable
    px, fx = 96, 300
    mx, my = main_haut(px)
    c1 = (salon(fenetre=None) + horloge(330, 100, 26, 10, 10) + onomatopee(330, 156, 'TIC TAC', 16, '#8A5A2B', -6)
          + sapin_salon(378, 362, 1.2)
          + g(papa(bras_d='haut', bras_g='cote', bouche='parle', sourcils='hauts'), px, PY, PS)
          + liste_longue(mx - 5, my - 5, 38, SOL, 80, '2026', taille=9) + poing(mx, my)
          + g(fiston('bas', 'grands', 'ouverte'), fx, FY, FS, sx=-FS)
          + recitatif(12, 12, 300, 'Mardi 29 décembre : journée du tic-tac', 13)
          + bulle(14, 50, 206, ['Journée du tic-tac !', 'Plus que 2 jours pour', 'finir ma liste 2026 !'], (100, 198))
          + bulle(246, 192, 110, ['Tout ça ?!'], (296, 254)))

    # Case 2 : rien n'est coché
    px, fx = 80, 334
    mx, my = main_haut(px)
    hx, hy = main_fiston(fx)
    petite = liste(hx - 44, hy - 52, 44, ['', '', ''], coches=(0, 1, 2), taille=9)
    c2 = (salon(fenetre=None) + horloge(340, 90, 28, 10, 40) + onomatopee(276, 154, 'TIC TAC !', 24, '#E8473F', -6)
          + g(papa(bras_d='haut', bras_g='cote', yeux='grands', bouche='parle', sourcils='inquiets', sueur=True), px, PY, PS)
          + liste_longue(mx - 5, my - 5, 126, SOL, 34, 'À faire en 2026',
                         ['Ranger le garage', 'Réparer le volet', 'Trier les câbles', 'Vider le grenier'], 11) + poing(mx, my)
          + g(fiston('cote', 'ouverts', 'ouverte'), fx, FY, FS, sx=-FS)
          + petite + poing(hx, hy, 5)
          + bulle(14, 40, 214, ['Garage, volet, câbles…', "Rien n'est coché !"], (84, 198))
          + bulle(238, 190, 146, ["Moi, j'ai déjà", 'tout coché !'], (326, 254)))

    # Case 3 : le secret de fiston
    px, fx = 80, 332
    hx, hy = main_fiston(fx)
    c3 = (salon(fenetre=None) + horloge(44, 140, 20, 10, 50)
          + liste(142, 228, 156, ['Bonhomme de neige', 'Manger de la bûche', 'Gagner aux cartes'],
                  coches=(0, 1, 2), titre='Ma liste 2026', taille=12, angle=-3)
          + g(papa(bras_d='pointe', bras_g='cote', yeux='grands', bouche='parle', sourcils='hauts'), px, PY, PS)
          + g(fiston('cote', 'fermes', 'sourire'), fx, FY, FS, sx=-FS) + poing(hx, hy, 5)
          + bulle(14, 30, 214, ['Tout coché ?!', 'Mais comment tu fais ?'], (84, 198))
          + bulle(208, 128, 172, ["Facile : je l'ai", 'écrite ce matin !'], (330, 254)))

    # Case 4 : papa a compris
    px, fx = 86, 334
    mx, my = main_haut(px)
    c4 = (salon(fenetre=None) + horloge(346, 70, 24, 11, 0) + onomatopee(346, 122, 'TIC TAC', 15, '#8A5A2B', -6)
          + corbeille(36, SOL, 1.1)
          + g(papa(bras_d='haut', bras_g='cote', yeux='fermes', bouche='sourire', sourcils='hauts'), px, PY, PS)
          + liste(mx - 5, my - 5, 150, ['Lire ma liste', 'Paniquer', 'Écouter fiston'],
                  coches=(0, 1, 2), titre='Ma liste 2026', taille=12) + poing(mx, my)
          + g(fiston('clap', 'fermes', 'ouverte'), fx, FY, FS, sx=-FS)
          + bulle(14, 36, 166, ['Nouvelle liste :', 'tout est coché !'], (90, 198))
          + bulle(214, 150, 158, ['Bravo papa ! Tu', 'apprends vite !'], (330, 254)))
    return [c1, c2, c3, c4]
