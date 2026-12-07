"""Intrus sur la terrasse (2026-12-09)."""
from decors import *

TITRE = 'Intrus sur la terrasse'
TEXTES = [
    'En pleine nuit, le téléphone affiche « Caméra terrasse, mouvement détecté, 02:47 ». Papa, à moitié endormi : « Hein… ? »',
    'Sur la terrasse, en pyjama rayé et bonnet de nuit, papa braque sa lampe torche : « Qui va là ?! »',
    'Le faisceau révèle le sanglier, qui fait coucou de la patte : « Coucou ! ». Papa sursaute.',
    'Au matin dans la cuisine, papa fatigué boit son café. Fiston, tablette en main : « Papa, le sanglier a encore fait 37 coucous à la caméra ! ». Papa : « Je vais lui créer un compte Home Assistant. »',
]


def cases():
    notif = ('<path d="M322 106 L336 286 L344 106 Z" fill="#fff" stroke="#2C2C2A" stroke-width="2" stroke-linejoin="round"/>'
             '<rect x="196" y="30" width="194" height="78" rx="12" fill="#fff" stroke="#2C2C2A" stroke-width="2"/>'
             '<path d="M323.5 104.5 L336 270 L342.5 104.5 Z" fill="#fff"/>'
             '<rect x="210" y="56" width="22" height="16" rx="3" fill="#2C2C2A"/><circle cx="221" cy="64" r="4.2" fill="#85B7EB"/><rect x="215" y="52" width="8" height="5" rx="1.5" fill="#2C2C2A"/>'
             f'<text x="242" y="56" font-family="{POLICE_BULLE}" font-size="14" font-weight="800" fill="#2C2C2A">Caméra terrasse</text>'
             f'<text x="242" y="75" font-family="{POLICE_BULLE}" font-size="13" font-weight="600" fill="#2C2C2A">Mouvement détecté</text>'
             f'<text x="242" y="94" font-family="{POLICE_BULLE}" font-size="12" font-weight="600" fill="#888780">02:47</text>')
    c1 = (chambre() + lit(188, bras_d='bas', bras_g='cote', yeux='fatigues', bouche='plat', chapeau='nuit', sourcils='hauts')
          + table_de_nuit(306) + '<circle cx="336" cy="296" r="30" fill="#85B7EB" opacity=".28"/><rect x="319" y="291" width="34" height="11" rx="2.5" fill="#2C2C2A"/><rect x="321" y="292.5" width="30" height="8" rx="1.5" fill="#B5D4F4"/>'
          + notif + bulle(30, 126, 96, ['Hein… ?'], (150, 172)))
    porte = ('<rect x="0" y="118" width="84" height="214" fill="url(#cladN)"/><rect x="0" y="110" width="94" height="10" fill="#2C2C2A"/>'
             '<rect x="16" y="196" width="46" height="136" fill="#633806"/><rect x="21" y="201" width="36" height="131" fill="#FAC775"/>')
    faisceau = '<path d="M243 305 L243 314 L400 392 L400 228 Z" fill="#FAC775" opacity=".3"/>'
    pj = dict(pull='url(#pyj)', chapeau='nuit')
    c2 = (ext_nuit() + porte + terrasse() + faisceau
          + g(papa(bras_d='lampe', bras_g='cote', sourcils='fronces', bouche='plat', **pj), 150, 238, 1.5)
          + f'<text x="118" y="398" font-family="{POLICE_BULLE}" font-size="12" font-style="italic" font-weight="700" fill="#B5D4F4">tip… tap…</text>'
          + bulle(110, 40, 160, ['Qui va là ?!'], (162, 222)))
    c3 = (ext_nuit() + terrasse() + g(sanglier(coucou=True), 300, 372, 3.3)
          + '<path d="M133 302 L133 312 L400 400 L400 214 Z" fill="#FAC775" opacity=".3"/>'
          + g(papa(bras_d='lampe', bras_g='haut', yeux='grands', bouche='O', sourcils='hauts', **pj), 40, 236, 1.5)
          + marque(70, 196, '!!', '#E8473F', 36)
          + bulle(232, 152, 122, ['Coucou !'], (246, 286)))
    cuisine = ('<rect width="400" height="400" fill="#F6E7D8"/>'
               '<rect x="236" y="48" width="134" height="110" rx="4" fill="#8A5A2B"/><rect x="243" y="55" width="120" height="96" fill="#FAECE7"/>'
               '<path d="M243 128 C280 116 320 122 363 114 L363 151 L243 151 Z" fill="#97C459"/><path d="M303 55 L303 151 M243 103 L363 103" stroke="#8A5A2B" stroke-width="4"/>')
    tablette = ('<g transform="rotate(-8 352 262)"><rect x="330" y="240" width="46" height="34" rx="4" fill="#2C2C2A"/><rect x="333" y="243" width="40" height="28" rx="2" fill="#85B7EB"/>'
                + g(sanglier(coucou=True), 357, 266, .55) + '</g>')
    c4 = (cuisine + g(papa(bras_d='tasse', bras_g='cote', yeux='fatigues', bouche='plat', ebouriffe=True), 110, 196, 1.6)
          + g(fiston('cote', 'ouverts', 'ouverte'), 300, 212, 1.7) + tablette
          + '<rect x="0" y="306" width="400" height="12" fill="#A0743F"/><rect x="0" y="316" width="400" height="84" fill="#B98A5A"/>'
          + bulle(150, 14, 240, ['Papa, le sanglier a', 'encore fait 37 coucous', 'à la caméra !'], (298, 196))
          + bulle(10, 112, 196, ['Je vais lui créer un', 'compte Home Assistant.'], (104, 182)))
    return [c1, c2, c3, c4]
