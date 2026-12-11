"""Personnages et décors de « Chez les Delatte », repris des dessins de delatte.lu.

Chaque fonction renvoie du SVG dans le repère local du personnage (comme sur le site),
sans id, pour pouvoir dessiner plusieurs fois le même personnage sur une planche.
"""
import os

PEAU = '#F5C4B3'
SOMBRE = '#2C2C2A'
BLANC = '#F7F5EF'
POLICE_BULLE = "'Trebuchet MS','Segoe UI',system-ui,sans-serif"
POLICE_TITRE = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"


def g(contenu, x=0, y=0, s=1, sx=None):
    sx = s if sx is None else sx
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{contenu}</g>'


def bras(x0, y0, x1, y1, couleur, epaisseur, poignet=None, main=4.5):
    """Bras en un trait, avec un poignet plus foncé (sweat) et une main."""
    s = f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{couleur}" stroke-width="{epaisseur}" stroke-linecap="round"/>'
    if poignet:
        px, py = x0 + (x1 - x0) * .78, y0 + (y1 - y0) * .78
        s += f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{x1}" y2="{y1}" stroke="{poignet}" stroke-width="{epaisseur}" stroke-linecap="round"/>'
    return s, f'<circle cx="{x1}" cy="{y1}" r="{main}" fill="{PEAU}"/>'


