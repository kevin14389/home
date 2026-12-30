"""Gudde Rutsch ! (2026-12-30)."""
from decors import *

TITRE = 'Gudde Rutsch !'
TEXTES = [
    "Mercredi 30 décembre, veille de la Saint-Sylvestre. Le matin dans la cuisine, à côté de l'éphéméride accrochée au mur, qui affiche « 30 DÉC », papa tient sa tasse de café : « Au Luxembourg, avant le Nouvel An, on se dit : “Gudde Rutsch !” ». Fiston, perplexe : « Gudde… quoi ? »",
    "Papa, les yeux fermés et l'air savant, lève la main : « Ça veut dire : “Bonne glissade dans la nouvelle année !” ». Fiston, des étoiles dans les yeux et les bras en l'air : « Une glissade ?! Youpi ! »",
    "Papa sort saler l'allée verglacée devant la maison. Fiston le regarde depuis la porte d'entrée. Papa, en bonnet, glisse sur la glace : les pieds en l'air et les bras qui moulinent, il lâche son sac de sel qui s'envole. « ZIIIP ! ». Papa, les yeux ronds : « Mais non, c'est une image ! Personne ne glisse pour de vr… »",
    "Une glissade plus tard, papa a fini au bout de l'allée, enfoncé jusqu'aux épaules dans un tas de neige, les yeux ronds, son sac de sel renversé à côté de lui. Sur le seuil, fiston, des étoiles dans les yeux et les bras en l'air : « Gudde Rutsch, papa ! Avec un jour d'avance ! ». Le sanglier, à côté du tas de neige, brandit un carton de jury marqué « 10 » : « Moien ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
PS, FS = 1.5, 1.4
PORTE = (22, 184, 78)   # embrasure de la porte d'entrée : x, haut, largeur
FX = PORTE[0] + PORTE[2] / 2


def cuisine_matin():
    return cuisine(fenetre=(268, 74)) + calendrier_mural(182, 146)


def dehors(gosse):
    x, y, w = PORTE
    return (ext_neige() + facade_jour(0, 128, 128, SOL)
            + porte_entree_ouverte(x, y, w, SOL, gosse)
            + allee_verglas(100, 400, SOL))


def papa_glisse(cx, cy, angle, **kw):
    """Papa qui part en arrière, le milieu du corps (y = 50 dans son repère) en (cx, cy), penché de angle degrés."""
    return (f'<g transform="translate({cx},{cy}) rotate({angle})">'
            + g(papa(**kw) + bonnet_laine(), 0, -50 * PS, PS) + '</g>')


def cases():
    # Case 1 : la leçon de luxembourgeois du jour
    c1 = (cuisine_matin()
          + g(papa(bras_d='tasse', bras_g='cote', bouche='parle', sourcils='hauts'), 100, PY, PS)
          + g(fiston('bas', 'ouverts', 'ouverte'), 300, FY, FS, sx=-FS)
          + recitatif(12, 12, 376, 'Mercredi 30 décembre : veille de la Saint-Sylvestre', 12.5)
          + bulle(14, 48, 230, ['Au Luxembourg, avant le', 'Nouvel An, on se dit :', '“Gudde Rutsch !”'], (106, 200))
          + bulle(234, 196, 140, ['Gudde… quoi ?'], (298, 255)))

    # Case 2 : bonne glissade
    c2 = (cuisine_matin()
          + g(papa(bras_d='coucou', bras_g='cote', yeux='fermes', bouche='parle', sourcils='hauts'), 100, PY, PS)
          + g(fiston('haut', 'etoiles', 'ouverte'), 300, FY, FS)
          + bulle(14, 46, 212, ['Ça veut dire :', '“Bonne glissade dans', 'la nouvelle année !”'], (102, 200))
          + bulle(232, 184, 156, ['Une glissade ?!', 'Youpi !'], (298, 254)))

    # Case 3 : personne ne glisse pour de vrai
    traces = '<path d="M108 381 L262 375 M110 387 L270 381" stroke="#8EBEE0" stroke-width="2.2" stroke-linecap="round"/>'
    vitesse = ''.join(f'<path d="M{x0} {y} l38 -2" stroke="#7FA0B8" stroke-width="2.4" stroke-linecap="round"/>'
                      for x0, y in [(128, 318), (140, 334), (124, 350)])
    c3 = (dehors(g(fiston('bas', 'grands', 'cri'), FX, FY, FS))
          + traces + vitesse
          + papa_glisse(238, 292, -45, bras_d='haut', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts')
          + sac_sel(284, 176, 1.05, 38) + grains_sel(250, 196, 304, 236, 16, 6)
          + onomatopee(342, 274, 'ZIIIP !', 28, '#E8473F', -8)
          + recitatif(12, 12, 262, "Papa sort saler l'allée verglacée…", 13)
          + bulle(184, 50, 202, ["Mais non, c'est une", 'image ! Personne ne', 'glisse pour de vr…'], (210, 214)))

    # Case 4 : dix sur dix
    papa_neige = (papa(bras_d='bas', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts') + bonnet_laine()
                  + '<ellipse cx="-2" cy="-24" rx="13" ry="4.5" fill="#FFFFFF"/><ellipse cx="12" cy="-16" rx="6" ry="3" fill="#FFFFFF"/>')
    c4 = (dehors(g(fiston('haut', 'etoiles', 'ouverte'), FX, FY, FS))
          + '<path d="M108 381 L280 376 M110 387 L284 383" stroke="#8EBEE0" stroke-width="2.2" stroke-linecap="round"/>'
          + g(papa_neige, 338, 250, PS)
          + congere(262, 414, 318)
          + sac_sel(368, 342, .95, 72) + grains_sel(324, 354, 364, 374, 12, 9, '#F7F5EF', '#8E8B82')
          + carton_note(239, 297, '10', angle=10)
          + g(sanglier(coucou=True), 176, SOL, 3, sx=-3)
          + recitatif(12, 12, 196, 'Une glissade plus tard…', 13)
          + bulle(12, 148, 220, ['Gudde Rutsch, papa !', "Avec un jour d'avance !"], (64, 254))
          + bulle(116, 228, 92, ['Moien !'], (212, 298)))
    return [c1, c2, c3, c4]
