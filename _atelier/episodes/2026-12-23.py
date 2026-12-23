"""La Nuit des radis (2026-12-23)."""
from decors import *

TITRE = 'La Nuit des radis'
TEXTES = [
    "Mercredi 23 décembre, Nuit des radis au Mexique. Dans la cuisine, un bol de radis est posé sur la table. Papa le montre du doigt : « Au Mexique, ce soir, c'est la Nuit des radis : on les sculpte ! ». Fiston brandit fièrement un radis sculpté en sanglier, avec un groin, des défenses et ses fanes en guise de crinière : « Regarde : mon sanglier en radis ! »",
    "Le soir, sur la terrasse, le sanglier en radis est exposé sur la table de jardin enneigée, face à la caméra fixée au mur de la maison. Le téléphone de papa affiche « Caméra terrasse : Sanglier détecté ! ». Papa, les yeux ronds, reste bouche bée. Fiston, des étoiles dans les yeux et les bras en l'air : « Ta caméra le prend pour un vrai ! »",
    "Papa, les sourcils froncés, pianote sur son téléphone, qui affiche « Caméra terrasse : Appris : RADIS » : « Bête caméra ! Je t'apprends : ça, c'est un RADIS ! ». Fiston, près de la maison, n'a pas l'air convaincu.",
    "Cette nuit-là, sur l'image de la caméra de la terrasse, le 23/12 à 23:58 : le vrai sanglier est venu à côté du radis sculpté et fait coucou à la caméra. La caméra les encadre tous les deux avec l'étiquette « radis » et affiche « 2 radis détectés ». Le sanglier : « Moien ! Radis toi-même ! »",
]

SOL = 372
PY, FY = 225, 265.6     # papa à l'échelle 1,5 et fiston à l'échelle 1,4 : pieds à y=372
FEN = (24, 54)


def terrasse_soir():
    """La terrasse le soir : mur de la maison à gauche avec sa fenêtre éclairée et sa caméra, jardin enneigé derrière."""
    return (ext_nuit(neige=True, lune=False)
            + facade_nuit(0, 118, 96, 334)
            + fenetre_soir(14, 142, 56, 74, croisillon=True)
            + camera_murale(112, 128, 1.3)
            + terrasse()
            + flocons(26, 4))


def deck_nuit():
    """Le plancher de la terrasse vu par la caméra, saupoudré de neige (pieds vers y=342)."""
    s = '<rect x="0" y="318" width="400" height="82" fill="#4A3320"/>'
    s += ''.join(f'<path d="M0 {326 + i * 13} L400 {326 + i * 13}" stroke="#36251A" stroke-width="2"/>' for i in range(6))
    s += '<path d="M0 318 L400 318 L400 323 Q300 327 200 322 Q100 327 0 323 Z" fill="#FFFFFF" opacity=".9"/>'
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="2.2" fill="#FFFFFF" opacity=".55"/>' for x, y, r in [(40, 352, 14), (270, 364, 18), (360, 388, 12), (120, 392, 16)])
    return s


def cases():
    # Case 1 : la tradition du jour, et le chef-d'œuvre de fiston
    c1 = (cuisine(FEN) + table_cuisine(140, 252) + bol_radis(196, 296, 1.15)
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), 318, PY, 1.5, sx=-1.5)
          + g(fiston('haut', 'ouverts', 'ouverte'), 74, FY, 1.4)
          + radis_sanglier(124, 284, 1.3)
          + recitatif(12, 12, 376, 'Mercredi 23 décembre : Nuit des radis au Mexique', 12)
          + bulle(152, 50, 236, ['Au Mexique, ce soir,', "c'est la Nuit des radis :", 'on les sculpte !'], (312, 196))
          + bulle(10, 150, 186, ['Regarde : mon', 'sanglier en radis !'], (70, 252)))

    # Case 2 : la caméra se trompe
    c2 = (terrasse_soir()
          + '<path d="M146 147 L338 212 L338 292 Z" fill="#F5C542" opacity=".09"/>'
          + table_jardin(300, 290, SOL, 76) + radis_sanglier(300, 287, 1.3)
          + g(papa(bras_d='tel', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts'), 106, PY, 1.5)
          + g(fiston('haut', 'etoiles', 'ouverte'), 212, FY, 1.4)
          + notif_camera(146, 18, 232, 'Sanglier détecté !', (152, 238))
          + bulle(200, 110, 177, ['Ta caméra le prend', 'pour un vrai !'], (222, 252)))

    # Case 3 : papa corrige sa caméra
    c3 = (terrasse_soir()
          + table_jardin(345, 290, SOL, 76) + radis_sanglier(345, 287, 1.3)
          + g(fiston('bas', 'ouverts', 'plate'), 96, FY, 1.4)
          + g(papa(bras_d='tel', bras_g='cote', bouche='parle', sourcils='fronces'), 230, PY, 1.5)
          + notif_camera(196, 16, 192, 'Appris : RADIS', (276, 238), '#2E9E5B')
          + bulle(10, 96, 186, ['Bête caméra !', "Je t'apprends : ça,", "c'est un RADIS !"], (222, 206)))

    # Case 4 : ce que voit la caméra cette nuit-là
    c4 = (ext_nuit(neige=True, lune=False) + deck_nuit()
          + table_jardin(322, 272, 342, 72) + radis_sanglier(322, 268, 1.3)
          + g(sanglier(coucou=True, couleur='#5E5D58'), 150, 342, 3.2, sx=-3.2)
          + ecran_camera('CAM TERRASSE  23/12  23:58', 'REC', '2 radis détectés')
          + detection(76, 226, 182, 124, 'radis 99 %')
          + detection(286, 204, 72, 70, 'radis 97 %')
          + bulle(44, 110, 160, ['Moien !', 'Radis toi-même !'], (196, 258)))
    return [c1, c2, c3, c4]