# ---------------------------------------------------------------- Papa
def papa(bras_d='bas', bras_g='cote', yeux='ouverts', bouche='sourire', sourcils='normal',
         chapeau=None, pull='#0C447C', ebouriffe=False, sueur=False):
    """Repère du site : tête vers (0,13), pieds à y=98. bras_d = bras à droite de l'image."""
    avant, mains, devant = [], [], []
    avant.append('<rect x="-15" y="75" width="13" height="15" rx="2" fill="#444441"/><rect x="2" y="75" width="13" height="15" rx="2" fill="#444441"/><g class="converse"><path d="M-3 87.5 L-15 87.5 L-15.4 90.8 C-17.8 91.2 -19.6 92.3 -19.9 94.6 L-19.9 95.6 L-3 95.6 Z" fill="#1E1E1E"/><path d="M-19.9 95.6 L-19.9 94.4 C-19.5 92.8 -18.2 92.1 -16.6 92.1 L-16 95.6 Z" fill="#F7F5EF"/><path d="M-13.4 88.8 l2.2 .2 M-13.9 90.2 l2.3 .4 M-15 91.4 l2.2 .6" stroke="#F7F5EF" stroke-width=".8" stroke-linecap="round"/><circle cx="-6.5" cy="90.6" r="1.5" fill="#F7F5EF"/><circle cx="-6.5" cy="90.6" r=".6" fill="#2B4C8C"/><rect x="-20.6" y="95.3" width="18.2" height="3.2" rx="1.1" fill="#F7F5EF"/><path d="M-20 96.5 L-3 96.5" stroke="#1E1E1E" stroke-width=".55"/></g><g class="converse" transform="scale(-1,1)"><path d="M-3 87.5 L-15 87.5 L-15.4 90.8 C-17.8 91.2 -19.6 92.3 -19.9 94.6 L-19.9 95.6 L-3 95.6 Z" fill="#1E1E1E"/><path d="M-19.9 95.6 L-19.9 94.4 C-19.5 92.8 -18.2 92.1 -16.6 92.1 L-16 95.6 Z" fill="#F7F5EF"/><path d="M-13.4 88.8 l2.2 .2 M-13.9 90.2 l2.3 .4 M-15 91.4 l2.2 .6" stroke="#F7F5EF" stroke-width=".8" stroke-linecap="round"/><circle cx="-6.5" cy="90.6" r="1.5" fill="#F7F5EF"/><circle cx="-6.5" cy="90.6" r=".6" fill="#2B4C8C"/><rect x="-20.6" y="95.3" width="18.2" height="3.2" rx="1.1" fill="#F7F5EF"/><path d="M-20 96.5 L-3 96.5" stroke="#1E1E1E" stroke-width=".55"/></g>')
    corps = f'<rect x="-22" y="40" width="44" height="42" rx="12" fill="{pull}"/>'
    manche = '#B5D4F4' if pull.startswith('url') else pull

    # bras gauche de l'image
    fins_g = {'cote': (-43, 63), 'haut': (-34, 20), 'bas': (-28, 74)}
    t, m = bras(-20, 46, *fins_g[bras_g], manche, 9)
    avant.append(t); mains.append(m)

    # bras droit de l'image
    if bras_d == 'tasse':
        t, m = bras(20, 46, 26, 62, manche, 9)
        avant.append(t)
        mains.append('<rect x="25" y="56" width="11" height="12" rx="2" fill="#D85A30"/><path d="M36 59 q5 3 0 7" stroke="#D85A30" stroke-width="2" fill="none"/>'
                     '<path d="M28 52 q-2 -3 0 -6 M32 52 q-2 -3 0 -6" stroke="#888780" stroke-width="1.2" fill="none"/>' + m)
    elif bras_d == 'tel':
        t, m = bras(20, 46, 30, 33, manche, 9)
        avant.append(t)
        mains.append('<rect x="24.5" y="16" width="12" height="19" rx="2.2" fill="#2C2C2A"/><rect x="26" y="17.8" width="9" height="14" rx="1" fill="#85B7EB"/>' + m)
    elif bras_d == 'lampe':
        t, m = bras(20, 46, 43, 48, manche, 9)
        avant.append(t)
        mains.append('<rect x="43" y="43.5" width="16" height="8" rx="2" fill="#888780"/><rect x="58" y="42" width="4" height="11" rx="1" fill="#FAC775"/>' + m)
    elif bras_d == 'facepalm':
        t, m = bras(20, 46, 9, 23, manche, 9, main=6)
        avant.append(t); devant.append(m)
    else:
        fins_d = {'bas': (28, 74), 'coucou': (37, 23), 'haut': (34, 20), 'pointe': (46, 38), 'cote': (43, 63)}
        t, m = bras(20, 46, *fins_d[bras_d], manche, 9)
        avant.append(t); mains.append(m)

    tete = [f'<rect x="-5" y="32" width="10" height="10" fill="{PEAU}"/>',
            f'<circle cx="-17" cy="19" r="3.5" fill="{PEAU}"/><circle cx="17" cy="19" r="3.5" fill="{PEAU}"/>',
            f'<ellipse cx="0" cy="18" rx="17" ry="19" fill="{PEAU}"/>']
    if ebouriffe:
        tete.append('<path d="M-12 -4 L-17 -14 L-8 -8 L-5 -18 L1 -9 L7 -17 L8 -7 L15 -11 L12 0 Z" fill="#633806"/>')
    tete.append('<path d="M-17 14 C-18 -2 -8 -10 0 -10 C4 -14 12 -12 14 -6 C18 0 18 8 17 14 C14 6 8 3 0 4 C-8 4 -13 8 -17 14 Z" fill="#633806"/>')
    tete.append('<path d="M-17 18 C-17 33 -9 38 0 38 C9 38 17 33 17 18 C14 26 9 29 0 29 C-9 29 -14 26 -17 18 Z" fill="#633806"/>')
    sc = {'normal': 'M-9 11 L-3 10 M3 10 L9 11', 'hauts': 'M-9 7.5 L-3 6 M3 6 L9 7.5',
          'fronces': 'M-9 9 L-3 11.5 M3 11.5 L9 9', 'inquiets': 'M-9 11.5 L-3 8.5 M3 8.5 L9 11.5'}[sourcils]
    tete.append(f'<path d="{sc}" stroke="#633806" stroke-width="1.8" stroke-linecap="round"/>')
    if yeux == 'ouverts':
        tete.append('<circle cx="-6" cy="16" r="1.9" fill="#2C2C2A"/><circle cx="6" cy="16" r="1.9" fill="#2C2C2A"/>')
    elif yeux == 'fermes':
        tete.append('<path d="M-8 16 Q-6 18 -4 16 M4 16 Q6 18 8 16" stroke="#2C2C2A" stroke-width="1.4" fill="none"/>')
    elif yeux == 'grands':
        tete.append('<circle cx="-6" cy="15.5" r="3.6" fill="#fff"/><circle cx="6" cy="15.5" r="3.6" fill="#fff"/>'
                    '<circle cx="-6" cy="15.5" r="1.7" fill="#2C2C2A"/><circle cx="6" cy="15.5" r="1.7" fill="#2C2C2A"/>')
    elif yeux == 'fatigues':
        tete.append('<circle cx="-6" cy="16.5" r="1.8" fill="#2C2C2A"/><circle cx="6" cy="16.5" r="1.8" fill="#2C2C2A"/>'
                    '<path d="M-9 15 L-3 15 M3 15 L9 15" stroke="#C98F7C" stroke-width="2.2" stroke-linecap="round"/>'
                    '<path d="M-8.5 19.6 Q-6 21 -3.5 19.6 M3.5 19.6 Q6 21 8.5 19.6" stroke="#D99A8A" stroke-width="1" fill="none"/>')
    bo = {'sourire': '<path d="M-6 28 Q0 34 6 28 Z" fill="#fff"/>',
          'O': f'<ellipse cx="0" cy="31" rx="3.8" ry="4.6" fill="#5A1E10" stroke="{PEAU}" stroke-width="1.2"/>',
          'grimace': '<rect x="-6.5" y="28" width="13" height="5.5" rx="1.6" fill="#fff"/><path d="M-2.2 28 L-2.2 33.5 M2.2 28 L2.2 33.5 M-6.5 30.7 L6.5 30.7" stroke="#C9C6BD" stroke-width=".7"/>',
          'plat': f'<path d="M-5 31 L5 31" stroke="{PEAU}" stroke-width="1.8" stroke-linecap="round"/>',
          'parle': '<path d="M-6 28 Q0 37 6 28 Z" fill="#5A1E10"/><path d="M-6 28 Q0 30.5 6 28 Z" fill="#fff"/>'}[bouche]
    tete.append(bo)
    if chapeau == 'nuit':
        tete.append('<path d="M-17 8 L17 8 C15 -6 9 -14 26 -22 C2 -20 -14 -10 -17 8 Z" fill="#534AB7"/><rect x="-18" y="5" width="36" height="6" rx="3" fill="#fff"/><circle cx="26" cy="-22" r="4" fill="#fff"/>')
    elif chapeau == 'noel':
        tete.append('<path d="M-18 6 C-16 -14 0 -21 14 -16 C22 -13 27 -6 29 3 L22 3 C21 -1 18 -5 13 -7 C16 -2 17.5 2 18 6 Z" fill="#D7372B"/><rect x="-19.5" y="3" width="39" height="7" rx="3.5" fill="#F7F5EF"/><circle cx="29" cy="3.5" r="4.2" fill="#F7F5EF"/>')
    if sueur:
        tete.append('<path d="M22 4 Q26 10 22 12.5 Q18 10 22 4 Z" fill="#85B7EB"/>')
    # Le haut du corps est remonté de 5 pour laisser de vraies jambes au-dessus des Converse
    return avant[0] + '<g transform="translate(0,-5)">' + ''.join(avant[1:]) + corps + ''.join(mains) + ''.join(tete) + ''.join(devant) + '</g>'


