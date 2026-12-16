"""La boîte inutile (2026-12-16)."""
from decors import *

TITRE = 'La boîte inutile'
TEXTES = [
    "Mercredi 16 décembre, journée du jouet idiot. Le soir dans le salon, à côté du sapin illuminé et du lampadaire allumé, fiston tient fièrement une petite boîte en bois avec un interrupteur. Papa la montre du doigt : « C'est quoi, cette boîte ? ». Fiston : « Pour la journée du jouet idiot : une boîte inutile ! »",
    "Fiston appuie sur l'interrupteur : « CLIC ! ». Aussitôt, le couvercle s'ouvre et une petite main mécanique sort pour remettre l'interrupteur sur arrêt : « CLAC ! ». Fiston : « J'allume… et elle s'éteint toute seule ! ». Papa, les yeux ronds, reste bouche bée.",
    "La boîte est posée sur un guéridon, avec des ondes wifi au-dessus. Papa, téléphone en main, ravi : « Fascinant ! Je la connecte à la domotique ! ». Fiston, les yeux ronds : « Oh oh… »",
    "Le salon est plongé dans le noir : le sapin et le lampadaire sont éteints. Sur le guéridon, la petite main sort de la boîte : « CLAC ! ». Papa, en sueur, son téléphone allumé à la main : « Dès que j'allume, elle éteint tout ! ». Fiston applaudit, les yeux fermés : « Bravo ! Tu as inventé la maison inutile ! »",
]

PAPA = (150, 225, 1.5)
FISTON = (285, 265.6)   # tourné vers papa (miroir)
QP = (140, 194)         # pointe des bulles de papa
QF = (282, 250)         # pointe des bulles de fiston
NUIT = '<rect width="400" height="400" fill="#081828" opacity="{}"/>'


def piece(allume=True):
    return (salon(fenetre=(232, 62)) + sapin_salon(50, 360, 1.6, allume)
            + lampadaire(368, 372, 150, allume))


def fist(*a, boite=None):
    """Fiston ; boite=False ou True : il tient la boîte inutile (True : la petite main sort)."""
    s = fiston(*a)
    if boite is not None:
        s += (boite_inutile(0, 66, .8, main=boite)
              + f'<circle cx="-19.7" cy="56.2" r="3.6" fill="{PEAU}"/><circle cx="19.7" cy="56.2" r="3.6" fill="{PEAU}"/>')
    return g(s, *FISTON, 1.4, sx=-1.4)


def cases():
    c1 = (piece()
          + g(papa(bras_d='pointe', bras_g='cote', bouche='parle', sourcils='hauts'), *PAPA)
          + fist('bas', 'ouverts', 'sourire', boite=False)
          + recitatif(12, 12, 376, 'Mercredi 16 décembre : journée du jouet idiot', 12)
          + bulle(30, 112, 146, ["C'est quoi,", 'cette boîte ?'], QP)
          + bulle(196, 118, 186, ['Pour la journée du', 'jouet idiot : une', 'boîte inutile !'], QF))

    c2 = (piece()
          + g(papa(bras_d='bas', bras_g='cote', yeux='grands', bouche='O', sourcils='hauts'), *PAPA)
          + fist('bas', 'ouverts', 'sourire', boite=True)
          + onomatopee(230, 322, 'CLIC !', 22, '#4FA3E0', -8)
          + onomatopee(344, 300, 'CLAC !', 24, '#E8473F', 8)
          + bulle(172, 120, 212, ['J\'allume… et elle', 's\'éteint toute seule !'], QF))

    c3 = (piece()
          + gueridon(222, 310) + boite_inutile(222, 310, 1.05, wifi=True)
          + g(papa(bras_d='tel', bras_g='cote', bouche='parle', sourcils='hauts'), *PAPA)
          + fist('bas', 'grands', 'plate')
          + bulle(14, 104, 178, ['Fascinant ! Je la', 'connecte à la', 'domotique !'], QP)
          + bulle(246, 178, 88, ['Oh oh…'], QF))

    lueur = ('<circle cx="196" cy="255" r="17" fill="#B5D4F4" opacity=".3"/>'
             '<rect x="189" y="244.2" width="13.5" height="21" rx="1.5" fill="#CFE6FA"/>')
    c4 = (piece(False) + gueridon(236, 310) + NUIT.format(.6)
          + boite_inutile(236, 310, 1.05, main=True)
          + g(papa(bras_d='tel', bras_g='cote', yeux='grands', bouche='grimace', sourcils='inquiets', sueur=True), *PAPA)
          + fist('clap', 'fermes', 'sourire')
          + NUIT.format(.2) + lueur
          + onomatopee(226, 236, 'CLAC !', 24, '#E8473F', 8)
          + bulle(14, 88, 178, ['Dès que j\'allume,', 'elle éteint tout !'], QP)
          + bulle(184, 148, 204, ['Bravo ! Tu as inventé', 'la maison inutile !'], QF))
    return [c1, c2, c3, c4]
