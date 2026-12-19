"""Sapin introuvable (2026-12-19)."""
from decors import *

TITRE = 'Sapin introuvable'
TEXTES = [
    "Samedi 19 décembre, journée « Cherche un sapin ». En pleine forêt d'Ardenne, sous la neige, entouré de dizaines de sapins, papa tient son téléphone : « Mon appli va nous trouver un sapin ! ». Fiston, les yeux ronds : « Euh… papa ? On est dans la forêt ! »",
    "Papa, inquiet, regarde son téléphone, qui affiche « Sapins trouvés : 0 » : « Aucun sapin… Bizarre ! ». À côté de lui, fiston, les bras en l'air au milieu des arbres : « Trouvé ! Trouvé ! Et encore trouvé ! »",
    "Fiston montre du doigt un drôle de sapin, d'où dépassent un groin et quatre pattes : « Papa ! Ce sapin a des pattes ! ». Papa reste bouche bée. C'est le sanglier, déguisé en sapin : « Moien… Zut, trouvé ! À vous de vous cacher ! »",
    "Papa et fiston se sont déguisés en sapins, avec un chapeau pointu et une étoile. « DING ! » Le téléphone de papa s'allume : « Sapins trouvés : 1 ». Papa, les yeux ronds, fait la grimace. Fiston, hilare : « Elle marche, ton appli ! ». Le sanglier arrive en levant la patte : « Moien ! Trouvés ! »",
]

PY, PS = 225, 1.5        # papa : pieds à y = 372
FY, FS = 265.6, 1.4      # fiston : pieds à y = 372
SOL = 372


def papa_bonnet(**kw):
    return papa(**kw) + bonnet_laine()


def fiston_bonnet(*a):
    return fiston(*a) + bonnet_laine('#4FA3E0', 16.5, 3, 22)


def cases():
    # Case 1 : en pleine forêt, papa sort son appli
    c1 = (foret_neige()
          + g(papa_bonnet(bras_d='tel', bras_g='cote', bouche='sourire', sourcils='hauts'), 118, PY, PS)
          + g(fiston_bonnet('bas', 'grands', 'plate'), 276, FY, FS)
          + recitatif(12, 12, 376, 'Samedi 19 décembre : journée « Cherche un sapin »', 12.5)
          + bulle(14, 56, 182, ['Mon appli va nous', 'trouver un sapin !'], (116, 180))
          + bulle(204, 128, 184, ['Euh… papa ? On est', 'dans la forêt !'], (276, 234)))

    # Case 2 : zéro sapin pour l'appli, des tas pour fiston
    c2 = (foret_neige(((16, 320, 1.2), (236, 322, 1.1), (376, 318, 1.4)))
          + g(papa_bonnet(bras_d='tel', bras_g='bas', bouche='plat', sourcils='inquiets'), 84, PY, PS)
          + g(fiston_bonnet('haut', 'fermes', 'ouverte'), 304, FY, FS)
          + bulle(12, 16, 150, ['Aucun sapin…', 'Bizarre !'], (84, 180))
          + ecran_tel(142, 142, 122, 'Sapins trouvés', '0', '#E8473F', (134, 247))
          + bulle(206, 70, 182, ['Trouvé ! Trouvé !', 'Et encore trouvé !'], (304, 234)))

    # Case 3 : un sapin avec des pattes
    c3 = (foret_neige(((14, 318, 1.2), (392, 312, 1.1)))
          + g(papa_bonnet(bras_d='tel', bras_g='bas', yeux='grands', bouche='O', sourcils='hauts'), 68, PY, PS)
          + g(sanglier_sapin(), 322, SOL, 3)
          + g(fiston_bonnet('cote', 'ouverts', 'ouverte'), 176, FY, FS)
          + bulle(12, 40, 160, ['Papa ! Ce sapin', 'a des pattes !'], (172, 234))
          + bulle(182, 104, 208, ['Moien… Zut, trouvé !', 'À vous de vous cacher !'], (244, 318)))

    # Case 4 : l'appli trouve enfin un sapin
    c4 = (foret_neige(((386, 312, 1.1),))
          + g(papa(bras_d='tel', bras_g='bas', yeux='grands', bouche='grimace', sourcils='inquiets') + costume_sapin(), 84, PY, PS)
          + g(fiston('clap', 'fermes', 'ouverte') + costume_sapin(True), 200, FY, FS)
          + g(sanglier(coucou=True), 334, SOL, 2.7)
          + onomatopee(78, 56, 'DING !', 34, '#E8473F', -8)
          + ecran_tel(14, 80, 122, 'Sapins trouvés', '1', '#3B8A2E', (130, 246))
          + bulle(164, 92, 146, ['Elle marche,', 'ton appli !'], (202, 206))
          + bulle(268, 188, 122, ['Moien !', 'Trouvés !'], (288, 284)))
    return [c1, c2, c3, c4]