# ---------------------------------------------------------------- Hugo (le fiston)
SWEAT, POIGNET = '#A3B5A0', '#8DA08A'


def fiston(bras_mode='bas', yeux='ouverts', bouche='sourire', chapeau=None):
    """Repère du site : tête vers (0,14.5), pieds à y=76."""
    s = ['<rect x="-11" y="57" width="8" height="15" rx="2" fill="#33383D"/><rect x="-11" y="69.5" width="8" height="3" rx="1.2" fill="#272B2F"/><rect x="-12.8" y="72" width="11" height="4.6" rx="2.2" fill="#EDEBE4"/><rect x="-12.8" y="75.2" width="11" height="1.4" rx=".7" fill="#C9C6BD"/>'
         '<rect x="3" y="57" width="8" height="15" rx="2" fill="#33383D"/><rect x="3" y="69.5" width="8" height="3" rx="1.2" fill="#272B2F"/><rect x="1.2" y="72" width="11" height="4.6" rx="2.2" fill="#EDEBE4"/><rect x="1.2" y="75.2" width="11" height="1.4" rx=".7" fill="#C9C6BD"/>']
    poses = {'bas': ((-19.7, 56.2), (19.7, 56.2)), 'coucou': ((-24.2, 17.1), (19.7, 56.2)),
             'haut': ((-24.2, 15), (24.2, 15)), 'clap': ((-2.5, 43), (2.5, 43)), 'cote': ((-19.7, 56.2), (23.1, 36))}
    (gx, gy), (dx, dy) = poses[bras_mode]
    mains = []
    for (x0, x1, y1) in [(-13, gx, gy), (13, dx, dy)]:
        t, m = bras(x0, 36, x1, y1, SWEAT, 7, POIGNET, 3.6)
        if bras_mode == 'clap':
            mains.append(t + m)
        else:
            s.append(t); mains.append(m)
    if bras_mode != 'clap':
        s.extend(mains); mains = []
    s.append('<path d="M-15 34 Q-16 30.5 -11.5 30 L11.5 30 Q16 30.5 15 34 L16 57 Q16 61 12.5 61 L-12.5 61 Q-16 61 -16 57 Z" fill="#A3B5A0"/><rect x="-16" y="57.2" width="32" height="3.8" rx="1.9" fill="#7F927C"/>'
             '<path d="M-9 46.5 L9 46.5 L11 55.5 L-11 55.5 Z" fill="#8DA08A"/><path d="M-9 46.5 L9 46.5" stroke="#7F927C" stroke-width=".8"/>'
             '<circle cx="7.5" cy="39" r="3" fill="none" stroke="#5D6E8C" stroke-width=".8" stroke-dasharray="1.2 .8"/>'
             '<path d="M-11 31 Q-12 26 -6 25.5 L6 25.5 Q12 26 11 31 Q0 36.5 -11 31 Z" fill="#8DA08A"/><path d="M-5 29.5 Q0 34 5 29.5" stroke="#7F927C" stroke-width="1" fill="none"/>'
             '<path d="M-2.6 31.5 L-2.8 38 M2.6 31.5 L2.8 37.2" stroke="#EDEBE4" stroke-width=".9" stroke-linecap="round"/>'
             f'<rect x="-3.5" y="25" width="7" height="5" fill="{PEAU}"/>'
             f'<circle cx="-15" cy="16" r="3" fill="{PEAU}"/><circle cx="15" cy="16" r="3" fill="{PEAU}"/><circle cx="0" cy="14.5" r="15" fill="{PEAU}"/>'
             '<circle cx="-8.5" cy="20" r="2.3" fill="#F0998A" opacity=".45"/><circle cx="8.5" cy="20" r="2.3" fill="#F0998A" opacity=".45"/>'
             '<path d="M-8 10.8 L-3 10.2 M3 10.2 L8 10.8" stroke="#A88440" stroke-width="1.3" stroke-linecap="round"/>'
             '<path d="M-15.8 17 C-17.5 3 -10 -6.5 0 -6.5 C10.5 -6.5 17.5 0 15.8 14 L13 9.5 L11.5 12 L8.5 7.6 L5.5 10.6 C3 8 -1 8.5 -4 11.6 L-5.5 8.9 C-8.5 10.6 -11 11.6 -12.6 15 C-13.8 13.6 -14.8 15 -15.8 17 Z" fill="#C9A25E"/>'
             '<path d="M3.5 -6 Q6.5 -10.5 9.8 -7.6 Q7.2 -8.2 5.6 -5.6 Z" fill="#C9A25E"/><path d="M-10 -1 C-5 -4.6 4 -4.9 10 -1.6 C4 -3.1 -4 -2.7 -10 -1 Z" fill="#E2C27E"/>'
             '<path d="M-1 -1 C3 1.5 6.5 4 9 8.5 M-7 2 C-3.5 3.5 -0.5 6 1.5 9" stroke="#A88440" stroke-width=".8" fill="none" opacity=".55" stroke-linecap="round"/>')
    if yeux == 'ouverts':
        s.append('<circle cx="-5" cy="15.5" r="1.7" fill="#2C2C2A"/><circle cx="5" cy="15.5" r="1.7" fill="#2C2C2A"/><circle cx="-4.5" cy="15" r=".5" fill="#fff"/><circle cx="5.5" cy="15" r=".5" fill="#fff"/>')
    elif yeux == 'fermes':
        s.append('<path d="M-7 15.5 Q-5 17.5 -3 15.5 M3 15.5 Q5 17.5 7 15.5" stroke="#2C2C2A" stroke-width="1.3" fill="none"/>')
    elif yeux == 'etoiles':
        etoile = 'l1 2.2 2.2 1 -2.2 1 -1 2.2 -1 -2.2 -2.2 -1 2.2 -1 Z'
        s.append(f'<path d="M-5 12.3 {etoile} M5 12.3 {etoile}" fill="#F5A742" stroke="#C97A1E" stroke-width=".4"/>')
    elif yeux == 'grands':
        s.append('<circle cx="-5" cy="15" r="3.2" fill="#fff"/><circle cx="5" cy="15" r="3.2" fill="#fff"/><circle cx="-5" cy="15.3" r="1.6" fill="#2C2C2A"/><circle cx="5" cy="15.3" r="1.6" fill="#2C2C2A"/>')
    bo = {'sourire': '<path d="M-5.5 21 Q0 25.5 5.5 21" stroke="#8A4B2E" stroke-width="1.4" fill="none" stroke-linecap="round"/>',
          'ouverte': '<path d="M-6 20.5 Q0 29 6 20.5 Z" fill="#8A3A2A"/>',
          'cri': '<ellipse cx="0" cy="23" rx="5" ry="4.6" fill="#8A3A2A"/><ellipse cx="0" cy="25" rx="2.8" ry="1.6" fill="#E8766A"/>',
          'plate': '<path d="M-3.5 22.5 L3.5 22" stroke="#8A4B2E" stroke-width="1.4" stroke-linecap="round"/>'}[bouche]
    s.append(bo)
    if chapeau == 'nuit':
        s.append('<path d="M-16 7 C-15 -9 -2 -14 10 -11 C17 -9 22 -4 24 2 L18 3 C17 -1 14 -4 10 -5 C13 -1 15 3 16 7 Z" fill="#7F77DD"/><rect x="-17" y="4.5" width="34" height="5" rx="2.5" fill="#fff"/><circle cx="24" cy="3" r="3.5" fill="#fff"/>')
    elif chapeau == 'noel':
        s.append('<path d="M-16 6 C-14 -11 0 -16 12 -12 C19 -9 23 -3 25 4 L19 4 C18 0 15 -3 11 -4.5 C14 -1 15.5 2.5 16 6 Z" fill="#D7372B"/><rect x="-17.5" y="3" width="35" height="6" rx="3" fill="#F7F5EF"/><circle cx="25" cy="4.5" r="3.8" fill="#F7F5EF"/>')
    return ''.join(s) + ''.join(mains)


