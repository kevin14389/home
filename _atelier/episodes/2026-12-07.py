"""Le mode Noël (2026-12-07)."""
from decors import *

TITRE = 'Le mode Noël'
TEXTES = [
    '6 décembre, 23 h 59. Papa dort dans son lit, bonnet de nuit sur la tête ; le réveil affiche 23:59.',
    "Minuit pile : la guirlande s'allume, un sapin brille et l'enceinte annonce « Mode Noël activé ! ». Papa se réveille en sursaut, les bras en l'air.",
    "Papa, téléphone en main : « Mais qui a programmé ça à minuit pile ?! ». Fiston, à la porte avec son bonnet de Noël : « C'est toi, papa ! »",
    'Pendant ce temps, dehors : la maison illuminée sous la neige, et le sanglier en bonnet rouge qui lance « Schéi Chrëschtdeeg ! »',
]


def cases():
    c1 = (chambre() + lit(195, bras_d='bas', bras_g='cote', yeux='fermes', bouche='plat', chapeau='nuit')
          + table_de_nuit(306, '23:59') + zzz(258, 168) + recitatif(12, 12, 196, '6 décembre, 23 h 59'))
    c2 = (chambre(noel=True) + sapin(70, 352, 1.55)
          + lit(195, bras_d='haut', bras_g='haut', yeux='grands', bouche='O', chapeau='nuit', ebouriffe=True, sourcils='hauts')
          + table_de_nuit(306)
          + '<rect x="306" y="276" width="48" height="26" rx="5" fill="#2C2C2A"/>'
          + f'<text x="330" y="295" text-anchor="middle" font-family="\'DejaVu Sans Mono\',Consolas,monospace" font-size="15" font-weight="700" fill="#E8473F">00:00</text>'
          + '<rect x="358" y="266" width="34" height="36" rx="4" fill="#2C2C2A"/><rect x="361" y="269" width="28" height="24" rx="2" fill="#FAC775"/>'
          + sapin(375, 291, .28) + note(320, 220, .9) + note(345, 196, 1.1, '#E8473F') + note(300, 186, .8, '#5CC98A')
          + marque(126, 150, '!?', '#E8473F', 34)
          + bulle(208, 70, 180, ['Mode Noël activé !'], (374, 262)))
    c3 = (chambre(noel=True, fenetre=False)
          + '<rect x="10" y="118" width="116" height="236" fill="#8A5A2B"/><rect x="18" y="126" width="100" height="228" fill="#F3D9A8"/>'
          + g(fiston('clap', 'ouverts', 'ouverte', 'noel'), 68, 210, 2.05)
          + lit(272, bras_d='tel', bras_g='cote', yeux='ouverts', bouche='parle', chapeau='nuit', ebouriffe=True, sourcils='fronces')
          + bulle(150, 16, 242, ['Mais qui a programmé', 'ça à minuit pile ?!'], (262, 152))
          + bulle(12, 96, 128, ["C'est toi,", 'papa !'], (66, 176)))
    c4 = (ext_nuit(neige=True, lune=False)
          + '<g transform="translate(140,160) scale(1.3) translate(-360,-168)">' + maison(eclairee=True, noel=True) + '</g>'
          + flocons(70) + g(sanglier(coucou=True, bonnet=True), 122, 352, 3.2)
          + recitatif(12, 12, 226, 'Pendant ce temps, dehors…')
          + bulle(12, 160, 220, ['Schéi Chrëschtdeeg !'], (78, 252)))
    return [c1, c2, c3, c4]