# ---------------------------------------------------------------- Le sanglier
def sanglier(coucou=False, bonnet=False, couleur='#444441'):
    """Repère du site, tourné vers la gauche, pattes à y=1."""
    pattes = ['<rect x="-5" y="-6" width="4" height="7"/>', '<rect x="5" y="-6" width="4" height="7"/>', '<rect x="10" y="-6" width="4" height="7"/>']
    if not coucou:
        pattes.append('<rect x="-11" y="-6" width="4" height="7"/>')
    s = (f'<g fill="{couleur}">' + ''.join(pattes) +
         '<ellipse cx="1" cy="-12" rx="16" ry="9"/><path d="M-11 -19 L-26 -11 L-27 -6 L-11 -5 Z"/><rect x="-30" y="-11" width="4" height="5" rx="1"/>'
         '<path d="M-13 -20 L-10 -26 L-7 -19 Z"/></g>'
         f'<path d="M16 -15 q5 -2 3 3" stroke="{couleur}" stroke-width="1.5" fill="none"/>'
         '<circle cx="-18" cy="-13.5" r="1.9" fill="#F1EFE8"/><circle cx="-18.4" cy="-13.4" r="1" fill="#2C2C2A"/>'
         '<path d="M-24 -7 L-22 -11" stroke="#F1EFE8" stroke-width="1.3"/>')
    if coucou:   # patte avant levée, devant la tête
        s += (f'<path d="M-7 -9 L-21 -25" stroke="{couleur}" stroke-width="4.6" stroke-linecap="round"/>'
              '<path d="M-23.5 -27 L-19 -23" stroke="#2C2C2A" stroke-width="3" stroke-linecap="round"/>'
              '<path d="M-27 -30 q-2 -2 -1 -4 M-19 -31 q1 -2 3 -2 M-28 -23 q-3 0 -4 -2" stroke="#888780" stroke-width=".8" fill="none"/>')
    if bonnet:
        s += ('<path d="M-17 -19.5 Q-14 -33 -3 -31 Q-8 -27 -8 -20.5 Z" fill="#D7372B"/>'
              '<path d="M-18.5 -19.8 L-7.5 -20.8" stroke="#F7F5EF" stroke-width="2.8" stroke-linecap="round"/><circle cx="-3" cy="-31" r="2" fill="#F7F5EF"/>')
    return s


# ---------------------------------------------------------------- La maison (repère du site)
def maison(eclairee=False, noel=False):
    gl = '#FAC775' if eclairee else '#444441'
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'maison.svg'), encoding='utf-8').read()
    s = s.replace('<g id="maison">', '<g>').replace('fill="#444441"/><rect class="gl"', 'fill="#444441"/><rect class="gl"')
    s = s.replace('class="gl" ', '').replace(
        '<rect x="418" y="209" width="12" height="18" fill="#444441"/>', f'<rect x="418" y="209" width="12" height="18" fill="{gl}"/>')
    for a in ['<rect x="447" y="209" width="7" height="18" fill="#444441"/>', '<rect x="480" y="209" width="10" height="18" fill="#444441"/>',
              '<rect x="421.5" y="243.5" width="19" height="6" fill="#444441"/>', '<rect x="519.5" y="245.5" width="24" height="10" fill="#444441"/>']:
        s = s.replace(a, a.replace('#444441', gl))
    if noel:
        cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
        s += ('<path d="M410 180 L512 180 L514.5 184 C510 186 505 183 500 185 C494 187 488 183 480 185 C470 187 462 183 452 185 C444 187 436 183 428 185 C420 187 414 184 408.5 184 Z" fill="#F7F5EF"/>'
              '<rect x="361" y="223.5" width="50" height="3.6" rx="1.6" fill="#F7F5EF"/><rect x="483" y="223.8" width="70" height="3.4" rx="1.5" fill="#F7F5EF"/>'
              '<path d="M406 203.5' + ''.join(f' Q{412 + 12 * i} 207 {418 + 12 * i} 203.5' for i in range(9)) + ' Q520 207 524 203.5" stroke="#2C2C2A" stroke-width=".8" fill="none"/>'
              + ''.join(f'<circle class="bulb" cx="{412 + 6 * i}" cy="{205.6 if i % 2 == 0 else 205.2}" r="1.6" fill="{cou[i % 4]}" style="animation-delay:{(i % 5) * .35:.2f}s"/>' for i in range(19)))
    return s


# ---------------------------------------------------------------- Petits éléments
PIN = '<path d="M0 -24 L9 0 L-9 0 Z"/><path d="M0 -33 L7 -13 L-7 -13 Z"/>'


def pin(x, y, s, couleur):
    return f'<g transform="translate({x},{y}) scale({s})" fill="{couleur}">{PIN}</g>'


def nuage(x, y, s=1, couleur='#FFFFFF', opacite=1):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{opacite}"><path d="M0 20 C-13 20 -15 5 -3 4 C-3 -9 15 -13 21 -2 C27 -11 44 -7 42 6 C53 7 53 20 42 20 Z" fill="{couleur}"/></g>')


def soleil(x, y, r=28, rayons=True):
    s = ''
    if rayons:
        import math
        for i in range(12):
            a = i * math.pi / 6
            s += f'<line x1="{x + math.cos(a) * (r + 7):.1f}" y1="{y + math.sin(a) * (r + 7):.1f}" x2="{x + math.cos(a) * (r + 17):.1f}" y2="{y + math.sin(a) * (r + 17):.1f}" stroke="#FAC775" stroke-width="4" stroke-linecap="round"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FAC775"/>'


def etoiles(n, graine=3, h=230, w=400):
    import random
    rnd = random.Random(graine)
    return ''.join(f'<circle cx="{rnd.uniform(5, w - 5):.0f}" cy="{rnd.uniform(5, h):.0f}" r="{rnd.choice([1, 1, 1.5])}" fill="#B5D4F4"/>' for _ in range(n))


def flocons(n, graine=5):
    import random
    rnd = random.Random(graine)
    return ''.join(f'<circle cx="{rnd.uniform(0, 400):.0f}" cy="{rnd.uniform(0, 400):.0f}" r="{rnd.uniform(1.4, 3.2):.1f}" fill="#fff" opacity="{rnd.uniform(.6, 1):.2f}"/>' for _ in range(n))


def note(x, y, s=1, couleur='#F5C542'):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{couleur}"><ellipse cx="0" cy="12" rx="5" ry="3.8" transform="rotate(-20 0 12)"/>'
            f'<rect x="3.6" y="-8" width="1.8" height="20"/><path d="M3.6 -8 Q12 -6 11 2 Q9 -3 5.4 -3 Z"/></g>')


def voiture(x, y, s=1, charge=False):
    """La BMW de papa (330e Touring gris argent) vue de côté, tournée vers la droite : on voit son flanc gauche,
    avec la trappe de recharge sur l'aile avant. Longueur 100 (4,71 m), sol à y=+5, roues de rayon 7,5
    centrées à y=-2,5 (x=21,6 et 82,2), toit vers y=-23,5, trappe de recharge vers (87.8, -9.6).
    charge=True allume le voyant vert de la trappe. La plaque n'est jamais visible de profil."""
    import math
    cy = -2.5
    def roue(cx):
        r = (f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="#1A1A18"/><circle cx="{cx}" cy="{cy}" r="5.7" fill="#2C2C2A" stroke="#A9ADB1" stroke-width=".5"/>')
        for n in range(5):  # jante à 5 doubles branches bicolores
            a = n * 2 * math.pi / 5 - math.pi / 2
            for d in (-.17, .17):
                r += (f'<path d="M{cx + 1.3 * math.cos(a + d):.2f} {cy + 1.3 * math.sin(a + d):.2f} '
                      f'L{cx + 5.3 * math.cos(a + d * .5):.2f} {cy + 5.3 * math.sin(a + d * .5):.2f}" stroke="#D3D7DB" stroke-width="1" stroke-linecap="round"/>')
        return r + f'<circle cx="{cx}" cy="{cy}" r="1.4" fill="#6B6F73"/>'
    # passage de roue : seulement au-dessus du bas de caisse (y=1,2), à peine plus large que le pneu
    passage = lambda cx: f'<path d="M{cx - 7.32:.2f} 1.2 A8.2 8.2 0 1 1 {cx + 7.32:.2f} 1.2 Z" fill="#1F2124"/>'
    c = ('<defs><linearGradient id="caisse330e" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#B9BDC0"/><stop offset=".45" stop-color="#C9CDD0"/><stop offset=".62" stop-color="#B4B8BB"/><stop offset="1" stop-color="#9DA1A5"/>'
         '</linearGradient></defs>'
         '<ellipse cx="50" cy="5" rx="50" ry="1.8" fill="#000" opacity=".18"/>'
         '<g transform="translate(0,1.2) scale(1,.92) translate(0,-1.2)">'
         # silhouette : bouclier arrière, hayon bien incliné, toit qui plonge vers l'aileron, pare-brise couché, long capot
         '<path d="M2 1.2 L0.8 0 Q0.1 -1.8 0.15 -4 L0.4 -10.6 L1.3 -13.2 L2.4 -16.4 L9.4 -23.2 L11.6 -23.8 '
         'Q30 -25.7 44 -25.6 Q49 -25.4 51.2 -24.8 L64.5 -16 Q78 -14.5 88 -13.2 Q96 -12.3 98.4 -10.9 Q100 -9.5 100 -7.3 '
         'L99.6 -1.6 Q99.2 0.9 96.4 1.2 Z" fill="url(#caisse330e)"/>'
         '<path d="M6 -14.4 Q50 -13.4 96.5 -12" stroke="#DADDE0" stroke-width=".6" fill="none"/>'
         '<path d="M30 -6.8 Q52 -5.4 72 -4" stroke="#8E9397" stroke-width=".5" fill="none"/>'
         # aileron, barres de toit fines, antenne requin
         '<path d="M8.4 -22.8 L12.8 -24 L13 -23.3 L9.2 -22.2 Z" fill="#2C2C2A"/>'
         '<path d="M18 -25.3 L47.5 -26.1" stroke="#3A3A3A" stroke-width=".6" stroke-linecap="round"/>'
         '<path d="M14 -24.3 Q15.3 -26.3 17.4 -24.5 Z" fill="#2C2C2A"/>'
         # vitres sous cadre noir brillant (Shadow Line) : ligne de toit qui descend, custode effilée vers l'arrière
         '<path d="M13.2 -17.3 L18.8 -22.2 Q19.8 -22.9 21.2 -23 L48.6 -24 Q50.4 -23.9 51.6 -23.2 L63 -15.6 Z" fill="#232323"/>'
         '<path d="M15.6 -17.8 L19.6 -21.4 Q20.3 -22.1 21.4 -22.1 L23.6 -22.2 L23.3 -18 Z" fill="#33404B"/>'
         '<path d="M25.2 -22.8 L37.9 -23 L37.9 -17.2 L25 -17.6 Z" fill="#33404B"/>'
         '<path d="M40.1 -23.1 L48.6 -23.2 Q50 -23.1 50.9 -22.4 L60.4 -16.1 L40.1 -16.7 Z" fill="#33404B"/>'
         '<path d="M44.8 -22.6 L41.9 -17.8 L43.7 -17.8 L47.1 -22.6 Z M28.6 -22.4 L26.4 -18.6 L27.8 -18.6 L30.4 -22.4 Z" fill="#5A6B78" opacity=".55"/>'
         # portes, poignées affleurantes, rétroviseur
         '<path d="M63 -15.6 Q63.8 -8 63.4 1 M39 -16.9 L38.4 1 M24.1 -17.9 Q26 -9 29.8 1" stroke="#8E9397" stroke-width=".45" fill="none"/>'
         '<rect x="46" y="-13.6" width="3.8" height=".9" rx=".45" fill="#8E9397"/><rect x="29" y="-14" width="3.8" height=".9" rx=".45" fill="#8E9397"/>'
         '<path d="M59.8 -16 L63.4 -18.9 Q65.4 -18.2 64.4 -15.5 Z" fill="#B3B7BA"/><path d="M59.8 -16 L64.4 -15.5" stroke="#2C2C2A" stroke-width=".6"/>'
         # bas de caisse
         '<path d="M29.8 1.2 L74.2 1.2 L74.2 -.6 L29.8 -.4 Z" fill="#8E9397"/>'
         # feu arrière en lame, diffuseur, catadioptre, sortie d'échappement
         '<path d="M0.8 -15.4 L10.4 -14.8 Q11 -14.2 10.2 -13.6 L0.5 -13.2 Z" fill="#B3261E"/><path d="M1.3 -14.7 L9.8 -14.2" stroke="#E8473F" stroke-width=".55"/>'
         '<path d="M0.2 -3.6 L8.8 -3.3 L9.2 1.2 L2 1.2 L0.8 0 Q0.1 -1.8 0.15 -3.6 Z" fill="#2C2C2A"/>'
         '<rect x="7.6" y="-2.9" width=".7" height="2.4" fill="#C0392B"/><ellipse cx="4.4" cy=".3" rx="1.8" ry=".8" fill="#111"/>'
         # phare, bord de calandre, prises d'air avant
         '<path d="M91.6 -12 L98.6 -11 Q99.4 -10.4 99.2 -9.5 L93.4 -10.1 Z" fill="#DDE3E7"/><path d="M92.4 -11.5 L98.2 -10.7" stroke="#FFFFFF" stroke-width=".5"/>'
         '<rect x="98.5" y="-8.8" width="1.6" height="2.8" rx=".6" fill="#2C2C2A" stroke="#DADDE0" stroke-width=".4"/>'
         '<path d="M89.8 -4.2 L99.7 -4.2 L99.4 -1.4 L89.4 -1.4 Z M92.6 -8.3 L96.2 -8.1 L95.8 -5.1 L92.2 -5.3 Z" fill="#3A3F44"/>'
         # trappe de recharge sur l'aile avant gauche (hybride rechargeable)
         '<rect x="86" y="-12" width="3.6" height="3" rx=".8" fill="#B9BDC0" stroke="#8E9397" stroke-width=".4"/>'
         + ('<circle cx="87.8" cy="-10.5" r="1" fill="#5CC98A"/><circle cx="87.8" cy="-10.5" r="2.4" fill="#5CC98A" opacity=".3"/>' if charge else '')
         + '</g>' + passage(21.6) + passage(82.2) + roue(21.6) + roue(82.2))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def bmw_face(phares=False):
    """La BMW de papa vue de face, roues au sol en y=0, largeur ±15,8 avec les rétros, hauteur ~16,5.
    phares=True : appel de phare (phares allumés avec halo). Plaque toujours vierge."""
    phare = '#FFF6CC' if phares else '#DDE3E7'
    halo = ('<circle cx="-10.4" cy="-11.2" r="6.5" fill="#FFF6CC" opacity=".45"/><circle cx="10.4" cy="-11.2" r="6.5" fill="#FFF6CC" opacity=".45"/>'
            '<circle cx="-10.4" cy="-11.2" r="3.4" fill="#FFF8DA" opacity=".8"/><circle cx="10.4" cy="-11.2" r="3.4" fill="#FFF8DA" opacity=".8"/>') if phares else ''
    barrettes = ' '.join(f'M{x:.2f} -11.2 L{x:.2f} -8.7' for x in [-6.55 + .8 * n for n in range(8)] + [0.95 + .8 * n for n in range(8)])
    return ('<g transform="scale(1.05,.78)">'
            '<ellipse cx="0" cy="0" rx="15" ry="1.1" fill="#000" opacity=".35"/>'
            '<rect x="-13.2" y="-2.7" width="3.3" height="2.7" rx=".8" fill="#1A1A18"/><rect x="9.9" y="-2.7" width="3.3" height="2.7" rx=".8" fill="#1A1A18"/>'
            '<path d="M-10.9 -14.6 L10.9 -14.6 L8.7 -20.3 Q0 -21.1 -8.7 -20.3 Z" fill="#9DA2A6"/>'
            '<path d="M-10 -15 L10 -15 L8.1 -19.7 Q0 -20.3 -8.1 -19.7 Z" fill="#33404B"/>'
            '<path d="M-5.6 -19.3 L-3 -19.4 L-5.4 -15.4 L-8 -15.4 Z" fill="#5A6B78" opacity=".7"/>'
            '<path d="M-10.6 -14.9 L-14.6 -15.4 Q-15.4 -14.6 -14.6 -13.9 L-10.6 -13.8 Z M10.6 -14.9 L14.6 -15.4 Q15.4 -14.6 14.6 -13.9 L10.6 -13.8 Z" fill="#9DA2A6"/>'
            '<path d="M-11.8 -13.6 L11.8 -13.6 L10.9 -14.6 L-10.9 -14.6 Z" fill="#C9CCCF"/>'
            '<path d="M-12.4 -2.2 L12.4 -2.2 Q13.25 -2.2 13.25 -3.2 L13.25 -11.6 Q13.25 -13.2 11.8 -13.6 L-11.8 -13.6 Q-13.25 -13.2 -13.25 -11.6 L-13.25 -3.2 Q-13.25 -2.2 -12.4 -2.2 Z" fill="#B3B7BA"/>'
            '<path d="M-13.25 -5.6 L13.25 -5.6 L13.25 -3.2 Q13.25 -2.2 12.4 -2.2 L-12.4 -2.2 Q-13.25 -2.2 -13.25 -3.2 Z" fill="#A6AAAD"/>'
            f'<path d="M-12.9 -12.3 L-7.9 -11.7 L-7.9 -10.2 L-12.4 -10.7 Z M12.9 -12.3 L7.9 -11.7 L7.9 -10.2 L12.4 -10.7 Z" fill="{phare}"/>'
            '<path d="M-12.4 -11.9 L-8.3 -11.4 M12.4 -11.9 L8.3 -11.4" stroke="#FFFFFF" stroke-width=".45"/>'
            '<rect x="-7.4" y="-11.7" width="7" height="3.5" rx="1.5" fill="#2C2C2A" stroke="#E2E5E8" stroke-width=".7"/><rect x=".4" y="-11.7" width="7" height="3.5" rx="1.5" fill="#2C2C2A" stroke="#E2E5E8" stroke-width=".7"/>'
            f'<path d="{barrettes}" stroke="#D3D7DB" stroke-width=".38"/>'
            '<path d="M-9.3 -7.6 L9.3 -7.6 L8.4 -3.2 L-8.4 -3.2 Z" fill="#3A3F44"/>'
            '<path d="M-13 -8.2 L-10.6 -7.6 L-10.8 -3.4 L-12.9 -3.6 Z M13 -8.2 L10.6 -7.6 L10.8 -3.4 L12.9 -3.6 Z" fill="#3A3F44"/>'
            '<rect x="-3.8" y="-7.4" width="7.6" height="1.6" rx=".3" fill="#F7F5EF"/>'
            + halo + '</g>')


def bulle(x, y, w, lignes, queue=None, taille=15, cri=False, fond='#FFFFFF', h=None, gras=True):
    """Bulle arrondie avec sa queue pointée vers (qx, qy)."""
    lh = taille * 1.22
    h = h or len(lignes) * lh + 16
    stroke = SOMBRE
    s = ''
    if queue:
        qx, qy = queue
        bx = min(max(qx, x + 22), x + w - 22)
        bord = y + h if qy > y + h else y
        # pointe, puis base qui chevauche le bord de la bulle
        tri = f'M{bx - 9} {bord} L{qx} {qy} L{bx + 9} {bord} Z'
        s += f'<path d="{tri}" fill="{fond}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
    rx = 4 if cri else 16
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{rx}" fill="{fond}" stroke="{stroke}" stroke-width="{3 if cri else 2}"/>'
    if queue:
        dec = -1.5 if bord == y + h else 1.5
        s += f'<path d="M{bx - 7.5} {bord + dec} L{qx + (bx - qx) * .12:.1f} {qy + (bord - qy) * .12:.1f} L{bx + 7.5} {bord + dec} Z" fill="{fond}"/>'
    poids = 700 if gras else 400
    y0 = y + 8 + taille * .95
    for i, l in enumerate(lignes):
        s += (f'<text x="{x + w / 2}" y="{y0 + i * lh:.1f}" text-anchor="middle" font-family="{POLICE_BULLE}" '
              f'font-size="{taille}" font-weight="{poids}" fill="{SOMBRE}">{l}</text>')
    return s


def recitatif(x, y, w, texte, taille=13):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{taille + 14}" rx="4" fill="#FAC775" stroke="{SOMBRE}" stroke-width="2"/>'
            f'<text x="{x + 9}" y="{y + taille + 4}" font-family="{POLICE_BULLE}" font-size="{taille}" font-style="italic" font-weight="700" fill="{SOMBRE}">{texte}</text>')


def onomatopee(x, y, texte, taille=34, couleur='#E8473F', angle=-8):
    return (f'<text x="{x}" y="{y}" transform="rotate({angle} {x} {y})" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="{taille}" '
            f'font-weight="900" fill="{couleur}" stroke="#fff" stroke-width="5" paint-order="stroke" stroke-linejoin="round">{texte}</text>')


def ecran(x, y, w, titre, valeur, couleur):
    """Petit écran d'appli (production solaire, notification…)."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="10" fill="#fff" stroke="{SOMBRE}" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="{y + 20}" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="12" font-weight="700" fill="#5F5E5A">{titre}</text>'
            f'<text x="{x + w / 2}" y="{y + 46}" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="23" font-weight="900" fill="{couleur}">{valeur}</text>')
