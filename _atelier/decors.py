"""Décors et accessoires réutilisables pour « Chez les Delatte » (cases de 400 × 400)."""
from persos import *


# ------------------------------------------------------------ Décors (cases de 400 × 400)
def ext_jour(gris=False):
    ciel = '#DCE3EA' if gris else '#E6F1FB'
    return (f'<rect width="400" height="400" fill="{ciel}"/>'
            '<path d="M0 238 C90 214 200 226 290 236 C340 241 375 230 400 228 L400 400 L0 400 Z" fill="#C0DD97"/>'
            + pin(30, 232, .7, '#97C459') + pin(52, 228, .6, '#97C459') + pin(355, 232, .7, '#97C459') + pin(378, 229, .6, '#97C459') +
            '<path d="M0 292 C110 272 240 284 400 268 L400 400 L0 400 Z" fill="#97C459"/>'
            + pin(18, 292, 1.1, '#3B6D11') + pin(44, 288, 1, '#3B6D11') + pin(382, 272, 1.1, '#3B6D11') +
            '<path d="M0 352 C120 338 260 346 400 334 L400 400 L0 400 Z" fill="#639922"/>')


def ext_matin():
    return ('<rect width="400" height="400" fill="#FAECE7"/>' + soleil(70, 120, 24, False) +
            '<path d="M0 238 C90 214 200 226 290 236 C340 241 375 230 400 228 L400 400 L0 400 Z" fill="#C0DD97"/>'
            + pin(300, 238, .7, '#97C459') + pin(322, 236, .6, '#97C459') + pin(345, 233, .7, '#97C459') +
            '<path d="M0 292 C110 272 240 284 400 268 L400 400 L0 400 Z" fill="#97C459"/>'
            + pin(370, 272, 1.1, '#3B6D11') + pin(392, 270, .95, '#3B6D11') +
            '<path d="M0 352 C120 338 260 346 400 334 L400 400 L0 400 Z" fill="#639922"/>')


def ext_nuit(neige=False, lune=True):
    s = '<rect width="400" height="400" fill="#042C53"/>' + etoiles(40)
    if lune:
        s += '<circle cx="70" cy="70" r="18" fill="#FAC775"/><circle cx="79" cy="64" r="16" fill="#042C53"/>'
    s += ('<path d="M0 238 C90 214 200 226 290 236 C340 241 375 230 400 228 L400 400 L0 400 Z" fill="#185FA5"/>'
          + pin(30, 232, .7, '#0C447C') + pin(355, 232, .7, '#0C447C') +
          '<path d="M0 292 C110 272 240 284 400 268 L400 400 L0 400 Z" fill="#0C447C"/>')
    if neige:
        s += '<path d="M0 302 C120 288 250 294 400 282 L400 400 L0 400 Z" fill="#C9D6E3"/>'
    else:
        s += '<path d="M0 352 C120 338 260 346 400 334 L400 400 L0 400 Z" fill="#0A3A66"/>'
    return s


def terrasse():
    s = '<rect x="0" y="330" width="400" height="70" fill="#4A3320"/>'
    s += ''.join(f'<path d="M0 {340 + i * 12} L400 {340 + i * 12}" stroke="#36251A" stroke-width="2"/>' for i in range(6))
    return s


def guirlande(y=34):
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
    d = f'M-10 {y}' + ''.join(f' Q{15 + 50 * i} {y + 18} {40 + 50 * i} {y}' for i in range(9))
    s = f'<path d="{d}" stroke="#2C2C2A" stroke-width="1.6" fill="none"/>'
    for i in range(17):
        x = 15 + 25 * i
        yy = y + (9 if i % 2 == 0 else 1)
        c = cou[i % 4]
        s += f'<circle cx="{x}" cy="{yy + 4}" r="9" fill="{c}" opacity=".25"/><circle class="bulb" cx="{x}" cy="{yy + 4}" r="4" fill="{c}" style="animation-delay:{(i % 5) * .35:.2f}s"/>'
    return s


def chambre(noel=False, fenetre=True, mur='#24456B'):
    s = f'<rect width="400" height="400" fill="{mur}"/><rect y="350" width="400" height="50" fill="#163252"/>'
    if fenetre:
        s += ('<rect x="36" y="62" width="104" height="118" rx="4" fill="#8A5A2B"/><rect x="43" y="69" width="90" height="104" fill="#042C53"/>'
              + '<circle cx="110" cy="96" r="12" fill="#FAC775"/><circle cx="116" cy="92" r="11" fill="#042C53"/>'
              '<circle cx="60" cy="90" r="1.3" fill="#B5D4F4"/><circle cx="80" cy="140" r="1.3" fill="#B5D4F4"/><circle cx="66" cy="125" r="1" fill="#B5D4F4"/>'
              '<path d="M88 69 L88 173 M43 121 L133 121" stroke="#8A5A2B" stroke-width="4"/>')
    if noel:
        s += '<rect width="400" height="400" fill="#FAC775" opacity=".10"/>' + guirlande()
    return s


def lit(cx, **papa_kw):
    return (f'<rect x="{cx - 105}" y="180" width="210" height="150" rx="14" fill="#8A5A2B"/>'
            f'<ellipse cx="{cx}" cy="224" rx="74" ry="22" fill="#F7F5EF"/>'
            + g(papa(**papa_kw), cx, 182, 2.05) +
            f'<rect x="{cx - 132}" y="290" width="264" height="120" rx="20" fill="#7F77DD"/>'
            f'<rect x="{cx - 132}" y="290" width="264" height="18" rx="9" fill="#A39DEB"/>')


def table_de_nuit(x, heure=None):
    s = f'<rect x="{x}" y="308" width="80" height="92" fill="#6B4423"/><rect x="{x - 4}" y="302" width="88" height="8" rx="2" fill="#7A4F2A"/>'
    if heure:
        s += (f'<rect x="{x + 6}" y="276" width="52" height="26" rx="5" fill="#2C2C2A"/>'
              f'<text x="{x + 32}" y="295" text-anchor="middle" font-family="\'DejaVu Sans Mono\',Consolas,monospace" font-size="16" font-weight="700" fill="#E8473F">{heure}</text>')
    return s


def zzz(x, y):
    return (f'<g stroke="#B5D4F4" stroke-width="2.5" fill="none" stroke-linejoin="round">'
            f'<path d="M{x} {y} l12 0 l-12 12 l12 0"/><path d="M{x + 18} {y - 22} l9 0 l-9 9 l9 0"/><path d="M{x + 32} {y - 38} l6 0 l-6 6 l6 0"/></g>')


def sapin(x, y, s=1):
    cou = ['#E8473F', '#F5C542', '#4FA3E0']
    boules = ''.join(f'<circle class="bulb" cx="{bx}" cy="{by}" r="2.4" fill="{cou[i % 3]}" style="animation-delay:{i * .4:.1f}s"/>'
                     for i, (bx, by) in enumerate([(-6, -10), (5, -18), (-3, -28), (7, -6), (-8, -40), (3, -46)]))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-3" y="-2" width="6" height="8" fill="#633806"/>'
            '<path d="M0 -62 L16 -34 L8 -34 L22 -12 L12 -12 L26 4 L-26 4 L-12 -12 L-22 -12 L-8 -34 L-16 -34 Z" fill="#2F6B1E"/>'
            + boules + '<path d="M0 -70 l2.4 5 5.4 .4 -4.2 3.4 1.3 5.2 -4.9 -3 -4.9 3 1.3 -5.2 -4.2 -3.4 5.4 -.4 Z" fill="#F5C542"/></g>')


def mur_maison(x=318):
    return (f'<rect x="{x}" y="150" width="{400 - x + 10}" height="210" fill="url(#clad)"/><rect x="{x - 8}" y="142" width="{400 - x + 20}" height="10" fill="#444441"/>'
            f'<rect x="{x + 16}" y="232" width="26" height="36" rx="4" fill="#F7F5EF" stroke="#B4B2A9" stroke-width="1.5"/><circle cx="{x + 29}" cy="243" r="2.6" fill="#5CC98A"/>')


def cable():
    # Arrive sur la trappe de recharge de voiture(150, 372, 1.55)
    return '<path d="M347 268 C352 332 316 350 286 357.2" stroke="#2C2C2A" stroke-width="3" fill="none"/>'


def bulle_pensee(cx, cy, rx, ry, vers):
    vx, vy = vers
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" stroke="#2C2C2A" stroke-width="2"/>'
    for i, r in enumerate([6, 4.5, 3]):
        t = .45 + i * .2
        s += f'<circle cx="{cx + (vx - cx) * t:.0f}" cy="{cy + ry * .6 + (vy - cy - ry * .6) * t:.0f}" r="{r}" fill="#fff" stroke="#2C2C2A" stroke-width="1.6"/>'
    return s


def gromperekichelcher(x, y):
    s = ''
    for dx, dy in [(-22, 4), (0, -4), (22, 5)]:
        s += (f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="17" ry="12" fill="#D9963A"/><ellipse cx="{x + dx}" cy="{y + dy - 2}" rx="13" ry="8" fill="#E8B04E"/>'
              f'<path d="M{x + dx - 6} {y + dy - 3} l3 2 M{x + dx + 3} {y + dy - 5} l3 2 M{x + dx} {y + dy + 2} l3 1" stroke="#B5762A" stroke-width="1.4"/>')
    return s


def etincelles(pts, couleur='#F5C542'):
    return ''.join(f'<path d="M{x} {y - 7} L{x + 2} {y - 2} L{x + 7} {y} L{x + 2} {y + 2} L{x} {y + 7} L{x - 2} {y + 2} L{x - 7} {y} L{x - 2} {y - 2} Z" fill="{couleur}"/>' for x, y in pts)


def marque(x, y, texte, couleur='#E8473F', taille=30):
    return onomatopee(x, y, texte, taille, couleur, 0)


# ------------------------------------------------------------ Hiver et montagne (ajoutés le 2026-12-11)
def pin_neige(x, y, s, couleur='#3B6D11'):
    """Sapin avec un peu de neige sur les branches."""
    return (pin(x, y, s, couleur) + f'<g transform="translate({x},{y}) scale({s})" fill="#FFFFFF">'
            '<path d="M0 -33 L3.6 -23 L-3.6 -23 Z"/><path d="M-2.5 -13 L2.5 -13 L5 -6 L-5 -6 Z" opacity=".85"/></g>')


def ext_neige(colline=False):
    """Paysage d'Ardenne sous la neige, de jour. colline=True ajoute une colline au fond à droite."""
    s = '<rect width="400" height="400" fill="#D4E4F2"/>'
    if colline:
        s += ('<path d="M170 330 C225 250 290 128 335 128 C368 128 388 168 400 182 L400 400 L170 400 Z" fill="#F4F8FB" stroke="#AFC2D2" stroke-width="2"/>'
              + pin_neige(335, 130, .75) + pin_neige(318, 158, .6) + pin_neige(356, 156, .6))
    s += ('<path d="M0 238 C90 214 200 226 290 236 C340 241 375 230 400 228 L400 400 L0 400 Z" fill="#C3D3E0"/>'
          + pin(30, 232, .7, '#7FA0B8') + pin(52, 228, .6, '#7FA0B8') + pin(378, 229, .6, '#7FA0B8') +
          '<path d="M0 292 C110 272 240 284 400 268 L400 400 L0 400 Z" fill="#E3ECF3"/>'
          + pin_neige(18, 292, 1.1) + pin_neige(44, 288, 1) +
          '<path d="M0 352 C120 338 260 346 400 334 L400 400 L0 400 Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="2"/>')
    return s


def pente_neige():
    """Pente enneigée qui monte vers la droite (sol : de y≈392 à gauche à y≈250 à droite)."""
    return ('<rect width="400" height="400" fill="#D4E4F2"/>'
            '<path d="M0 250 C90 228 200 238 290 244 C340 248 375 238 400 236 L400 400 L0 400 Z" fill="#C3D3E0"/>'
            + pin(300, 246, .6, '#7FA0B8') + pin(320, 244, .5, '#7FA0B8') +
            '<path d="M0 318 C110 300 240 310 400 296 L400 400 L0 400 Z" fill="#E3ECF3"/>'
            '<path d="M0 400 L0 392 C120 366 260 306 400 250 L400 400 Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="2"/>')


def sommet_neige():
    """Sommet enneigé, brouillard dans les vallées (sol : y≈331 au centre, y≈345 aux bords)."""
    return ('<rect width="400" height="400" fill="#D4E4F2"/>'
            '<path d="M0 296 C80 282 160 294 240 286 C300 280 360 290 400 284 L400 400 L0 400 Z" fill="#B7C9D8"/>'
            + pin(60, 292, .45, '#7FA0B8') + pin(74, 291, .38, '#7FA0B8') + pin(300, 284, .45, '#7FA0B8') +
            '<path d="M0 300 C100 290 200 306 300 296 C350 292 380 298 400 296 L400 322 L0 322 Z" fill="#FFFFFF" opacity=".75"/>'
            '<path d="M0 350 C100 325 300 325 400 350 L400 400 L0 400 Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="2"/>')


def bonnet_laine(couleur='#D85A30', l=18.5, y=-1, haut=27):
    """Bonnet de laine à pompon, dans le repère d'un personnage, à ajouter après lui :
    g(papa(...) + bonnet_laine(), x, y, s) ; pour fiston : bonnet_laine(c, 16.5, 3, 22)."""
    return (f'<path d="M{-l} {y} C{-l} {y - haut} {l} {y - haut} {l} {y} Z" fill="{couleur}"/>'
            f'<path d="M{-l * .5:.1f} {y - 2} L{-l * .45:.1f} {y - haut * .55:.1f} M0 {y - 2} L0 {y - haut * .7:.1f} M{l * .5:.1f} {y - 2} L{l * .45:.1f} {y - haut * .55:.1f}" '
            'stroke="#000" stroke-opacity=".14" stroke-width="1.4" stroke-linecap="round"/>'
            f'<rect x="{-l - 1.5}" y="{y - 2}" width="{2 * l + 3}" height="7" rx="3.5" fill="{couleur}"/>'
            f'<rect x="{-l - 1.5}" y="{y - 2}" width="{2 * l + 3}" height="7" rx="3.5" fill="#000" opacity=".12"/>'
            f'<circle cx="0" cy="{y - haut * .75 - 2:.1f}" r="4.6" fill="#F7F5EF"/>')


def sac_a_dos(couleur='#3B6D11'):
    """Sac à dos de papa, dans son repère. Renvoie (dos, bretelles) :
    g(dos + papa(...) + bretelles, x, y, s)."""
    dos = f'<rect x="-27" y="30" width="54" height="46" rx="11" fill="{couleur}"/>'
    bretelles = '<path d="M-11 36 L-13 67 M11 36 L13 67" stroke="#27500A" stroke-width="4" stroke-linecap="round"/>'
    return dos, bretelles


def baton_marche():
    """Bâton de marche tenu dans la main droite de papa (bras_d='cote'), dans son repère, à dessiner avant lui."""
    return '<path d="M40 43 L50 99" stroke="#8A5A2B" stroke-width="3.2" stroke-linecap="round"/>'


def drapeau(x, y, h=90, couleur='#E8473F', embleme=None, s=1):
    """Drapeau planté : pied du mât en (x, y). embleme : None, 'soleil' ou 'gland'."""
    w, fh, t = 56 * s, 36 * s, y - h
    d = (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{t}" stroke="#6B4423" stroke-width="{3 * s:.1f}" stroke-linecap="round"/>'
         f'<path d="M{x} {t + 2 * s:.1f} Q{x + w * .5:.1f} {t - 5 * s:.1f} {x + w:.1f} {t + 2 * s:.1f} L{x + w:.1f} {t + 2 * s + fh:.1f} '
         f'Q{x + w * .5:.1f} {t - 5 * s + fh:.1f} {x} {t + 2 * s + fh:.1f} Z" fill="{couleur}" stroke="#2C2C2A" stroke-width="{1.5 * s:.1f}" stroke-linejoin="round"/>'
         f'<circle cx="{x}" cy="{t}" r="{3.2 * s:.1f}" fill="#F5C542"/>')
    cx, cy = x + w * .5, t + 2 * s + fh * .5 - 1.5 * s
    if embleme == 'soleil':
        d += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{8 * s:.1f}" fill="#FAC775"/>'
        d += ''.join(f'<path d="M{cx + dx * 11 * s:.1f} {cy + dy * 11 * s:.1f} L{cx + dx * 15 * s:.1f} {cy + dy * 15 * s:.1f}" stroke="#FAC775" stroke-width="{2.2 * s:.1f}" stroke-linecap="round"/>'
                     for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
    elif embleme == 'gland':
        d += (f'<ellipse cx="{cx:.1f}" cy="{cy + 3 * s:.1f}" rx="{6.5 * s:.1f}" ry="{8.5 * s:.1f}" fill="#B5762A"/>'
              f'<path d="M{cx - 8 * s:.1f} {cy - 1 * s:.1f} Q{cx:.1f} {cy - 11 * s:.1f} {cx + 8 * s:.1f} {cy - 1 * s:.1f} Z" fill="#633806"/>'
              f'<path d="M{cx:.1f} {cy - 6 * s:.1f} L{cx + 1.5 * s:.1f} {cy - 11 * s:.1f}" stroke="#633806" stroke-width="{2 * s:.1f}" stroke-linecap="round"/>')
    return d


def bonhomme_neige(x, y, s=1, echarpe='#E8473F'):
    """Bonhomme de neige, pied en (x, y), environ 90 × s de haut."""
    c = ('<g stroke="#6B4423" stroke-width="2.4" stroke-linecap="round" fill="none"><path d="M-14 -54 L-32 -66 M-25 -60 L-30 -52"/><path d="M14 -54 L32 -68 M25 -63 L31 -72"/></g>'
         '<g fill="#FFFFFF" stroke="#B9CAD8" stroke-width="1.6"><circle cx="0" cy="-22" r="22"/><circle cx="0" cy="-54" r="16"/><circle cx="0" cy="-78" r="12"/></g>'
         f'<path d="M-12 -68 Q0 -63 12 -68 L12 -63 Q0 -58 -12 -63 Z" fill="{echarpe}"/><path d="M6 -64 L9 -50 L14 -51 L11 -64 Z" fill="{echarpe}"/>'
         '<circle cx="-4" cy="-81" r="1.7" fill="#2C2C2A"/><circle cx="4" cy="-81" r="1.7" fill="#2C2C2A"/>'
         '<path d="M-1 -77 L-12 -75 L-1 -74 Z" fill="#E8873A"/>'
         '<circle cx="0" cy="-54" r="1.8" fill="#2C2C2A"/><circle cx="0" cy="-46" r="1.8" fill="#2C2C2A"/><circle cx="0" cy="-30" r="2" fill="#2C2C2A"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def panneau(x, y, lignes, w=78):
    """Petit panneau de bois planté : pied du poteau en (x, y)."""
    h = 14 + 15 * len(lignes)
    s = (f'<rect x="{x - 3}" y="{y - h - 34}" width="6" height="{h + 34}" fill="#6B4423"/>'
         f'<rect x="{x - w / 2}" y="{y - h - 40}" width="{w}" height="{h}" rx="4" fill="#B98A5A" stroke="#6B4423" stroke-width="2"/>')
    for i, l in enumerate(lignes):
        s += (f'<text x="{x}" y="{y - h - 40 + 20 + 15 * i}" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="12.5" '
              f'font-weight="800" fill="#3A2412">{l}</text>')
    return s


# ------------------------------------------------------------ Cuisine et pain d'épices (ajoutés le 2026-12-12)
def cuisine(fenetre=(250, 54), neige=True):
    """Cuisine de la maison : mur crème, plinthe, parquet à partir de y=340 (pieds vers y=372).
    fenetre=(x, y) : coin haut gauche du vitrage (110 × 90), ou None. neige=True : Ardenne enneigée dehors."""
    s = ('<rect width="400" height="400" fill="#F6E7D8"/>'
         '<rect y="334" width="400" height="8" fill="#E2CDB4"/><rect y="340" width="400" height="60" fill="#B98A5A"/>'
         + ''.join(f'<path d="M0 {352 + i * 14} L400 {352 + i * 14}" stroke="#A0743F" stroke-width="1.5"/>' for i in range(4)))
    if fenetre:
        x, y = fenetre
        ciel, sol = ('#D4E4F2', '#F4F8FB') if neige else ('#E6F1FB', '#97C459')
        s += (f'<rect x="{x - 7}" y="{y - 7}" width="124" height="104" rx="4" fill="#8A5A2B"/>'
              f'<rect x="{x}" y="{y}" width="110" height="90" fill="{ciel}"/>'
              f'<path d="M{x} {y + 58} C{x + 30} {y + 48} {x + 70} {y + 54} {x + 110} {y + 46} L{x + 110} {y + 90} L{x} {y + 90} Z" fill="{sol}"/>')
        s += (pin_neige(x + 20, y + 58, .55) + pin_neige(x + 86, y + 52, .5)) if neige else (pin(x + 20, y + 58, .55, '#3B6D11') + pin(x + 86, y + 52, .5, '#3B6D11'))
        if neige:
            s += ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="1.6" fill="#fff"/>' for dx, dy in [(12, 12), (40, 22), (66, 9), (95, 26), (28, 38), (78, 40), (52, 52)])
        s += (f'<path d="M{x + 55} {y} L{x + 55} {y + 90} M{x} {y + 45} L{x + 110} {y + 45}" stroke="#8A5A2B" stroke-width="4"/>'
              f'<rect x="{x - 11}" y="{y + 90}" width="132" height="8" rx="2" fill="#A0743F"/>')
    return s


def table_cuisine(x0, x1, y=296, sol=372):
    """Table de cuisine vue de face : plateau de x0 à x1, dessus en y, pieds jusqu'au sol."""
    return (f'<rect x="{x0 + 12}" y="{y + 10}" width="8" height="{sol - y - 10}" fill="#6B4423"/>'
            f'<rect x="{x1 - 20}" y="{y + 10}" width="8" height="{sol - y - 10}" fill="#6B4423"/>'
            f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="12" rx="2" fill="#A0743F"/>'
            f'<rect x="{x0}" y="{y + 9}" width="{x1 - x0}" height="3" fill="#8A5A2B"/>')


def maison_pain_epices(x, y, s=1, panneaux=6, mangee=False, deco=True):
    """Notre maison en pain d'épices sur son assiette : base en (x, y), environ 140 × 115 à s=1.
    Toit avec jusqu'à 6 panneaux solaires en chocolat (panneaux=0 à 6), caméras en bonbons, guirlande.
    mangee=True : il ne reste que les traces de glaçage des panneaux, et des miettes."""
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
    c = ('<ellipse cx="0" cy="3" rx="72" ry="8" fill="#F7F5EF" stroke="#C9C6BD" stroke-width="1.5"/>'
         # cheminée (derrière le toit)
         '<rect x="22" y="-108" width="13" height="30" fill="#C47A3A" stroke="#8A4B1E" stroke-width="1.5"/>'
         '<path d="M20 -108 L37 -108" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
         # murs, porte, fenêtres
         '<rect x="-50" y="-48" width="100" height="48" rx="2" fill="#C47A3A" stroke="#8A4B1E" stroke-width="1.5"/>'
         '<path d="M-8 0 L-8 -20 Q0 -30 8 -20 L8 0 Z" fill="#8A4B1E" stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round"/>'
         '<circle cx="4" cy="-10" r="1.6" fill="#F5C542"/>')
    for fx in (-38, 22):
        c += (f'<rect x="{fx}" y="-38" width="16" height="14" rx="1.5" fill="#F5C542" stroke="#FFFFFF" stroke-width="2"/>'
              f'<path d="M{fx + 8} -38 L{fx + 8} -24 M{fx} -31 L{fx + 16} -31" stroke="#FFFFFF" stroke-width="1.6"/>')
    c += ('<path d="M-50 -2' + ''.join(f' Q{-45 + 10 * i} 3 {-40 + 10 * i} -2' for i in range(10)) + '" stroke="#FFFFFF" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
          # toit
          '<path d="M-62 -46 L62 -46 L46 -90 L-46 -90 Z" fill="#B5692E" stroke="#8A4B1E" stroke-width="1.5" stroke-linejoin="round"/>')
    places = [(-40 + 28 * i, -84 + 18 * r) for r in range(2) for i in range(3)]
    for n, (px, py) in enumerate(places):
        if mangee:
            c += f'<rect x="{px}" y="{py}" width="24" height="14" rx="1.5" fill="#CB8A52" stroke="#FFFFFF" stroke-width="1.4" stroke-dasharray="3 2"/>'
        elif n < panneaux:
            c += (f'<rect x="{px}" y="{py}" width="24" height="14" rx="1.5" fill="#3E2414" stroke="#2A170C" stroke-width="1"/>'
                  f'<path d="M{px + 8} {py} L{px + 8} {py + 14} M{px + 16} {py} L{px + 16} {py + 14} M{px} {py + 7} L{px + 24} {py + 7}" stroke="#6B4423" stroke-width=".9"/>'
                  f'<path d="M{px + 2} {py + 2} L{px + 6} {py + 2}" stroke="#8A5A3A" stroke-width="1" stroke-linecap="round"/>')
        else:
            c += f'<rect x="{px}" y="{py}" width="24" height="14" rx="1.5" fill="none" stroke="#FFFFFF" stroke-width="1.4" stroke-dasharray="3 2"/>'
    # glaçage du faîtage et du bord du toit, avec des coulures
    c += ('<path d="M-48 -90 L48 -90" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
          '<path d="M-64 -46 L64 -46" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
          + ''.join(f'<ellipse cx="{dx}" cy="-42.5" rx="2.4" ry="{3 + (i % 3)}" fill="#FFFFFF"/>' for i, dx in enumerate(range(-56, 60, 14))))
    if deco:
        # caméras en bonbons sous le toit et guirlande de petits bonbons
        for cx in (-44, 44):
            c += f'<circle cx="{cx}" cy="-36" r="4.2" fill="#E8473F" stroke="#8A4B1E" stroke-width=".8"/><circle cx="{cx - 1}" cy="-36" r="1.6" fill="#2C2C2A"/>'
        c += ''.join(f'<circle cx="{-26 + 8 * i}" cy="{-37 if i % 2 else -35}" r="2" fill="{cou[i % 4]}"/>' for i in range(7))
    if mangee:
        c += ''.join(f'<circle cx="{mx}" cy="{my}" r="{r}" fill="#6B4423"/>' for mx, my, r in [(-60, 3, 1.6), (-52, 6, 1.2), (52, 5, 1.5), (60, 2, 1.1), (44, 7, 1)])
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def pieces_pain_epices(x, y, s=1):
    """Ingrédients posés sur la table, base en (x, y) : morceaux de pain d'épices, bol de glaçage,
    tablette de chocolat et bonbons, sur environ 150 × 60 à s=1."""
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
    c = ('<path d="M-70 0 L-62 -52 L-30 -52 L-36 0 Z" fill="#C47A3A" stroke="#8A4B1E" stroke-width="1.5" stroke-linejoin="round"/>'
         '<path d="M-48 0 L-44 -40 L-6 -60 L-14 0 Z" fill="#B5692E" stroke="#8A4B1E" stroke-width="1.5" stroke-linejoin="round"/>'
         '<path d="M-2 0 Q-2 -22 22 -22 Q46 -22 46 0 Z" fill="#E9F0F6" stroke="#8E9AA6" stroke-width="1.5"/>'
         '<path d="M2 -16 Q10 -26 22 -24 Q34 -27 42 -16 Q30 -20 22 -18 Q12 -21 2 -16 Z" fill="#FFFFFF"/>'
         '<path d="M30 -24 L40 -44" stroke="#A9ADB1" stroke-width="2.4" stroke-linecap="round"/>'
         '<rect x="52" y="-8" width="34" height="8" rx="1.5" fill="#3E2414" stroke="#2A170C" stroke-width="1"/>'
         '<path d="M60.5 -8 L60.5 0 M69 -8 L69 0 M77.5 -8 L77.5 0" stroke="#6B4423" stroke-width=".9"/>')
    c += ''.join(f'<circle cx="{bx}" cy="{by}" r="2.6" fill="{cou[i % 4]}"/>' for i, (bx, by) in enumerate([(-26, -2.6), (-20, -2.6), (-23, -7.4), (90, -2.6), (96, -2.6)]))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def chocolat_bouche():
    """Traces de chocolat autour de la bouche de fiston, dans son repère, à ajouter après lui."""
    return ('<g fill="#5A3317" opacity=".85"><circle cx="-7" cy="22" r="2.2"/><circle cx="7.2" cy="23.5" r="1.9"/>'
            '<circle cx="1.5" cy="27.4" r="1.7"/><circle cx="-3.5" cy="26.6" r="1.2"/></g>')


def carre_chocolat(x, y, s=1, angle=0):
    """Panneau solaire en chocolat isolé (24 × 14 à s=1), centré en (x, y)."""
    return (f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">'
            '<rect x="-12" y="-7" width="24" height="14" rx="1.5" fill="#3E2414" stroke="#2A170C" stroke-width="1"/>'
            '<path d="M-4 -7 L-4 7 M4 -7 L4 7 M-12 0 L12 0" stroke="#6B4423" stroke-width=".9"/></g>')


# ------------------------------------------------------------ Salon et chant choral (ajoutés le 2026-12-13)
def salon(fenetre=(150, 62), soir=True):
    """Salon de la maison : mur lin clair, plinthe, parquet à partir de y=340 (pieds vers y=372).
    fenetre=(x, y) : coin haut gauche du vitrage (110 × 90), ou None. soir=True : Ardenne enneigée à la nuit tombante."""
    s = ('<rect width="400" height="400" fill="#EDE3D1"/>'
         '<rect y="334" width="400" height="8" fill="#D6C5A8"/><rect y="340" width="400" height="60" fill="#B98A5A"/>'
         + ''.join(f'<path d="M0 {352 + i * 14} L400 {352 + i * 14}" stroke="#A0743F" stroke-width="1.5"/>' for i in range(4)))
    if fenetre:
        x, y = fenetre
        ciel = '#36557A' if soir else '#D4E4F2'
        s += (f'<rect x="{x - 7}" y="{y - 7}" width="124" height="104" rx="4" fill="#8A5A2B"/>'
              f'<rect x="{x}" y="{y}" width="110" height="90" fill="{ciel}"/>'
              f'<path d="M{x} {y + 58} C{x + 30} {y + 48} {x + 70} {y + 54} {x + 110} {y + 46} L{x + 110} {y + 90} L{x} {y + 90} Z" fill="#E8EEF4"/>'
              + pin_neige(x + 20, y + 58, .55, '#2F5A1E') + pin_neige(x + 86, y + 52, .5, '#2F5A1E')
              + ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="1.5" fill="#fff"/>' for dx, dy in [(12, 12), (40, 22), (66, 9), (95, 26), (28, 38), (78, 36), (52, 48)])
              + f'<path d="M{x + 55} {y} L{x + 55} {y + 90} M{x} {y + 45} L{x + 110} {y + 45}" stroke="#8A5A2B" stroke-width="4"/>'
              f'<rect x="{x - 11}" y="{y + 90}" width="132" height="8" rx="2" fill="#A0743F"/>')
    return s


def porte_ouverte(x=16):
    """Porte d'entrée grande ouverte sur la neige à la nuit tombante : embrasure de x à x+104, de y=142 au sol (y=342).
    Le battant est rabattu contre le mur, à gauche de l'embrasure."""
    return (f'<rect x="{x - 8}" y="134" width="120" height="210" fill="#8A5A2B"/>'
            f'<rect x="{x}" y="142" width="104" height="200" fill="#36557A"/>'
            f'<path d="M{x} 300 C{x + 30} 292 {x + 70} 296 {x + 104} 288 L{x + 104} 342 L{x} 342 Z" fill="#E8EEF4"/>'
            + pin_neige(x + 24, 298, .7, '#2F5A1E')
            + ''.join(f'<circle cx="{x + dx}" cy="{dy}" r="1.6" fill="#fff"/>' for dx, dy in [(14, 160), (44, 176), (80, 158), (24, 214), (66, 226), (92, 200), (38, 262), (84, 250)])
            + f'<path d="M{x} 142 L{x - 14} 128 L{x - 14} 356 L{x} 342 Z" fill="#633806"/>'
            f'<circle cx="{x - 9}" cy="244" r="2" fill="#F5C542"/>'
            f'<rect x="{x - 10}" y="338" width="124" height="6" rx="1" fill="#6B4423"/>')


def gueridon(x, y=300, sol=372, w=56):
    """Petit guéridon rond vu de face : plateau centré en x, dessus en y, pied jusqu'au sol."""
    return (f'<rect x="{x - 3}" y="{y + 6}" width="6" height="{sol - y - 10}" fill="#6B4423"/>'
            f'<ellipse cx="{x}" cy="{sol - 2}" rx="{w * .32:.1f}" ry="4" fill="#6B4423"/>'
            f'<ellipse cx="{x}" cy="{y + 4}" rx="{w / 2}" ry="5" fill="#8A5A2B"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="5" fill="#A0743F"/>')


def enceinte(x, y, s=1, active=False):
    """Enceinte connectée posée en (x, y) (dessous), environ 26 × 34 à s=1.
    active=True : anneau lumineux bleu et ondes sonores (elle parle)."""
    anneau = '#4FA3E0' if active else '#6B6F73'
    c = ('<ellipse cx="0" cy="0" rx="13" ry="2.5" fill="#000" opacity=".15"/>'
         '<path d="M-13 -30 L-13 -4 Q-13 0 -9 0 L9 0 Q13 0 13 -4 L13 -30 Z" fill="#4A4F55"/>'
         + ''.join(f'<path d="M-11 {-25 + 5 * i} L11 {-25 + 5 * i}" stroke="#3A3F44" stroke-width="1" stroke-dasharray="1.5 1.5"/>' for i in range(5))
         + '<ellipse cx="0" cy="-30" rx="13" ry="3.6" fill="#2C2C2A"/>'
         f'<ellipse cx="0" cy="-30" rx="9.5" ry="2.3" fill="none" stroke="{anneau}" stroke-width="1.6"/>')
    if active:
        c += ('<ellipse cx="0" cy="-30" rx="16" ry="5.5" fill="#4FA3E0" opacity=".3"/>'
              '<g stroke="#4FA3E0" stroke-width="2" fill="none" stroke-linecap="round">'
              '<path d="M18 -24 Q22 -16 18 -8"/><path d="M23 -28 Q29 -16 23 -4"/>'
              '<path d="M-18 -24 Q-22 -16 -18 -8"/><path d="M-23 -28 Q-29 -16 -23 -4"/></g>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def sapin_salon(x, y, s=1, allume=False):
    """Sapin de Noël du salon, même silhouette que sapin() : pied en (x, y + 6 × s), environ 52 × 76 à s=1.
    allume=False : guirlande éteinte ; allume=True : guirlande lumineuse, halo et étoile qui brille."""
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
    c = '<ellipse cx="0" cy="-28" rx="44" ry="50" fill="#FAC775" opacity=".3"/>' if allume else ''
    c += ('<rect x="-3" y="-2" width="6" height="8" fill="#633806"/>'
          '<path d="M0 -62 L16 -34 L8 -34 L22 -12 L12 -12 L26 4 L-26 4 L-12 -12 L-22 -12 L-8 -34 L-16 -34 Z" fill="#2F6B1E"/>')
    c += ''.join(f'<circle cx="{bx}" cy="{by}" r="2.3" fill="{cou[i % 3]}"/>' for i, (bx, by) in enumerate([(-6, -27), (6, -30), (-12, -8), (11, -6), (0, -48)]))
    festons = [((-10, -42), (0, -36), (10, -44)), ((-17, -23), (0, -14), (17, -24)), ((-22, -4), (0, 6), (22, -5))]
    lampes = []
    for (x0, y0), (cx, cy), (x1, y1) in festons:
        c += f'<path d="M{x0} {y0} Q{cx} {cy} {x1} {y1}" stroke="#2C2C2A" stroke-width=".7" fill="none"/>'
        n = 5
        for k in range(n + 1):
            t = k / n
            lampes.append(((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1))
    for i, (lx, ly) in enumerate(lampes):
        if allume:
            col = cou[i % 4]
            c += (f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.6" fill="{col}" opacity=".35"/>'
                  f'<circle class="bulb" cx="{lx:.1f}" cy="{ly:.1f}" r="1.7" fill="{col}" style="animation-delay:{(i % 5) * .35:.2f}s"/>')
        else:
            c += f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="1.4" fill="#C9C6BD"/>'
    etoile = 'M0 -70 l2.4 5 5.4 .4 -4.2 3.4 1.3 5.2 -4.9 -3 -4.9 3 1.3 -5.2 -4.2 -3.4 5.4 -.4 Z'
    if allume:
        c += ('<circle cx="0" cy="-64" r="9" fill="#FAC775" opacity=".45"/>'
              '<g stroke="#F5C542" stroke-width="1.2" stroke-linecap="round"><path d="M0 -76 L0 -80 M8 -70 L11 -73 M-8 -70 L-11 -73 M10 -63 L14 -63 M-10 -63 L-14 -63"/></g>'
              f'<path d="{etoile}" fill="#F5C542"/>')
    else:
        c += f'<path d="{etoile}" fill="#C9A94E"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def bulle_choeur(x, y, w, lignes, queues, taille=15, fond='#FFFFFF'):
    """Bulle dite ou chantée à plusieurs : comme bulle(), mais avec une queue vers chaque personnage."""
    h = len(lignes) * taille * 1.22 + 16
    s = bulle(x, y, w, lignes, queues[0], taille=taille, fond=fond)
    for qx, qy in queues[1:]:
        bx = min(max(qx, x + 22), x + w - 22)
        bord = y + h if qy > y + h else y
        dec = -1.5 if bord == y + h else 1.5
        s += (f'<path d="M{bx - 9} {bord:.1f} L{qx} {qy} L{bx + 9} {bord:.1f} Z" fill="{fond}" stroke="{SOMBRE}" stroke-width="2" stroke-linejoin="round"/>'
              f'<path d="M{bx - 7.5} {bord + dec:.1f} L{qx + (bx - qx) * .12:.1f} {qy + (bord - qy) * .12:.1f} L{bx + 7.5} {bord + dec:.1f} Z" fill="{fond}"/>')
    return s


# ------------------------------------------------------------ Journée du singe (ajoutés le 2026-12-14)
def peluche_singe(x, y, s=1, coucou=False):
    """Peluche de singe assise, base en (x, y), environ 44 × 46 à s=1 (queue comprise, à droite).
    coucou=True : elle lève le bras droit de l'image."""
    brun, clair, fonce = '#7A4A26', '#F0D3A8', '#2C2C2A'
    bras_d = 'M8 -17 L15 -27' if coucou else 'M8 -17 L12 -7'
    c = (f'<path d="M8 -5 Q24 -3 22 -16 Q20 -25 13 -21" stroke="{brun}" stroke-width="3" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="0" cy="-12" rx="10.5" ry="11.5" fill="{brun}"/><ellipse cx="0" cy="-10" rx="6.5" ry="7.5" fill="{clair}"/>'
         f'<path d="M-8 -17 L-12 -7 {bras_d}" stroke="{brun}" stroke-width="4.4" stroke-linecap="round"/>'
         f'<ellipse cx="-7" cy="-2.5" rx="5.5" ry="3.6" fill="{brun}"/><ellipse cx="7" cy="-2.5" rx="5.5" ry="3.6" fill="{brun}"/>'
         f'<ellipse cx="-9.5" cy="-2.2" rx="2.4" ry="2" fill="{clair}"/><ellipse cx="9.5" cy="-2.2" rx="2.4" ry="2" fill="{clair}"/>'
         f'<circle cx="-10.5" cy="-32" r="4.4" fill="{brun}"/><circle cx="10.5" cy="-32" r="4.4" fill="{brun}"/>'
         f'<circle cx="-10.5" cy="-32" r="2.4" fill="{clair}"/><circle cx="10.5" cy="-32" r="2.4" fill="{clair}"/>'
         f'<circle cx="0" cy="-32" r="10.5" fill="{brun}"/>'
         f'<circle cx="-3.4" cy="-33" r="3.8" fill="{clair}"/><circle cx="3.4" cy="-33" r="3.8" fill="{clair}"/>'
         f'<ellipse cx="0" cy="-27.5" rx="7" ry="5.2" fill="{clair}"/>'
         f'<circle cx="-3.4" cy="-33" r="1.3" fill="{fonce}"/><circle cx="3.4" cy="-33" r="1.3" fill="{fonce}"/>'
         f'<circle cx="-1.2" cy="-28.6" r=".6" fill="{fonce}"/><circle cx="1.2" cy="-28.6" r=".6" fill="{fonce}"/>'
         f'<path d="M-3 -26 Q0 -23.4 3 -26" stroke="{fonce}" stroke-width="1" fill="none" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Journée du thé (ajoutés le 2026-12-15)
def theiere(x, y, s=1, couleur='#4FA3E0', miroir=False, vapeur=False):
    """Théière posée en (x, y) (dessous), bec à gauche, environ 54 × 40 à s=1.
    miroir=True : bec à droite et anse à gauche, l'anse est alors vers (x - 24 × s, y - 16 × s)."""
    sx = -s if miroir else s
    c = ('<ellipse cx="0" cy="0" rx="17" ry="2.5" fill="#000" opacity=".15"/>'
         f'<path d="M-14 -10 Q-22 -12 -26 -26 L-22 -27.5 Q-19 -18 -13 -17 Z" fill="{couleur}"/>'
         f'<path d="M15 -26 Q28 -27 26 -15 Q24 -6 14 -6" stroke="{couleur}" stroke-width="3.6" fill="none" stroke-linecap="round"/>'
         f'<path d="M-18 -15 Q-18 -32 0 -32 Q18 -32 18 -15 Q18 0 0 0 Q-18 0 -18 -15 Z" fill="{couleur}"/>'
         '<path d="M-17 -11 Q0 -5 17 -11" stroke="#F7F5EF" stroke-width="2" fill="none" opacity=".7"/>'
         f'<path d="M-10 -30.5 Q0 -39 10 -30.5 Z" fill="{couleur}" stroke="#2C2C2A" stroke-opacity=".3" stroke-width="1"/>'
         '<circle cx="0" cy="-37.5" r="2.8" fill="#F7F5EF"/>'
         '<path d="M-11 -21 Q-9 -26 -4 -27.5" stroke="#FFFFFF" stroke-width="2" fill="none" stroke-linecap="round" opacity=".55"/>')
    if vapeur:
        c += '<path d="M-26 -31 q-3 -4 0 -8 q3 -4 0 -8 M-21 -32 q-3 -3 0 -6" stroke="#B4B2A9" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{c}</g>'


def tasse_the(x, y, s=1, couleur='#F7F5EF', vapeur=True):
    """Tasse de thé sur sa soucoupe, posée en (x, y), avec l'étiquette du sachet qui pend. Environ 30 × 22 à s=1."""
    c = ('<ellipse cx="0" cy="-1.5" rx="15" ry="3" fill="#E2DED3" stroke="#B4B2A9" stroke-width="1"/>'
         f'<path d="M8 -15 Q15.5 -15.5 14 -10 Q12.5 -6 6.5 -6" stroke="{couleur}" stroke-width="2.4" fill="none"/>'
         f'<path d="M-10 -17 L10 -17 Q10 -3 0 -3 Q-10 -3 -10 -17 Z" fill="{couleur}" stroke="#B4B2A9" stroke-width="1"/>'
         '<ellipse cx="0" cy="-17" rx="10" ry="2.2" fill="#B5762A"/>'
         '<path d="M-2 -17.5 Q-10 -19.5 -11.5 -10.5" stroke="#B4B2A9" stroke-width=".7" fill="none"/>'
         '<rect x="-14.5" y="-10.5" width="6" height="6.5" rx=".8" fill="#F5C542" stroke="#B5762A" stroke-width=".6"/>')
    if vapeur:
        c += '<path d="M-3 -22 q-2.5 -4 0 -7 q2.5 -3 0 -6 M4 -22 q-2.5 -4 0 -7" stroke="#B4B2A9" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def boite_the(x, y, s=1, couleur='#5CC98A'):
    """Boîte à thé en métal marquée « THÉ », posée en (x, y), environ 30 × 34 à s=1."""
    c = (f'<rect x="-14" y="-30" width="28" height="30" rx="2" fill="{couleur}"/>'
         '<rect x="-14" y="-30" width="5" height="30" fill="#FFFFFF" opacity=".25"/>'
         '<rect x="-15" y="-34" width="30" height="6" rx="1.5" fill="#3A3F44"/>'
         '<rect x="-10.5" y="-22" width="21" height="13" rx="2" fill="#F7F5EF"/>'
         f'<text x="0" y="-12" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="9" font-weight="800" fill="#2C2C2A">THÉ</text>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def sachet_the_papa():
    """Étiquette de sachet de thé qui pend de la tasse de papa (bras_d='tasse'), dans son repère, à ajouter après lui."""
    return ('<g transform="translate(0,-5)"><path d="M30.5 56.5 Q34.5 56.5 33.6 61" stroke="#F7F5EF" stroke-width=".8" fill="none"/>'
            '<rect x="31.4" y="61" width="4.4" height="4.8" rx=".6" fill="#F5C542" stroke="#B5762A" stroke-width=".5"/></g>')


def couverture(couleur='#C2554A', tasse=True):
    """Plaid enroulé autour de fiston, dans son repère, à ajouter après fiston('clap', ...) :
    g(fiston('clap', ...) + couverture(), x, y, s). tasse=True : il tient une tasse de thé à deux mains."""
    c = (f'<path d="M-13 27 Q-20 28 -21 40 L-23 64 Q0 70 23 64 L21 40 Q20 28 13 27 Q0 33 -13 27 Z" fill="{couleur}"/>'
         '<g stroke="#F7F5EF" stroke-opacity=".45" stroke-width="2.2"><path d="M-19.5 40 L19.5 40 M-21 54 L21 54"/><path d="M-9 30.5 L-9 65.5 M9 30.5 L9 65.5"/></g>'
         '<g stroke="#000" stroke-opacity=".16" stroke-width="1.2"><path d="M-20 44 L20 44 M-21.5 58 L21.5 58 M-14 30 L-14 65 M14 30 L14 65"/></g>'
         '<path d="M-2 31.5 Q4 48 3 67" stroke="#000" stroke-opacity=".25" stroke-width="1.4" fill="none"/>')
    if tasse:
        c += ('<path d="M-6 39 L6 39 Q6 50 0 50 Q-6 50 -6 39 Z" fill="#F7F5EF" stroke="#B4B2A9" stroke-width=".8"/>'
              '<ellipse cx="0" cy="39" rx="6" ry="1.4" fill="#B5762A"/>'
              '<path d="M1 38.6 Q2.8 39.6 0 42" stroke="#B4B2A9" stroke-width=".5" fill="none"/>'
              '<rect x="-1.6" y="42" width="3.2" height="3.4" rx=".5" fill="#F5C542"/>'
              f'<circle cx="-7" cy="46" r="3.4" fill="{PEAU}"/><circle cx="7" cy="46" r="3.4" fill="{PEAU}"/>')
    return c


def lunettes_soleil(couleur='#2C2C2A'):
    """Lunettes de soleil de fiston, dans son repère, à ajouter après lui."""
    return (f'<path d="M-15 14.5 L-10.5 13.6 M15 14.5 L10.5 13.6" stroke="{couleur}" stroke-width="1.2" stroke-linecap="round"/>'
            f'<rect x="-10.8" y="12" width="9.4" height="7.2" rx="2.6" fill="{couleur}"/><rect x="1.4" y="12" width="9.4" height="7.2" rx="2.6" fill="{couleur}"/>'
            f'<path d="M-1.6 13.8 Q0 12.6 1.6 13.8" stroke="{couleur}" stroke-width="1.3" fill="none"/>'
            '<path d="M-8.8 13.8 L-6.4 13.8 M3.4 13.8 L5.8 13.8" stroke="#FFFFFF" stroke-width="1.1" stroke-linecap="round" opacity=".7"/>')


def lunettes_sanglier(couleur='#1A1A18', monture='#F5C542'):
    """Lunettes de soleil du sanglier, dans son repère (tourné vers la gauche), à ajouter après lui.
    La monture est claire pour qu'on les voie sur son pelage sombre."""
    return (f'<path d="M-14.6 -14.8 L-8 -17.4" stroke="{monture}" stroke-width="1.2" stroke-linecap="round"/>'
            f'<ellipse cx="-18.6" cy="-13.8" rx="4.2" ry="3.3" fill="{couleur}" stroke="{monture}" stroke-width="1.1"/>'
            '<path d="M-20.8 -15.2 L-18.6 -15.4" stroke="#FFFFFF" stroke-width=".8" stroke-linecap="round" opacity=".8"/>')


def bouee(rx=22, y=51, ry=6.5, couleur='#E8473F'):
    """Bouée rayée à la taille d'un personnage, dans son repère. Renvoie (arriere, avant) :
    g(arriere + fiston(...) + avant, x, y, s)."""
    ar = f'M{-rx} {y} A{rx} {ry} 0 0 1 {rx} {y}'
    av = f'M{-rx} {y} A{rx} {ry} 0 0 0 {rx} {y}'
    arriere = (f'<path d="{ar}" stroke="{couleur}" stroke-width="8" fill="none"/>'
               f'<path d="{ar}" stroke="#F7F5EF" stroke-width="8" fill="none" stroke-dasharray="7 7"/>'
               f'<path d="{ar}" stroke="#000" stroke-opacity=".15" stroke-width="8" fill="none"/>')
    avant = (f'<path d="{av}" stroke="{couleur}" stroke-width="9" fill="none" stroke-linecap="round"/>'
             f'<path d="{av}" stroke="#F7F5EF" stroke-width="9" fill="none" stroke-dasharray="7 7"/>')
    return arriere, avant


def bouee_sanglier(couleur='#E8473F'):
    """Bouée autour du ventre du sanglier, dans son repère. Renvoie (arriere, avant) :
    g(arriere + sanglier() + avant, x, y_sol, 3.2)."""
    arriere = (f'<ellipse cx="3" cy="-12" rx="4.5" ry="11.5" fill="none" stroke="{couleur}" stroke-width="4.5"/>'
               '<ellipse cx="3" cy="-12" rx="4.5" ry="11.5" fill="none" stroke="#F7F5EF" stroke-width="4.5" stroke-dasharray="4.5 4.5"/>')
    av = 'M3 -23.5 A4.5 11.5 0 0 0 3 -0.5'
    avant = (f'<path d="{av}" stroke="{couleur}" stroke-width="5" fill="none"/>'
             f'<path d="{av}" stroke="#F7F5EF" stroke-width="5" fill="none" stroke-dasharray="4.5 4.5"/>')
    return arriere, avant


def seau(x, y, s=1, couleur='#4FA3E0'):
    """Seau de plage avec sa pelle, posé en (x, y), environ 30 × 36 à s=1."""
    c = ('<path d="M2 -12 L13 -33" stroke="#F5C542" stroke-width="2.6" stroke-linecap="round"/>'
         '<path d="M9.6 -34.6 L16.4 -31.4" stroke="#F5C542" stroke-width="2.6" stroke-linecap="round"/>'
         '<path d="M-11 -19 Q0 -33 11 -19" stroke="#2C2C2A" stroke-width="1" fill="none"/>'
         f'<path d="M-11 -20 L11 -20 L9 0 L-9 0 Z" fill="{couleur}"/>'
         f'<rect x="-12.5" y="-22" width="25" height="4.5" rx="1.5" fill="{couleur}"/>'
         '<rect x="-12.5" y="-22" width="25" height="4.5" rx="1.5" fill="#000" opacity=".15"/>'
         '<path d="M-6 -14 L-5 -3" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".45"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def serviette(x, y, w=130, couleur='#4FA3E0'):
    """Serviette de plage étalée au sol, vue un peu de dessus : centrée en x, bord avant en y, 16 de profondeur."""
    def pt(t, d):
        return f'{x - w / 2 + t * w + d / 2:.1f} {y - d:.1f}'
    s = f'<path d="M{pt(0, 0)} L{pt(1, 0)} L{pt(1, 16)} L{pt(0, 16)} Z" fill="{couleur}"/>'
    s += f'<path d="M{pt(0, 6)} L{pt(1, 6)} L{pt(1, 10)} L{pt(0, 10)} Z" fill="#F7F5EF"/>'
    s += ''.join(f'<path d="M{pt(t, 0)} L{pt(t, 16)}" stroke="#F5C542" stroke-width="3"/>' for t in (.06, .94))
    return s


def chateau_neige(x, y, s=1):
    """Petit château de neige moulé au seau, posé en (x, y), environ 50 × 44 à s=1, avec son fanion."""
    tours = [(-16, 22, 11), (16, 22, 11), (0, 32, 8)]
    c = '<path d="M0 -32 L0 -44" stroke="#6B4423" stroke-width="1.4"/><path d="M0 -44 L9 -41 L0 -38 Z" fill="#E8473F"/>'
    c += '<g fill="#FFFFFF" stroke="#AFC2D2" stroke-width="1.4" stroke-linejoin="round">'
    for cx, h, d in tours:
        c += (f'<path d="M{cx - d} 0 L{cx - d + 2.5} {-h} L{cx + d - 2.5} {-h} L{cx + d} 0 Z"/>'
              + ''.join(f'<rect x="{cx - d + 2.5 + i * (2 * d - 5 - 3.4) / 2:.1f}" y="{-h - 4}" width="3.4" height="4.5"/>' for i in range(3)))
    c += '</g><path d="M-3 0 L-3 -9 Q0 -13 3 -9 L3 0 Z" fill="#AFC2D2"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Journée du jouet idiot (ajoutés le 2026-12-16)
def boite_inutile(x, y, s=1, main=False, wifi=False):
    """Boîte inutile en bois fabriquée par fiston, posée en (x, y) (dessous), environ 46 × 32 à s=1.
    Interrupteur à gauche du dessus, couvercle à droite. main=True : le couvercle s'ouvre et une petite
    main mécanique sort pour remettre l'interrupteur sur arrêt (le bras monte jusqu'à y - 48 × s).
    wifi=True : ondes wifi au-dessus de la boîte (boîte connectée), jusqu'à y - 64 × s."""
    c = ('<ellipse cx="0" cy="0" rx="24" ry="2.6" fill="#000" opacity=".15"/>'
         '<rect x="-22" y="-26" width="44" height="26" rx="2" fill="#D9A066" stroke="#8A5A2B" stroke-width="1.2"/>'
         '<path d="M-20 -18 Q-6 -16 8 -18.5 M-14 -8 Q2 -6 20 -9" stroke="#B57E45" stroke-width=".8" fill="none"/>'
         '<path d="M-11 -17 l1.6 3.4 3.7 .4 -2.8 2.5 .8 3.7 -3.3 -1.9 -3.3 1.9 .8 -3.7 -2.8 -2.5 3.7 -.4 Z" fill="#E8473F"/>'
         '<rect x="4" y="-17" width="12" height="9" rx="1.5" fill="#F7F5EF" stroke="#8A5A2B" stroke-width=".7"/>'
         '<path d="M6.5 -13.5 L13.5 -13.5 M6.5 -10.8 L11.5 -10.8" stroke="#8A5A2B" stroke-width=".9" stroke-linecap="round"/>'
         # partie fixe du dessus, avec l'interrupteur
         '<rect x="-23" y="-29" width="23" height="3.6" rx="1" fill="#C98F55" stroke="#8A5A2B" stroke-width="1"/>'
         '<rect x="-18" y="-31.6" width="10" height="2.8" rx="1" fill="#3A3F44"/>')
    if main:
        # interrupteur presque revenu sur arrêt, poussé par la petite main sortie du couvercle
        c += ('<path d="M-13 -31 L-15.5 -38.5" stroke="#6B6F73" stroke-width="1.8" stroke-linecap="round"/>'
              '<circle cx="-15.7" cy="-39.2" r="2" fill="#E8473F"/>'
              '<path d="M8 -29 L5 -47 L-11 -40.5" stroke="#A9ADB1" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
              '<circle cx="5" cy="-47" r="2.4" fill="#6B6F73"/>'
              '<rect x="-14.6" y="-43" width="5.4" height="4.6" rx="2" fill="#F7F5EF" stroke="#6B6F73" stroke-width=".8"/>'
              '<path d="M-21 -44 l-3 -2 M-22 -38.5 l-3.4 0 M-20.5 -33.5 l-3 1.6" stroke="#2C2C2A" stroke-width=".9" stroke-linecap="round"/>'
              # couvercle soulevé, charnière à droite
              '<g transform="rotate(28 23 -29)"><rect x="0" y="-32.6" width="23" height="3.6" rx="1" fill="#C98F55" stroke="#8A5A2B" stroke-width="1"/></g>'
              '<path d="M1 -29 L22 -29" stroke="#2C2C2A" stroke-width="1.4"/>')
    else:
        c += ('<path d="M-13 -31 L-17.5 -37.5" stroke="#6B6F73" stroke-width="1.8" stroke-linecap="round"/>'
              '<circle cx="-17.8" cy="-38.2" r="2" fill="#E8473F"/>'
              '<rect x="0" y="-29" width="23" height="3.6" rx="1" fill="#C98F55" stroke="#8A5A2B" stroke-width="1"/>')
    if wifi:
        c += ('<g stroke="#4FA3E0" stroke-width="2.4" fill="none" stroke-linecap="round">'
              '<path d="M3 -45 Q9 -50 15 -45"/><path d="M-1 -50.5 Q9 -59 19 -50.5"/><path d="M-5 -56 Q9 -68 23 -56"/></g>'
              '<circle cx="9" cy="-40.5" r="2" fill="#4FA3E0"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def lampadaire(x, sol=372, h=150, allume=True):
    """Lampadaire du salon : pied au sol en (x, sol), abat-jour en haut (de sol - h à sol - h + 30, 46 de large).
    allume=True : abat-jour lumineux, halo et cône de lumière."""
    t = sol - h
    s = ''
    if allume:
        s += (f'<path d="M{x - 22} {t + 30} L{x + 22} {t + 30} L{x + 46} {sol} L{x - 46} {sol} Z" fill="#FAC775" opacity=".16"/>'
              f'<ellipse cx="{x}" cy="{t + 16}" rx="40" ry="32" fill="#FAC775" opacity=".3"/>')
    s += (f'<rect x="{x - 2}" y="{t + 26}" width="4" height="{h - 28}" fill="#5F5E5A"/>'
          f'<ellipse cx="{x}" cy="{sol - 2}" rx="16" ry="4" fill="#5F5E5A"/>'
          f'<path d="M{x - 15} {t} L{x + 15} {t} L{x + 23} {t + 30} L{x - 23} {t + 30} Z" fill="{"#F7E3B5" if allume else "#C9B892"}" stroke="#8A7A5A" stroke-width="1.2" stroke-linejoin="round"/>')
    return s


# ------------------------------------------------------------ Premier vol en avion (ajoutés le 2026-12-17)
def avion_papier(x, y, s=1, angle=0, par_avion=True, vol=False):
    """Avion en papier vu de côté, nez vers la droite, centré en (x, y), environ 56 × 19 à s=1.
    angle : inclinaison en degrés (négatif = nez vers le haut). par_avion=True : rayures rouges et bleues
    comme sur une enveloppe « par avion ». vol=True : traits de vitesse derrière la queue."""
    c = ('<path d="M-26 3 L30 0 L-18 10 Z" fill="#DCE3EA" stroke="#8E9AA6" stroke-width="1" stroke-linejoin="round"/>'
         '<path d="M-26 -9 L30 0 L-26 3 Z" fill="#FFFFFF" stroke="#8E9AA6" stroke-width="1" stroke-linejoin="round"/>')
    if par_avion:
        for d in ('M-24.6 -7.3 L16 -1', 'M-24.6 -6.6 L-24.6 1.6'):
            c += (f'<path d="{d}" stroke="#E8473F" stroke-width="2.2" stroke-dasharray="2.6 2.6"/>'
                  f'<path d="{d}" stroke="#2B4C8C" stroke-width="2.2" stroke-dasharray="2.6 2.6" stroke-dashoffset="2.6"/>')
    if vol:
        c += '<path d="M-32 -4 L-46 -4 M-31 2 L-52 2 M-26 8 L-40 8" stroke="#8E9AA6" stroke-width="1.6" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def lettre(x, y, w=120, h=150, lignes=(), ajout=None, angle=0, plis=False, par_avion=True, taille=13):
    """Lettre au Père Noël : feuille de w × h, coin haut gauche en (x, y), inclinée de angle degrés autour de son centre.
    lignes : texte à l'encre bleue, une entrée par ligne (sans lignes : des gribouillis, lisibles même en miroir).
    ajout : dernière ligne d'une autre écriture, au crayon brun et de travers. plis=True : traces de pliage
    (lettre dépliée d'un avion en papier). par_avion=True : bordure à rayures rouges et bleues."""
    cx, cy = x + w / 2, y + h / 2
    m = max(2.5, min(w, h) * .05)
    c = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#FFFDF6" stroke="#B4B2A9" stroke-width="1.2"/>'
    if par_avion:
        bord = f'M{x + m} {y + m} L{x + w - m} {y + m} L{x + w - m} {y + h - m} L{x + m} {y + h - m} Z'
        ep, pas = m * .9, m * 1.6
        c += (f'<path d="{bord}" fill="none" stroke="#E8473F" stroke-width="{ep:.1f}" stroke-dasharray="{pas:.1f} {pas:.1f}"/>'
              f'<path d="{bord}" fill="none" stroke="#2B4C8C" stroke-width="{ep:.1f}" stroke-dasharray="{pas:.1f} {pas:.1f}" stroke-dashoffset="{pas:.1f}"/>')
    if plis:
        c += (f'<path d="M{cx} {y} L{x} {y + w / 2} M{cx} {y} L{x + w} {y + w / 2} M{cx} {y} L{cx} {y + h} '
              f'M{x + w * .25} {y} L{x + w * .25} {y + h} M{x + w * .75} {y} L{x + w * .75} {y + h}" stroke="#C9C6BD" stroke-width=".9" fill="none"/>')
    police = "'Comic Sans MS','Chalkboard SE','Segoe Print',cursive"
    lh = taille * 1.6
    if lignes:
        for i, l in enumerate(lignes):
            c += (f'<text x="{x + m * 2 + 6:.1f}" y="{y + m * 2 + taille + 8 + i * lh:.1f}" font-family="{police}" font-size="{taille}" '
                  f'font-weight="700" fill="#2B4C8C">{l}</text>')
    else:
        for i in range(4):
            ly = y + m * 2 + 5 + i * (h - m * 4 - 6) / 4
            x0, x1 = x + m * 2 + 2, x + w - m * 2 - 2 - (w * .25 if i == 3 else 0)
            pas = (x1 - x0) / 6
            d = f'M{x0:.1f} {ly:.1f}' + ''.join(f' q{pas / 2:.1f} {-1.6 if k % 2 else 1.6} {pas:.1f} 0' for k in range(6))
            c += f'<path d="{d}" stroke="#2B4C8C" stroke-width="1.1" fill="none" stroke-linecap="round"/>'
    if ajout:
        ax, ay = x + m * 2 + 4, y + m * 2 + taille + 14 + len(lignes) * lh
        c += (f'<text x="{ax:.1f}" y="{ay:.1f}" transform="rotate(-5 {ax:.1f} {ay:.1f})" font-family="{police}" font-size="{taille + 2}" '
              f'font-weight="700" fill="#7A4A26">{ajout}</text>')
    return f'<g transform="rotate({angle} {cx:.1f} {cy:.1f})">{c}</g>'


def crayon(x, y, s=1, angle=0):
    """Crayon à papier centré en (x, y), pointe vers la droite, environ 42 × 6 à s=1."""
    c = ('<rect x="-21" y="-3" width="6" height="6" rx="1.5" fill="#F0998A"/><rect x="-16" y="-3" width="3" height="6" fill="#A9ADB1"/>'
         '<rect x="-13" y="-3" width="26" height="6" fill="#F5C542"/><path d="M-13 -1 L13 -1 M-13 1 L13 1" stroke="#D9A72E" stroke-width=".6"/>'
         '<path d="M13 -3 L21 0 L13 3 Z" fill="#E8C9A0"/><path d="M18.4 -1 L21 0 L18.4 1 Z" fill="#2C2C2A"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Journée du pull de Noël (ajoutés le 2026-12-18)
def fiston_pull_noel(*a, couleur='#C0392B', bord='#2F6B1E'):
    """Fiston en pull de Noël rouge avec un sapin sur le ventre. Mêmes arguments que fiston(), même repère."""
    f = fiston(*a)
    for avant, apres in [('#A3B5A0', couleur), ('#8DA08A', bord), ('#7F927C', '#F7F5EF')]:
        f = f.replace(avant, apres)
    motif = (f'<rect x="-14.5" y="36" width="29" height="21" fill="{couleur}"/>'
             '<path d="M-15.4 38.5 l2.2 2.2 2.2 -2.2 2.2 2.2 2.2 -2.2 M15.4 38.5 l-2.2 2.2 -2.2 -2.2 -2.2 2.2 -2.2 -2.2" stroke="#F7F5EF" stroke-width="1.2" fill="none"/>'
             '<rect x="-1.2" y="52.5" width="2.4" height="3" fill="#633806"/>'
             '<path d="M0 37.5 L4.6 44 L2.4 44 L6.6 49 L3.6 49 L8 53.2 L-8 53.2 L-3.6 49 L-6.6 49 L-2.4 44 L-4.6 44 Z" fill="#5CC98A" stroke="#1F4A14" stroke-width=".6"/>'
             '<path d="M0 34.2 l1 2 2.2 .3 -1.6 1.5 .4 2.2 -2 -1 -2 1 .4 -2.2 -1.6 -1.5 2.2 -.3 Z" fill="#F5C542"/>'
             '<circle cx="-1.6" cy="46" r="1" fill="#F5C542"/><circle cx="2.4" cy="48.4" r="1" fill="#4FA3E0"/><circle cx="-3.4" cy="51.2" r="1" fill="#E8473F"/><circle cx="3.6" cy="51.8" r="1" fill="#F5C542"/>'
             '<g fill="#F7F5EF"><circle cx="-11.5" cy="46" r="1"/><circle cx="11.5" cy="46" r="1"/><circle cx="-11.8" cy="52.5" r="1"/><circle cx="11.8" cy="52.5" r="1"/></g>')
    cou = '<rect x="-3.5" y="25"'   # le motif se place juste avant le cou : sous la tête et sous les mains jointes
    return f.replace(cou, motif + cou, 1)


def pull_sanglier():
    """Affreux pull tricoté du sanglier, dans son repère (tourné vers la gauche), à ajouter après lui :
    rayures criardes, gros pompons sur le dos et manches aux pattes avant."""
    def dos(x, e=1.0):
        r = max(0, 1 - ((x - 1) / 16.6) ** 2) ** .5 * (9 + e)
        return -12 - r, -12 + r
    coul = ['#D6409F', '#F5C542', '#2FA36B', '#E8873A', '#7F77DD']
    s = '<rect x="-11.6" y="-6" width="5.2" height="4.6" rx="1" fill="#2FA36B"/><rect x="4.4" y="-6" width="5.2" height="4.6" rx="1" fill="#2FA36B"/>'
    x0, pas = -9.5, 2.3
    for i in range(10):
        a, b = x0 + i * pas, x0 + (i + 1) * pas + .15
        (ha, ba), (hb, bb) = dos(a), dos(b)
        s += f'<path d="M{a:.2f} {ha:.2f} L{b:.2f} {hb:.2f} L{b:.2f} {bb:.2f} L{a:.2f} {ba:.2f} Z" fill="{coul[i % 5]}"/>'
    s += '<path d="M-7 -12 l1.6 -1.8 1.6 1.8 1.6 -1.8 1.6 1.8 1.6 -1.8 1.6 1.8 1.6 -1.8 1.6 1.8 1.6 -1.8 1.6 1.8 1.6 -1.8 1.6 1.8" stroke="#F7F5EF" stroke-width=".9" fill="none" stroke-linejoin="round"/>'
    for x in (-9.5, 13.5):      # col et bas du pull
        h, b = dos(x)
        s += f'<path d="M{x} {h:.2f} Q{x - 1.4} -12 {x} {b:.2f}" stroke="#E8473F" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    for x, c in [(-5, '#F7F5EF'), (1, '#E8473F'), (7, '#F7F5EF')]:
        s += f'<circle cx="{x}" cy="{dos(x)[0] - 1:.2f}" r="2.1" fill="{c}" stroke="#2C2C2A" stroke-opacity=".25" stroke-width=".4"/>'
    for x, c in [(-5, '#4FA3E0'), (1.4, '#F7F5EF'), (8, '#4FA3E0')]:
        s += f'<circle cx="{x}" cy="-7.4" r="1.5" fill="{c}"/>'
    return s


def carton_pull(x, y, s=1, texte='MON PULL'):
    """Boîte en carton fermée, posée en (x, y), environ 62 × 46 à s=1, d'où dépasse une guirlande allumée."""
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A']
    c = ('<ellipse cx="0" cy="-22" rx="44" ry="32" fill="#FAC775" opacity=".28"/>'
         '<rect x="-29" y="-38" width="58" height="38" rx="1.5" fill="#D9A066" stroke="#8A5A2B" stroke-width="1.3"/>'
         '<rect x="-31" y="-44" width="62" height="10" rx="1.5" fill="#C98F55" stroke="#8A5A2B" stroke-width="1.3"/>'
         '<rect x="-5" y="-44" width="10" height="17" fill="#EAD9B8" opacity=".85"/>'
         '<rect x="-25" y="-24" width="50" height="15" rx="2" fill="#F7F5EF" stroke="#8A5A2B" stroke-width=".7"/>'
         f'<text x="0" y="-13.3" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="8.4" font-weight="800" fill="#2C2C2A">{texte}</text>')
    lampes = []
    for d, pts in [('M-31 -36 Q-41 -30 -36 -20 Q-32 -11 -38 -3', [(-36.5, -31.5), (-37, -22), (-34.4, -13.5), (-38, -4)]),
                   ('M31 -36 Q40 -31 35 -22 Q31 -14 36 -8', [(36, -32), (36, -23.5), (33.4, -15.5), (36, -8)])]:
        c += f'<path d="{d}" stroke="#2C2C2A" stroke-width="1" fill="none"/>'
        lampes += pts
    for i, (lx, ly) in enumerate(lampes):
        c += (f'<circle cx="{lx}" cy="{ly}" r="5" fill="{cou[i % 4]}" opacity=".35"/>'
              f'<circle class="bulb" cx="{lx}" cy="{ly}" r="2.4" fill="{cou[i % 4]}" style="animation-delay:{(i % 5) * .35:.2f}s"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def trophee(x, y, s=1, couleur_pull='#E8473F'):
    """Coupe dorée du concours de pulls, posée en (x, y) (dessous), environ 44 × 50 à s=1, avec un petit pull gravé."""
    c = ('<path d="M-14 -44 Q-24 -45 -21 -34 Q-19 -26 -9 -26 M14 -44 Q24 -45 21 -34 Q19 -26 9 -26" stroke="#D9A72E" stroke-width="3" fill="none"/>'
         '<path d="M-3 -20 L3 -20 L4 -8 L-4 -8 Z" fill="#D9A72E"/>'
         '<path d="M-15 -49 L15 -49 Q15 -17 0 -17 Q-15 -17 -15 -49 Z" fill="#F5C542" stroke="#B5862A" stroke-width="1"/>'
         '<rect x="-16.5" y="-51" width="33" height="4" rx="2" fill="#F7DC7A" stroke="#B5862A" stroke-width=".8"/>'
         '<path d="M-11 -44 Q-11 -31 -6 -25" stroke="#FFFFFF" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".7"/>'
         '<rect x="-11" y="-9" width="22" height="9" rx="1.5" fill="#6B4423"/>'
         f'<path d="M-3 -42 Q0 -39.6 3 -42 L9 -38.5 L7 -34.5 L4.8 -35.6 L4.8 -28 L-4.8 -28 L-4.8 -35.6 L-7 -34.5 L-9 -38.5 Z" fill="{couleur_pull}" stroke="#7A1F18" stroke-width=".5"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def cocarde(x, y, s=1, texte='1er', couleur='#E8473F'):
    """Cocarde de gagnant à épingler, centrée en (x, y), environ 18 × 26 à s=1."""
    import math
    c = f'<path d="M-4 5 L-7 17 L-3 14.5 L-.5 18 L1 6 Z M4 5 L7 17 L3 14.5 L.5 18 L-1 6 Z" fill="{couleur}" stroke="#7A1F18" stroke-width=".4"/>'
    c += ''.join(f'<circle cx="{7.2 * math.cos(i * math.pi / 5):.1f}" cy="{7.2 * math.sin(i * math.pi / 5):.1f}" r="2.5" fill="{couleur}"/>' for i in range(10))
    c += (f'<circle cx="0" cy="0" r="7.4" fill="#F5C542" stroke="#F7F5EF" stroke-width="1"/>'
          f'<text x="0" y="2.6" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="7.4" font-weight="900" fill="#2C2C2A">{texte}</text>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def confettis(n=40, graine=7, h=330):
    """Pluie de confettis, à dessiner derrière les personnages."""
    import random
    rnd = random.Random(graine)
    cou = ['#E8473F', '#F5C542', '#4FA3E0', '#5CC98A', '#D6409F']
    s = ''
    for i in range(n):
        x, y, a = rnd.uniform(6, 394), rnd.uniform(6, h), rnd.uniform(0, 180)
        s += f'<rect x="{x:.0f}" y="{y:.0f}" width="7" height="4" rx="1" fill="{cou[i % 5]}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'
    return s


# ------------------------------------------------------------ Journée « Cherche un sapin » (ajoutés le 2026-12-19)
def _etage_sapin(haut, bas, l, couleur, neige=True, trait='#1F4A14'):
    """Un étage de branches : pointe en (0, haut), base de largeur 2 × l en y=bas, neige au bout des branches."""
    h = bas - haut
    s = (f'<path d="M0 {haut} Q{l * .35:.1f} {haut + h * .6:.1f} {l} {bas} Q{l * .5:.1f} {bas + 3.5} 0 {bas + 1.5} Q{-l * .5:.1f} {bas + 3.5} {-l} {bas} '
         f'Q{-l * .35:.1f} {haut + h * .6:.1f} 0 {haut} Z" fill="{couleur}" stroke="{trait}" stroke-width="1" stroke-linejoin="round"/>')
    if neige:
        for k in (1, -1):
            s += (f'<path d="M{k * l} {bas} Q{k * l * .62:.1f} {bas - h * .22:.1f} {k * l * .42:.1f} {bas - h * .42:.1f} Q{k * l * .44:.1f} {bas - h * .14:.1f} {k * l * .62:.1f} {bas - h * .07:.1f} '
                  f'Q{k * l * .8:.1f} {bas + 1.5} {k * l} {bas} Z" fill="#FFFFFF"/>')
    return s


def grand_sapin(x, y, s=1, couleur='#2F6B1E', neige=True, trait='#1F4A14', tronc=True):
    """Grand sapin de la forêt à quatre étages, pied en (x, y), environ 64 × 106 à s=1."""
    c = '<rect x="-4" y="-8" width="8" height="8" fill="#633806"/>' if tronc else ''
    for haut, bas, l in [(-48, -6, 32), (-67, -28, 26), (-86, -50, 20), (-106, -72, 14)]:
        c += _etage_sapin(haut, bas, l, couleur, neige, trait)
    if neige:
        c += '<path d="M0 -106 L4.6 -92 Q2 -94.5 0 -92 Q-2 -94.5 -4.6 -92 Z" fill="#FFFFFF"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def foret_neige(devant=((20, 318, 1.25), (380, 316, 1.35))):
    """Forêt d'Ardenne sous la neige, pleine de sapins (sol : y≈320 à 400, pieds vers y=372).
    devant : sapins du premier rang, en (x, y, échelle)."""
    s = ('<rect width="400" height="400" fill="#D4E4F2"/>'
         '<path d="M0 236 C90 214 200 226 290 232 C340 236 375 228 400 226 L400 400 L0 400 Z" fill="#C3D3E0"/>')
    for x, y, e in [(12, 248, .9), (48, 244, 1.05), (88, 246, .85), (124, 242, 1.1), (164, 246, .9), (202, 244, 1.05), (240, 247, .9), (278, 244, 1.1), (318, 246, .9), (354, 243, 1.05), (392, 246, .9)]:
        s += grand_sapin(x, y, e, '#9DB7C9', False, '#8BA8BC')
    s += '<path d="M0 262 C110 246 240 256 400 244 L400 400 L0 400 Z" fill="#DCE7F0"/>'
    for x, y, e in [(62, 286, .95), (112, 280, .8), (156, 285, 1), (206, 280, .85), (252, 284, 1), (300, 279, .85), (342, 283, .95)]:
        s += grand_sapin(x, y, e, '#5E8F5A', True, '#4B7A4A')
    s += '<path d="M0 304 C120 292 250 300 400 288 L400 400 L0 400 Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="2"/>'
    for x, y, e in devant:
        s += f'<ellipse cx="{x}" cy="{y}" rx="{26 * e:.0f}" ry="4" fill="#C9D6E3"/>' + grand_sapin(x, y, e)
    return s


def costume_sapin(enfant=False):
    """Déguisement de sapin de papa (ou de fiston si enfant=True), dans son repère, à ajouter après lui :
    chapeau pointu à deux étages et branches du cou aux genoux ; le visage, les mains levées et les pieds dépassent."""
    if enfant:
        corps, col, chapeau, etoile = [(38, 69, 29)], (30.5, 53, 11, 25), [(-20, 7, 21), (-36, -8, 14)], -37
    else:
        corps, col, chapeau, etoile = [(44, 85, 41)], (34, 62, 14, 35), [(-30, 1, 25), (-48, -16, 16)], -49
    s = ''.join(_etage_sapin(h, b, l, '#2F6B1E') for h, b, l in corps)
    # étage du haut sans pointe, posé sur les épaules pour ne pas cacher le visage
    h, b, e, l = col
    s += (f'<path d="M{-e} {h} Q0 {h + 5} {e} {h} Q{e + 4} {h + (b - h) * .6:.1f} {l} {b} Q{l * .5:.1f} {b + 3.5} 0 {b + 1.5} Q{-l * .5:.1f} {b + 3.5} {-l} {b} '
          f'Q{-e - 4} {h + (b - h) * .6:.1f} {-e} {h} Z" fill="#2F6B1E" stroke="#1F4A14" stroke-width="1" stroke-linejoin="round"/>')
    for k in (1, -1):
        s += f'<path d="M{k * l} {b} Q{k * l * .78:.1f} {b - 5} {k * l * .66:.1f} {b - 10} Q{k * l * .6:.1f} {b - 3} {k * l * .7:.1f} {b - 1} Q{k * l * .86:.1f} {b + 1.5} {k * l} {b} Z" fill="#FFFFFF"/>'
    s += ''.join(_etage_sapin(h, b, l, '#2F6B1E') for h, b, l in chapeau)
    return s + (f'<path transform="translate(0,{etoile - 1})" d="M0 -6 l2.4 5 5.4 .4 -4.2 3.4 1.3 5.2 -4.9 -3 -4.9 3 1.3 -5.2 -4.2 -3.4 5.4 -.4 Z" fill="#F5C542" stroke="#B5862A" stroke-width=".7"/>')


def sanglier_sapin(s=.56):
    """Sanglier déguisé en sapin, dans son repère (tourné vers la gauche, pattes à y=1) : seuls son groin,
    son œil et ses pattes dépassent des branches. Hauteur totale ≈ 4 + 100 × s."""
    return sanglier() + grand_sapin(3.5, -1, s, tronc=False)


def ecran_tel(x, y, w, titre, valeur, couleur, vers):
    """Comme ecran(), avec une pointe vers le téléphone en (vx, vy)."""
    vx, vy = vers
    bx = min(max(vx, x + 18), x + w - 18)
    return (f'<path d="M{bx - 8} {y + 56} L{vx} {vy} L{bx + 8} {y + 56} Z" fill="#fff" stroke="{SOMBRE}" stroke-width="2" stroke-linejoin="round"/>'
            + ecran(x, y, w, titre, valeur, couleur)
            + f'<path d="M{bx - 6.5} {y + 55} L{bx + 6.5} {y + 55} L{bx + 5.5} {y + 60} L{bx - 5.5} {y + 60} Z" fill="#fff"/>')


# ------------------------------------------------------------ Dimanche de l'Avent (ajoutés le 2026-12-20)
def couronne_avent(x, y, s=1, allumees=4, fumee=False):
    """Couronne de l'Avent à quatre bougies rouges, posée en (x, y) (dessous), environ 96 × 74 à s=1 (flammes comprises).
    De gauche à droite, de la plus usée à la plus neuve. allumees : nombre de bougies allumées, en partant de la gauche.
    fumee=True : un filet de fumée au-dessus des bougies éteintes. Mèche de la 4e bougie vers (x + 33 × s, y - 53 × s)."""
    bougies = [(-33, -13, 15), (-11.5, -17, 21), (11.5, -17, 28), (33, -13, 36)]   # x, pied, hauteur
    c = ('<ellipse cx="0" cy="-1" rx="44" ry="3.5" fill="#000" opacity=".15"/>'
         '<ellipse cx="0" cy="-12" rx="40" ry="9" fill="none" stroke="#24541A" stroke-width="12"/>')
    for i, (bx, pied, h) in enumerate(bougies):
        haut = pied - h
        c += (f'<rect x="{bx - 5}" y="{haut}" width="10" height="{h + 6}" rx="1.5" fill="#D7372B"/>'
              f'<rect x="{bx - 3.4}" y="{haut + 2}" width="2" height="{h - 1}" rx="1" fill="#F08A7E" opacity=".8"/>'
              f'<ellipse cx="{bx}" cy="{haut + .6}" rx="5" ry="1.6" fill="#F08A7E"/>'
              f'<path d="M{bx} {haut} L{bx} {haut - 4}" stroke="#2C2C2A" stroke-width="1.2" stroke-linecap="round"/>')
        if i < allumees:
            c += (f'<circle class="bulb" cx="{bx}" cy="{haut - 8}" r="12" fill="#FAC775" fill-opacity=".45" style="animation-delay:{i * .4:.1f}s"/>'
                  f'<path d="M{bx} {haut - 16} Q{bx + 5.4} {haut - 7} {bx} {haut - 2} Q{bx - 5.4} {haut - 7} {bx} {haut - 16} Z" fill="#F59A2E"/>'
                  f'<path d="M{bx} {haut - 10.5} Q{bx + 2.6} {haut - 5.5} {bx} {haut - 2.6} Q{bx - 2.6} {haut - 5.5} {bx} {haut - 10.5} Z" fill="#FFF1B8"/>')
        elif fumee:
            c += (f'<path d="M{bx} {haut - 6} q-4 -5 0 -10 q4 -5 0 -10 q-3 -4 0 -8" stroke="#A3A6A8" stroke-width="2" fill="none" stroke-linecap="round" opacity=".85"/>')
    # branches de sapin devant, en touffes, puis boules et nœud
    import math
    for k in range(13):
        a = math.pi * (k / 12)
        px, py = -43 * math.cos(a), -12 + 9 * math.sin(a)
        vert = '#2F6B1E' if k % 2 else '#3B7D28'
        c += f'<path d="M{px - 8:.1f} {py + 3:.1f} L{px - 5:.1f} {py - 6:.1f} L{px - 1.5:.1f} {py - 1:.1f} L{px + 1.5:.1f} {py - 7:.1f} L{px + 4:.1f} {py - 1:.1f} L{px + 7.5:.1f} {py - 5:.1f} L{px + 8:.1f} {py + 4:.1f} Z" fill="{vert}"/>'
    c += ''.join(f'<circle cx="{bx}" cy="{by}" r="3.1" fill="{col}"/><circle cx="{bx - 1}" cy="{by - 1}" r=".9" fill="#fff" opacity=".7"/>'
                 for bx, by, col in [(-37, -7, '#F5C542'), (-20, -3.4, '#F7F5EF'), (20, -3.4, '#F7F5EF'), (37, -7, '#F5C542')])
    c += ('<path d="M0 -4 L-11 -10 L-11 1 Z M0 -4 L11 -10 L11 1 Z" fill="#D7372B" stroke="#8E1F17" stroke-width=".7" stroke-linejoin="round"/>'
          '<circle cx="0" cy="-4.4" r="2.8" fill="#B3261E"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def allumette(x0, y0, x1, y1):
    """Grande allumette allumée, tenue en (x0, y0), avec la flamme en (x1, y1)."""
    return (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#8A5A2B" stroke-width="4.2" stroke-linecap="round"/>'
            f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#E2C27E" stroke-width="2.6" stroke-linecap="round"/>'
            f'<circle class="bulb" cx="{x1}" cy="{y1 - 4}" r="12" fill="#FAC775" fill-opacity=".5"/>'
            f'<path d="M{x1} {y1 - 14} Q{x1 + 6} {y1 - 3} {x1} {y1 + 2} Q{x1 - 6} {y1 - 3} {x1} {y1 - 14} Z" fill="#F59A2E"/>'
            f'<path d="M{x1} {y1 - 8} Q{x1 + 3} {y1 - 2} {x1} {y1 + 1} Q{x1 - 3} {y1 - 2} {x1} {y1 - 8} Z" fill="#FFF1B8"/>')


def joues_gonflees(souffle=False):
    """Joues gonflées de fiston, dans son repère, à ajouter après fiston(bouche='plate').
    souffle=False : il a pris une grande inspiration ; souffle=True : il souffle, la bouche en rond."""
    c = (f'<ellipse cx="0" cy="22.3" rx="5.5" ry="2.8" fill="{PEAU}"/>'
         '<circle cx="-9" cy="21.5" r="4.6" fill="#F0998A" opacity=".75"/><circle cx="9" cy="21.5" r="4.6" fill="#F0998A" opacity=".75"/>')
    if souffle:
        return c + '<ellipse cx="0" cy="23" rx="2.6" ry="2.9" fill="#8A3A2A" stroke="#C97B68" stroke-width="1"/>'
    return c + '<path d="M-2.6 22.2 Q0 23.8 2.6 22.2" stroke="#8A4B2E" stroke-width="1.6" fill="none" stroke-linecap="round"/>'


def rafale(x0, y0, x1, y1, n=4, couleur='#7FB2DD'):
    """Traits de vent de (x0, y0) vers (x1, y1), qui s'écartent un peu, avec une petite boucle au bout."""
    s = ''
    for i in range(n):
        e = (i - (n - 1) / 2)
        ya, yb = y0 + e * 4, y1 + e * 17
        xb = x1 - abs(e) * 9
        s += (f'<path d="M{x0 + 4} {ya:.1f} Q{(x0 + xb) / 2:.1f} {(ya + yb) / 2 + 5:.1f} {xb:.1f} {yb:.1f} q9 -3 6 -9 q-5 -5 -8 1" '
              f'stroke="{couleur}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    return s


def gateau(x, y, s=1):
    """Gâteau à deux étages aux glands, posé en (x, y) (dessous), sur son plat, environ 76 × 72 à s=1."""
    def gland(gx, gy, e):
        return (f'<g transform="translate({gx},{gy}) scale({e})"><ellipse cx="0" cy="3" rx="6.5" ry="8.5" fill="#B5762A"/>'
                '<path d="M-8 -1 Q0 -11 8 -1 Z" fill="#633806"/><path d="M0 -6 L1.5 -11" stroke="#633806" stroke-width="2" stroke-linecap="round"/></g>')
    c = ('<ellipse cx="0" cy="-2" rx="38" ry="4" fill="#C9C6BD"/><ellipse cx="0" cy="-3.6" rx="38" ry="3.6" fill="#F7F5EF"/>'
         '<rect x="-30" y="-28" width="60" height="24" rx="4" fill="#8A4B2E"/><rect x="-30" y="-17" width="60" height="4" fill="#F3DDB8"/>'
         '<path d="M-30 -22 L-30 -26 Q-30 -30 -25 -30 L25 -30 Q30 -30 30 -26 L30 -22 Q25 -15 20 -22 Q15 -14 10 -22 Q5 -16 0 -22 Q-5 -14 -10 -22 Q-15 -16 -20 -22 Q-25 -15 -30 -22 Z" fill="#FFF6EA"/>'
         '<rect x="-19" y="-48" width="38" height="20" rx="4" fill="#8A4B2E"/>'
         '<path d="M-19 -43 L-19 -47 Q-19 -51 -14 -51 L14 -51 Q19 -51 19 -47 L19 -43 Q14 -36 9.5 -43 Q5 -37 0 -43 Q-5 -36 -9.5 -43 Q-14 -37 -19 -43 Z" fill="#F6B5C0"/>'
         + gland(0, -59, .95) + gland(-24.5, -33, .5) + gland(24.5, -33, .5)
         + ''.join(f'<circle cx="{dx}" cy="-9" r="1.8" fill="{col}"/>' for dx, col in [(-22, '#F5C542'), (-11, '#E8473F'), (0, '#5CC98A'), (11, '#4FA3E0'), (22, '#F5C542')]))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Saint-Thomas, dehors le soir (ajoutés le 2026-12-21)
def facade_nuit(x0, x1, toit=122, sol=346):
    """Mur en bardage de la maison, le soir, vu de l'extérieur, de x0 à x1, avec le bord du toit enneigé en y=toit."""
    return (f'<rect x="{x0}" y="{toit}" width="{x1 - x0}" height="{sol - toit}" fill="url(#cladN)"/>'
            f'<rect x="{x0}" y="{sol - 14}" width="{x1 - x0}" height="14" fill="#5F5E5A"/>'
            f'<rect x="{x0 - 12}" y="{toit - 8}" width="{x1 - x0 + 24}" height="12" fill="#2C2C2A"/>'
            f'<path d="M{x0 - 14} {toit - 6} Q{x0 - 12} {toit - 20} {x0 + 6} {toit - 20} L{x1 + 14} {toit - 20} L{x1 + 14} {toit - 6} Z" fill="#F7F5EF"/>')


def porte_fermee(x, y=190, w=82, sol=346, couleur='#3F5E4B'):
    """Porte d'entrée fermée vue de l'extérieur, coin haut gauche en (x, y), avec sa serrure connectée (voyant rouge)
    et une couronne de sapin. Poignée vers (x + w - 13, y + 88)."""
    import math
    cx, cy = x + w / 2, y + 40
    feuilles = ''.join(f'<circle cx="{cx + 15 * math.cos(k * math.pi / 6):.1f}" cy="{cy + 15 * math.sin(k * math.pi / 6):.1f}" r="5.4" fill="{"#2F6B1E" if k % 2 else "#4C8F38"}"/>' for k in range(12))
    boules = ''.join(f'<circle cx="{cx + 15 * math.cos(a):.1f}" cy="{cy + 15 * math.sin(a):.1f}" r="2.3" fill="#E8473F"/>' for a in (.4, 1.9, 3.5, 5.1))
    return (f'<rect x="{x - 7}" y="{y - 7}" width="{w + 14}" height="{sol - y + 7}" fill="#F7F5EF"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{sol - y}" fill="{couleur}"/>'
            f'<rect x="{x + 10}" y="{y + 84}" width="{w - 34}" height="{sol - y - 98}" rx="2" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="2"/>'
            + feuilles + boules +
            f'<rect x="{x + w - 18}" y="{y + 70}" width="11" height="30" rx="3" fill="#2C2C2A"/><circle cx="{x + w - 12.5}" cy="{y + 76}" r="2.2" fill="#FF5A4F"/>'
            f'<path d="M{x + w - 12.5} {y + 90} L{x + w - 27} {y + 90}" stroke="#D3D1C7" stroke-width="4.5" stroke-linecap="round"/>'
            f'<rect x="{x - 10}" y="{sol - 4}" width="{w + 20}" height="8" rx="2" fill="#888780"/>')


def fenetre_soir(x, y, w, h, contenu='', croisillon=False):
    """Fenêtre éclairée vue de l'extérieur, vitrage de w × h, coin haut gauche en (x, y), appui enneigé.
    contenu : dessin derrière la vitre (il est coupé au bord du vitrage)."""
    ident = f'vitre{int(x)}-{int(y)}'
    s = (f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
         f'<rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 28}" rx="10" fill="#FAC775" opacity=".22"/>'
         f'<rect x="{x - 7}" y="{y - 7}" width="{w + 14}" height="{h + 14}" rx="3" fill="#F7F5EF"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBE3AE"/>'
         f'<g clip-path="url(#{ident})">{contenu}</g>')
    if croisillon:
        s += f'<path d="M{x + w / 2} {y} L{x + w / 2} {y + h}" stroke="#F7F5EF" stroke-width="4"/>'
    return s + (f'<rect x="{x - 12}" y="{y + h + 5}" width="{w + 24}" height="6" rx="2" fill="#B4B2A9"/>'
                f'<path d="M{x - 12} {y + h + 6} Q{x - 10} {y + h - 1} {x + w * .3} {y + h + 1} Q{x + w * .7} {y + h - 3} {x + w + 12} {y + h + 6} Z" fill="#FFFFFF"/>')


def gaufre(x, y, s=1):
    """Gaufre au sucre centrée en (x, y), environ 34 × 26 à s=1."""
    c = '<rect x="-17" y="-13" width="34" height="26" rx="5" fill="#D9963A" stroke="#8A5A2B" stroke-width="1.5"/>'
    c += ''.join(f'<rect x="{-13.5 + 7 * i}" y="{-10 + 7 * j}" width="5.2" height="5.2" rx="1" fill="#A9691F"/>' for i in range(4) for j in range(3))
    c += ''.join(f'<circle cx="{a}" cy="{b}" r="1" fill="#fff"/>' for a, b in [(-9, -6), (-2, 1), (5, -5), (11, 3), (-12, 7), (3, 9), (12, -9)])
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def gland(x, y, s=1):
    """Gland centré en (x, y), environ 16 × 22 à s=1."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="3" rx="6.5" ry="8.5" fill="#B5762A"/>'
            '<path d="M-8 -1 Q0 -11 8 -1 Z" fill="#633806"/><path d="M0 -6 L1.5 -11" stroke="#633806" stroke-width="2" stroke-linecap="round"/></g>')


def affiche(x, y, w, h, texte, taille=16, dessin='', angle=0):
    """Feuille écrite au feutre, coin haut gauche en (x, y) : texte en haut, dessin (SVG déjà placé) dessous."""
    police = "'Comic Sans MS','Chalkboard SE','Segoe Print',cursive"
    return (f'<g transform="rotate({angle} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1.4"/>'
            f'<text x="{x + w / 2}" y="{y + taille + 4}" text-anchor="middle" font-family="{police}" font-size="{taille}" font-weight="700" fill="#C0392B">{texte}</text>{dessin}</g>')


def buche(x, y, r=9, l=0):
    """Une bûche : le bout rond en (x, y), et le rondin qui part vers la droite sur une longueur l."""
    return ((f'<rect x="{x}" y="{y - r}" width="{l}" height="{2 * r}" rx="{r * .6:.1f}" fill="#6B4423"/>' if l else '')
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E2B878" stroke="#6B4423" stroke-width="{r * .24:.1f}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .5:.1f}" fill="none" stroke="#B5762A" stroke-width="{r * .13:.1f}"/>')


def tas_buches(x, y, s=1):
    """Petit tas de trois bûches posé en (x, y) (dessous), environ 60 × 34 à s=1."""
    return f'<g transform="translate({x},{y}) scale({s})">{buche(-20, -9, 9, 40)}{buche(-2, -9, 9, 34)}{buche(-11, -24, 9, 38)}</g>'


def brassee_buches():
    """Brassée de bûches portée par papa (bras_d='bas', bras_g='bas'), dans son repère, à ajouter après lui."""
    return (buche(-29, 62, 6.5, 62) + buche(-24, 50.5, 6.5, 52)
            + f'<circle cx="-28" cy="69" r="4.8" fill="{PEAU}"/><circle cx="28" cy="69" r="4.8" fill="{PEAU}"/>')


def marcassin(rit=False):
    """Tête et épaules d'un marcassin rayé vu de face, centré en (0, 0), environ 30 × 40."""
    c = ('<path d="M-14 30 Q-15 8 0 8 Q15 8 14 30 Z" fill="#8C6239"/>'
         '<path d="M-9 12 L-10 30 M-3.4 10 L-3.8 30 M3.4 10 L3.8 30 M9 12 L10 30" stroke="#E2C27E" stroke-width="2.2"/>'
         '<path d="M-11 -7 L-14.5 -17 L-4 -11.5 Z M11 -7 L14.5 -17 L4 -11.5 Z" fill="#6B4423"/>'
         '<ellipse cx="0" cy="0" rx="13" ry="12.5" fill="#A07444"/>'
         '<path d="M-3.6 -12 L-2.8 -5 M3.6 -12 L2.8 -5 M0 -12.4 L0 -6" stroke="#E2C27E" stroke-width="1.7" stroke-linecap="round"/>'
         '<ellipse cx="0" cy="4" rx="6" ry="4.4" fill="#D9A78A"/><circle cx="-2" cy="4" r="1.1" fill="#6B4423"/><circle cx="2" cy="4" r="1.1" fill="#6B4423"/>')
    if rit:
        c += ('<path d="M-8 -1.5 Q-6 -4.4 -4 -1.5 M4 -1.5 Q6 -4.4 8 -1.5" stroke="#2C2C2A" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
              '<path d="M-4 9 Q0 14.5 4 9 Z" fill="#8A3A2A"/>')
    else:
        c += '<circle cx="-6" cy="-2.4" r="1.7" fill="#2C2C2A"/><circle cx="6" cy="-2.4" r="1.7" fill="#2C2C2A"/><path d="M-3 9.6 Q0 11.4 3 9.6" stroke="#6B4423" stroke-width="1.1" fill="none"/>'
    return c


def ecole_foret(x, y, affichette=''):
    """L'école des marcassins : cabane en rondins, pied au centre en (x, y), environ 128 × 170, avec trois élèves
    hilares à la fenêtre (vitrage de x - 46 à x + 46, de y - 92 à y - 46). affichette : dessin collé sous la fenêtre."""
    s = ''.join(f'<rect x="{x - 58}" y="{y - 104 + 13 * i}" width="116" height="13" rx="6" fill="{"#7A5230" if i % 2 else "#6B4423"}" stroke="#4A2E16" stroke-width="1"/>' for i in range(8))
    s += (f'<path d="M{x - 58} {y - 103} L{x} {y - 146} L{x + 58} {y - 103} Z" fill="#7A5230" stroke="#4A2E16" stroke-width="1"/>'
          f'<path d="M{x - 70} {y - 96} L{x} {y - 149} L{x + 70} {y - 96}" stroke="#4A2E16" stroke-width="8" fill="none" stroke-linejoin="round"/>'
          f'<path d="M{x - 71} {y - 101} L{x} {y - 155} L{x + 71} {y - 101}" stroke="#F7F5EF" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
          f'<rect x="{x - 29}" y="{y - 126}" width="58" height="20" rx="3" fill="#F3DDB8" stroke="#4A2E16" stroke-width="1.5"/>'
          f'<text x="{x}" y="{y - 111}" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="13.5" font-weight="800" fill="#3A2412">ÉCOLE</text>')
    eleves = g(marcassin(True), x - 30, y - 66, 1.05) + g(marcassin(True), x + 30, y - 66, 1.05) + g(marcassin(True), x, y - 70, 1.1)
    return s + fenetre_soir(x - 46, y - 92, 92, 46, eleves) + affichette


def sanglier_maitre():
    """Tenue de maître d'école du sanglier, dans son repère (tourné vers la gauche), à ajouter après lui :
    lunettes rondes, nœud papillon et crayon rouge derrière l'oreille."""
    return ('<path d="M-14.4 -15 L-8.5 -18" stroke="#F5C542" stroke-width="1.1" stroke-linecap="round"/>'
            '<circle cx="-18.4" cy="-13.6" r="4" fill="#FFFFFF" fill-opacity=".25" stroke="#F5C542" stroke-width="1.2"/>'
            '<path d="M-22.2 -14.4 L-24.4 -13" stroke="#F5C542" stroke-width="1.1" stroke-linecap="round"/>'
            '<path d="M-5.5 -21.5 L-15.5 -25" stroke="#E8473F" stroke-width="1.7" stroke-linecap="round"/><path d="M-15.5 -25 L-17.6 -25.7" stroke="#F3DDB8" stroke-width="1.3" stroke-linecap="round"/>'
            '<path d="M-10 -4.6 L-14.6 -7.4 L-14.6 -1.8 Z M-10 -4.6 L-5.4 -7.4 L-5.4 -1.8 Z" fill="#E8473F" stroke="#8E1F17" stroke-width=".5" stroke-linejoin="round"/><circle cx="-10" cy="-4.6" r="1.4" fill="#B3261E"/>')


def cartable(x, y, s=1, couleur='#A0522D'):
    """Cartable d'école posé en (x, y) (dessous), environ 44 × 38 à s=1."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-7 -30 Q0 -38 7 -30" stroke="#5A2D14" stroke-width="3" fill="none"/>'
            f'<rect x="-22" y="-30" width="44" height="30" rx="4" fill="{couleur}" stroke="#5A2D14" stroke-width="1.4"/>'
            '<path d="M-22 -26 Q-22 -30 -18 -30 L18 -30 Q22 -30 22 -26 L22 -15 L-22 -15 Z" fill="#8A4320" stroke="#5A2D14" stroke-width="1.2"/>'
            '<rect x="-14" y="-18" width="5" height="8" rx="1" fill="#F5C542"/><rect x="9" y="-18" width="5" height="8" rx="1" fill="#F5C542"/></g>')


# ------------------------------------------------------------ Journée de l'échange de biscuits (ajoutés le 2026-12-22)
PATE, PATE_BORD, CHOCO = '#E0A456', '#A9691F', '#5A3317'


def _croque(ident, morsures, contenu):
    """Retire des morceaux ronds (x, y, r) à un biscuit, dans son repère : la trace d'un coup de dent."""
    trous = ''.join(f'<circle cx="{mx}" cy="{my}" r="{r}" fill="#000"/>' for mx, my, r in morsures)
    return (f'<defs><mask id="{ident}" maskUnits="userSpaceOnUse" x="-60" y="-60" width="120" height="120">'
            f'<rect x="-60" y="-60" width="120" height="120" fill="#fff"/>{trous}</mask></defs>'
            f'<g mask="url(#{ident})">{contenu}</g>')


def biscuit_papa(x, y, s=1, croque=False):
    """Biscuit en forme de tête de papa, centré en (x, y), environ 26 × 26 à s=1 : cheveux et barbe en chocolat,
    yeux et sourire en glaçage. croque=True : un coup de dent en haut à droite, et quelques miettes."""
    c = (f'<circle cx="0" cy="0" r="12.5" fill="{PATE}" stroke="{PATE_BORD}" stroke-width="1.3"/>'
         f'<path d="M-11.6 -2.5 C-12.2 -10.5 -6 -12.6 0 -12.6 C6 -12.6 12.2 -10.5 11.6 -2.5 C8.5 -6.4 4.5 -7.4 0 -7.4 C-4.5 -7.4 -8.5 -6.4 -11.6 -2.5 Z" fill="{CHOCO}"/>'
         f'<path d="M-11.8 1.6 C-11.4 8.6 -6 12.2 0 12.2 C6 12.2 11.4 8.6 11.8 1.6 C9 6.2 5 8 0 8 C-5 8 -9 6.2 -11.8 1.6 Z" fill="{CHOCO}"/>'
         '<circle cx="-4.4" cy="-1.6" r="1.9" fill="#FFFFFF"/><circle cx="4.4" cy="-1.6" r="1.9" fill="#FFFFFF"/>'
         f'<circle cx="-4.4" cy="-1.4" r=".9" fill="{CHOCO}"/><circle cx="4.4" cy="-1.4" r=".9" fill="{CHOCO}"/>'
         '<path d="M-3.6 3.4 Q0 6.4 3.6 3.4" stroke="#FFFFFF" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
         '<circle cx="-8" cy="2.4" r="1.4" fill="#F0998A" opacity=".8"/><circle cx="8" cy="2.4" r="1.4" fill="#F0998A" opacity=".8"/>')
    if croque:
        c = _croque(f'crp{int(x)}-{int(y)}', [(10, -9, 5), (13.5, -3, 4.2), (5.5, -12.5, 4)], c)
        c += f'<circle cx="15.5" cy="-11" r="1.1" fill="{PATE}"/><circle cx="18" cy="-5" r=".9" fill="{PATE}"/><circle cx="14" cy="-15" r=".8" fill="{CHOCO}"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def biscuit_sanglier(x, y, s=1, croque=False, sx=None):
    """Biscuit découpé en forme de sanglier (tourné vers la gauche), centré en (x, y), environ 40 × 23 à s=1,
    avec œil en pépite et rayure de glaçage. sx=-s : tourné vers la droite. croque=True : il lui manque l'arrière."""
    sx = s if sx is None else sx
    k = .8
    silhouette = (f'<g transform="translate(-5,-12.5) scale(1.09) translate(5,12.5)">{sanglier(couleur=PATE_BORD)}</g>'
                  + sanglier(couleur=PATE)
                  + '<path d="M-7 -15.5 l2.2 -2 2.2 2 2.2 -2 2.2 2 2.2 -2 2.2 2 2.2 -2 2.2 2" stroke="#FFFFFF" stroke-width="1.3" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                  '<circle cx="-2" cy="-8.5" r="1" fill="#FFFFFF"/><circle cx="5" cy="-7.5" r="1" fill="#FFFFFF"/><circle cx="11" cy="-10" r="1" fill="#FFFFFF"/>')
    if croque:
        silhouette = _croque(f'crs{int(x)}-{int(y)}', [(15, -16, 6), (19, -9, 5.5), (12, -4, 4.5)], silhouette)
    return f'<g transform="translate({x},{y}) scale({sx * k},{s * k}) translate(5,12.5)">{silhouette}</g>'


def assiette_biscuits(x, y, s=1, forme='sanglier', croque=0, vapeur=False):
    """Assiette de biscuits posée en (x, y) (dessous), environ 84 × 40 à s=1. forme : 'sanglier' (4 biscuits)
    ou 'papa' (5 biscuits). croque : nombre de biscuits du rang de devant déjà entamés, en partant de la droite. vapeur=True : tout chauds."""
    c = (f'<ellipse cx="0" cy="-1" rx="42" ry="5" fill="#000" opacity=".12"/>'
         '<ellipse cx="0" cy="-4" rx="41" ry="6" fill="#F7F5EF" stroke="#C9C6BD" stroke-width="1.5"/>'
         '<ellipse cx="0" cy="-5" rx="28" ry="3.2" fill="none" stroke="#E2DED3" stroke-width="1.2"/>')
    if forme == 'papa':
        dos, devant = [(-22, -21), (0, -24), (22, -21)], [(-11, -11), (11, -11)]
        dessin = lambda bx, by, cr: biscuit_papa(bx, by, 1, cr)
    else:
        dos, devant = [(-14, -23), (17, -24)], [(-18, -11.5), (16, -11)]
        dessin = lambda bx, by, cr: biscuit_sanglier(bx, by, 1, cr)
    c += ''.join(dessin(bx, by, False) for bx, by in dos)
    c += ''.join(dessin(bx, by, i >= len(devant) - croque) for i, (bx, by) in enumerate(devant))
    if vapeur:
        c += ''.join(f'<path d="M{vx} -36 q-4 -5 0 -10 q4 -5 0 -10" stroke="#B4B2A9" stroke-width="1.6" fill="none" stroke-linecap="round"/>' for vx in (-18, 0, 18))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def miettes(x, y, s=1):
    """Quelques miettes de biscuit qui volent autour de (x, y)."""
    pts = [(-8, -4, 1.6), (6, -7, 1.3), (10, 3, 1.5), (-4, 6, 1.1), (-12, 4, 1), (2, -12, 1)]
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{PATE}" stroke="{PATE_BORD}" stroke-width=".4"/>' for a, b, r in pts) + '</g>'


# ------------------------------------------------------------ Nuit des radis et caméra de la terrasse (ajoutés le 2026-12-23)
RADIS, RADIS_CLAIR, CHAIR_RADIS, FANE = '#D9365A', '#F07A92', '#F7EDEA', '#5C9A2E'


def radis(x, y, s=1, angle=0):
    """Un radis rond centré en (x, y), avec sa petite racine blanche en bas et ses fanes en haut, environ 14 × 30 à s=1."""
    c = (f'<path d="M-1 -6 C-6 -14 -9 -19 -7 -23 C-3 -20 -1 -13 0 -6 Z M1 -6 C4 -15 8 -19 11 -19 C10 -13 5 -9 1 -5 Z" fill="{FANE}"/>'
         f'<path d="M0 5 Q1 9 -.5 12" stroke="{CHAIR_RADIS}" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="0" cy="0" rx="7" ry="6.5" fill="{RADIS}"/>'
         f'<path d="M-4.5 4 Q0 7.5 4.5 4 Q2 7 0 7 Q-2 7 -4.5 4 Z" fill="{CHAIR_RADIS}"/>'
         f'<ellipse cx="-2.6" cy="-2.6" rx="2.2" ry="1.3" fill="{RADIS_CLAIR}" opacity=".8"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def bol_radis(x, y, s=1, couleur='#4FA3E0'):
    """Bol rempli de radis, posé en (x, y) (dessous), environ 72 × 58 à s=1 (fanes comprises)."""
    c = ''.join(radis(rx, ry, 1, a) for rx, ry, a in [(-20, -24, -18), (19, -25, 16), (-7, -29, -6), (8, -28, 8), (0, -22, 0)])
    c += (f'<ellipse cx="0" cy="-21" rx="35" ry="5" fill="#2C6FA8"/>'
          f'<path d="M-35 -21 Q-33 0 0 0 Q33 0 35 -21 Q20 -15 0 -15 Q-20 -15 -35 -21 Z" fill="{couleur}"/>'
          '<path d="M-27 -12 Q-14 -6 0 -6" stroke="#fff" stroke-width="2" fill="none" opacity=".45" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def radis_sanglier(x, y, s=1, sx=None):
    """Radis sculpté en forme de sanglier, tourné vers la gauche, pattes posées en (x, y), environ 44 × 42 à s=1 :
    groin et défenses taillés dans la chair blanche, œil en grain de poivre, fanes en guise de crinière,
    petite racine en queue en tire-bouchon. sx=-s : tourné vers la droite."""
    sx = s if sx is None else sx
    c = (f'<path d="M3 -23 C1 -32 5 -40 9 -42 C11 -35 8 -28 6 -22 Z" fill="{FANE}"/>'
         f'<path d="M7 -22 C9 -30 15 -35 21 -34 C19 -28 14 -24 10 -20 Z" fill="#4E8A25"/>'
         f'<path d="M0 -23 C-4 -30 -3 -36 0 -39 C3 -34 3 -28 2.5 -23 Z" fill="#6DAA3A"/>'
         f'<path d="M15 -14 q6 -1 5.5 4 q-.6 3.4 -4 1.4" stroke="{CHAIR_RADIS}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
         + ''.join(f'<rect x="{px}" y="-7" width="3.2" height="7" rx="1" fill="{CHAIR_RADIS}" stroke="#E2C9C4" stroke-width=".5"/>' for px in (-10, -4, 3, 9))
         + f'<ellipse cx="1" cy="-14" rx="15" ry="10" fill="{RADIS}"/>'
         f'<ellipse cx="-2" cy="-19.5" rx="7" ry="2.8" fill="{RADIS_CLAIR}" opacity=".7"/>'
         f'<path d="M-6 -22.5 L-3 -30 L0 -22.5 Z" fill="{RADIS}"/><path d="M-4.6 -23.4 L-3 -27.6 L-1.4 -23.4 Z" fill="{CHAIR_RADIS}"/>'
         f'<ellipse cx="-15.5" cy="-11" rx="5" ry="4.4" fill="{CHAIR_RADIS}" stroke="#C22E4F" stroke-width=".7"/>'
         '<circle cx="-17.3" cy="-11" r=".9" fill="#B07080"/><circle cx="-14.3" cy="-11" r=".9" fill="#B07080"/>'
         '<path d="M-12 -7.4 Q-13.5 -4.6 -16.6 -4.4" stroke="#FFFFFF" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
         '<circle cx="-8.5" cy="-17" r="1.6" fill="#2C2C2A"/><circle cx="-8.9" cy="-17.5" r=".5" fill="#fff"/>')
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{c}</g>'


def table_jardin(x, y=300, sol=372, w=72):
    """Table de jardin ronde en métal, couverte de neige : plateau centré en x, dessus en y (la neige monte à y - 4)."""
    return (f'<path d="M{x - 5} {y + 6} L{x - w * .3:.1f} {sol} M{x + 5} {y + 6} L{x + w * .3:.1f} {sol}" stroke="#2F4A3A" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="{x - 3}" y="{y + 4}" width="6" height="{(sol - y) * .55:.1f}" fill="#2F4A3A"/>'
            f'<ellipse cx="{x}" cy="{y + 4}" rx="{w / 2}" ry="5" fill="#2F4A3A"/>'
            f'<ellipse cx="{x}" cy="{y + 1}" rx="{w / 2}" ry="5" fill="#3F5E4B"/>'
            f'<path d="M{x - w / 2 - 1} {y + 1} Q{x - w / 2} {y - 5} {x - w * .2:.1f} {y - 4} Q{x} {y - 6} {x + w * .25:.1f} {y - 4} Q{x + w / 2} {y - 5} {x + w / 2 + 1} {y + 1} '
            f'Q{x + w * .3:.1f} {y + 4} {x + w * .1:.1f} {y + 2.5} Q{x - w * .15:.1f} {y + 5} {x - w / 2 - 1} {y + 1} Z" fill="#FFFFFF"/>')


def camera_murale(x, y, s=1, miroir=False):
    """Caméra de surveillance fixée au mur en (x, y), objectif tourné vers le bas à droite (à gauche si miroir=True),
    environ 30 × 22 à s=1, voyant rouge allumé."""
    c = ('<rect x="-4" y="-7" width="8" height="14" rx="2" fill="#D3D1C7" stroke="#888780" stroke-width=".8"/>'
         '<path d="M0 0 L8 5" stroke="#888780" stroke-width="3" stroke-linecap="round"/>'
         '<g transform="translate(15,9) rotate(28)">'
         '<rect x="-10" y="-5.5" width="22" height="11" rx="4" fill="#F7F5EF" stroke="#888780" stroke-width="1"/>'
         '<path d="M-11 -6.5 L14 -6.5 L14 -3.6 L-11 -3.6 Z" fill="#B4B2A9"/>'
         '<circle cx="12" cy="0" r="4" fill="#2C2C2A"/><circle cx="12" cy="0" r="2.1" fill="#85B7EB"/>'
         '<circle cx="-5" cy="1.5" r="1.4" class="bulb" fill="#FF5A4F"/></g>')
    return f'<g transform="translate({x},{y}) scale({-s if miroir else s},{s})">{c}</g>'


def notif_camera(x, y, w, texte, vers, couleur='#E8473F', titre='Caméra terrasse'):
    """Notification de la caméra sur le téléphone : carte de w × 58, coin haut gauche en (x, y), avec une pointe vers (vx, vy)."""
    vx, vy = vers
    bx = min(max(vx, x + 22), x + w - 22)
    return (f'<path d="M{bx - 8} {y + 56} L{vx} {vy} L{bx + 8} {y + 56} Z" fill="#fff" stroke="{SOMBRE}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="12" fill="#fff" stroke="{SOMBRE}" stroke-width="2"/>'
            f'<path d="M{bx - 6.5} {y + 55} L{bx + 6.5} {y + 55} L{bx + 5.5} {y + 60} L{bx - 5.5} {y + 60} Z" fill="#fff"/>'
            f'<rect x="{x + 12}" y="{y + 21}" width="22" height="16" rx="3" fill="{SOMBRE}"/><circle cx="{x + 23}" cy="{y + 29}" r="4.2" fill="#85B7EB"/>'
            f'<rect x="{x + 17}" y="{y + 17}" width="8" height="5" rx="1.5" fill="{SOMBRE}"/>'
            f'<text x="{x + 44}" y="{y + 23}" font-family="{POLICE_BULLE}" font-size="13" font-weight="700" fill="#5F5E5A">{titre}</text>'
            f'<text x="{x + 44}" y="{y + 44}" font-family="{POLICE_BULLE}" font-size="15" font-weight="900" fill="{couleur}">{texte}</text>')


def detection(x, y, w, h, texte, couleur='#F5C542'):
    """Cadre de détection de la caméra (tirets), coin haut gauche en (x, y), avec son étiquette posée dessus à gauche."""
    lw = len(texte) * 7.6 + 14
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{couleur}" stroke-width="2.6" stroke-dasharray="9 5"/>'
            f'<rect x="{x - 1.3}" y="{y - 20}" width="{lw:.0f}" height="20" fill="{couleur}"/>'
            f'<text x="{x + 6}" y="{y - 5.5}" font-family="Consolas,\'DejaVu Sans Mono\',monospace" font-size="13" font-weight="700" fill="{SOMBRE}">{texte}</text>')


def ecran_camera(haut_g, haut_d='REC', bas=''):
    """Habillage de l'image vue par une caméra, à dessiner par-dessus tout le reste : teinte de vision de nuit, bords sombres,
    coins de visée, texte en haut à gauche, voyant d'enregistrement clignotant en haut à droite, bandeau en bas (si bas est donné)."""
    mono = "Consolas,'DejaVu Sans Mono',monospace"
    coins = ''.join(f'<path d="{d}" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".85"/>' for d in
                    ('M22 52 L22 22 L52 22', 'M348 22 L378 22 L378 52', 'M22 348 L22 378 L52 378', 'M348 378 L378 378 L378 348'))
    s = ('<rect width="400" height="400" fill="#9FE6B4" opacity=".13"/>'
         '<rect x="0" y="0" width="400" height="400" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="22"/>'
         + ''.join(f'<path d="M0 {y} L400 {y}" stroke="#FFFFFF" stroke-opacity=".05" stroke-width="2"/>' for y in range(6, 400, 8))
         + coins
         + f'<text x="34" y="43" font-family="{mono}" font-size="13" font-weight="700" fill="#FFFFFF">{haut_g}</text>'
         + f'<circle class="bulb" cx="{356 - len(haut_d) * 7.8:.1f}" cy="38.5" r="5" fill="#FF5A4F"/>'
         + f'<text x="366" y="43" text-anchor="end" font-family="{mono}" font-size="13" font-weight="700" fill="#FF5A4F">{haut_d}</text>')
    if bas:
        s += (f'<rect x="60" y="352" width="280" height="28" rx="4" fill="#000" opacity=".6"/>'
              f'<text x="200" y="372" text-anchor="middle" font-family="{mono}" font-size="16" font-weight="700" fill="#F5C542">{bas}</text>')
    return s


# ------------------------------------------------------------ Veille de Noël, sur le toit (ajoutés le 2026-12-24)
def pleine_lune(x, y, r=50):
    """Grosse pleine lune centrée en (x, y), de rayon r, avec son halo et quelques taches."""
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.4:.1f}" fill="#FAC775" opacity=".1"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * 1.17:.1f}" fill="#FAC775" opacity=".16"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FCE3A8"/>'
            f'<circle cx="{x - r * .32:.1f}" cy="{y - r * .28:.1f}" r="{r * .16:.1f}" fill="#F2D08E"/>'
            f'<circle cx="{x + r * .36:.1f}" cy="{y + r * .08:.1f}" r="{r * .11:.1f}" fill="#F2D08E"/>'
            f'<circle cx="{x - r * .06:.1f}" cy="{y + r * .44:.1f}" r="{r * .13:.1f}" fill="#F2D08E"/>')


def panneau_solaire(x, y, w=84, h=64, neige=0.0):
    """Panneau solaire incliné sur son support, posé sur un toit plat : bas du cadre de x à x + w en y,
    haut du cadre (un peu plus étroit, en perspective) en y - h. neige : part du panneau encore sous la neige,
    de 0 (propre) à 1 (tout blanc), la neige restant du côté gauche."""
    tl, tr = x + .08 * w, x + .92 * w
    s = (f'<rect x="{x + 7}" y="{y - 2}" width="6" height="8" fill="#5F5E5A"/><rect x="{x + w - 13}" y="{y - 2}" width="6" height="8" fill="#5F5E5A"/>'
         f'<path d="M{x} {y} L{tl:.1f} {y - h} L{tr:.1f} {y - h} L{x + w} {y} Z" fill="#1B3A5C"/>')
    lignes = ''.join(f'M{x + w * i / 4:.1f} {y} L{tl + (tr - tl) * i / 4:.1f} {y - h} ' for i in range(1, 4))
    lignes += ''.join(f'M{x + (tl - x) * j / 3:.1f} {y - h * j / 3:.1f} L{x + w + (tr - x - w) * j / 3:.1f} {y - h * j / 3:.1f} ' for j in range(1, 3))
    s += f'<path d="{lignes}" stroke="#5B86B0" stroke-width="1.2"/>'
    s += (f'<path d="M{x + w * .52:.1f} {y} L{tl + (tr - tl) * .7:.1f} {y - h} L{tl + (tr - tl) * .84:.1f} {y - h} L{x + w * .7:.1f} {y} Z" fill="#FFFFFF" opacity=".13"/>'
          f'<path d="M{x} {y} L{tl:.1f} {y - h} L{tr:.1f} {y - h} L{x + w} {y} Z" fill="none" stroke="#B4B2A9" stroke-width="2.5" stroke-linejoin="round"/>')
    if neige > 0:
        xb = x - 3 + (w + 6) * neige
        xt = tl - 3 + (tr - tl + 6) * neige
        mx, my = (xb + xt) / 2, y - h / 2
        s += (f'<path d="M{x - 3} {y + 2} L{tl - 3:.1f} {y - h - 2} Q{(tl + xt) / 2:.1f} {y - h - 9} {xt:.1f} {y - h - 2} '
              f'Q{mx + 7:.1f} {y - h * .76:.1f} {mx:.1f} {my:.1f} Q{mx - 6:.1f} {y - h * .26:.1f} {xb:.1f} {y + 2} Z" fill="#F7F5EF"/>')
    return s


def tuyau_poele(x, y, h=110, fumee=True):
    """Tuyau du poêle qui sort du toit : pied en (x, y), 12 de large, chapeau enneigé en y - h, avec sa fumée."""
    s = (f'<rect x="{x - 6}" y="{y - h}" width="12" height="{h}" fill="#B4B2A9"/>'
         f'<rect x="{x - 6}" y="{y - h}" width="4" height="{h}" fill="#D3D1C7"/>'
         + ''.join(f'<rect x="{x - 7}" y="{y - h + h * k:.1f}" width="14" height="3" fill="#888780"/>' for k in (.3, .65))
         + f'<path d="M{x - 12} {y - h - 3} L{x + 12} {y - h - 3} L{x} {y - h - 12} Z" fill="#888780"/>'
         f'<path d="M{x - 9} {y - h - 5} Q{x} {y - h - 13} {x + 9} {y - h - 5} Z" fill="#F7F5EF"/>'
         f'<ellipse cx="{x}" cy="{y}" rx="15" ry="4" fill="#F7F5EF"/>')
    if fumee:
        s += ''.join(f'<circle cx="{x + dx}" cy="{y - h - dy}" r="{r}" fill="#B4B2A9" opacity="{o}"/>'
                     for dx, dy, r, o in [(3, 20, 6, .55), (10, 34, 8, .45), (5, 52, 10, .35), (14, 74, 12, .25)])
    return s


def toit_nuit(lune=(330, 82)):
    """Le toit plat de la maison, la nuit, sous la neige : ciel étoilé, collines et sapins au loin, toit enneigé
    de y=300 au bord avant (y=384), avec la gouttière et la guirlande. Pieds vers y=372. lune=(x, y) ou None."""
    s = '<rect width="400" height="400" fill="#042C53"/>' + etoiles(46, 11, 260)
    if lune:
        s += pleine_lune(lune[0], lune[1], 26)
    s += ('<path d="M0 270 C90 248 200 260 290 266 C340 270 375 258 400 256 L400 400 L0 400 Z" fill="#185FA5"/>'
          + pin_neige(34, 268, .75, '#0C447C') + pin_neige(60, 263, .65, '#0C447C') + pin_neige(352, 262, .7, '#0C447C') + pin_neige(378, 259, .6, '#0C447C')
          + '<rect x="0" y="300" width="400" height="86" fill="#C9D6E3"/>'
          '<path d="M0 300 L400 300 L400 305 Q200 310 0 305 Z" fill="#E8EEF4"/>'
          + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="3" fill="#E8EEF4" opacity=".7"/>' for x, y, r in [(60, 352, 30), (200, 368, 40), (330, 342, 26), (120, 336, 18)])
          + '<rect x="0" y="384" width="400" height="16" fill="#2C2C2A"/>'
          '<path d="M0 381 Q100 389 200 383 Q300 389 400 381 L400 386 L0 386 Z" fill="#F7F5EF"/>'
          + guirlande(380))
    return s


def balai(pose='cote'):
    """Balai à neige de papa, dans son repère, à ajouter après lui (il redessine la main par-dessus le manche).
    pose='cote' (avec bras_d='cote') : balai debout à côté de lui, brosse au sol ;
    pose='pointe' (avec bras_d='pointe') : balai tendu à l'horizontale, brosse verticale vers (84, 38.5)."""
    if pose == 'pointe':
        x0, y0, x1, y1, main = 30, 30.8, 84, 38.5, (46, 33)
        brosse = ('<rect x="82" y="24.5" width="7" height="28" rx="2" fill="#D85A30"/>'
                  '<path d="M89 27 L95 26.5 M89 31.5 L95.5 31.5 M89 36 L96 36 M89 40.5 L95.5 41 M89 45 L95 45.8 M89 49.5 L94.5 50.5" stroke="#E2B878" stroke-width="1.8" stroke-linecap="round"/>')
    else:
        x0, y0, x1, y1, main = 36, 22, 52, 92, (43, 58)
        brosse = ('<rect x="37" y="88" width="30" height="6" rx="2" fill="#D85A30"/>'
                  '<path d="M39.5 94 L39 98.5 M44 94 L43.8 98.5 M48.5 94 L48.5 98.5 M53 94 L53 98.5 M57.5 94 L57.7 98.5 M62 94 L62.4 98.5 M65.5 94 L66 98" stroke="#E2B878" stroke-width="1.8" stroke-linecap="round"/>')
    return (f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#8A5A2B" stroke-width="3.2" stroke-linecap="round"/>' + brosse
            + f'<circle cx="{main[0]}" cy="{main[1]}" r="4.5" fill="{PEAU}"/>')


def giclee_neige(x, y, s=1, sx=None):
    """Gerbe de neige soulevée par un coup de balai, qui part de (x, y) vers le haut à gauche (vers la droite si sx < 0)."""
    sx = s if sx is None else sx
    c = (''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#FFFFFF"/>' for a, b, r in
                 [(0, 0, 7), (-9, -6, 5.5), (-5, -15, 4), (-18, -13, 4.5), (-27, -4, 3), (-24, -24, 3.2), (-12, -28, 2.4), (-35, -16, 2.2), (-33, -32, 1.8), (-16, -40, 1.6)])
         + '<path d="M-6 -24 Q-14 -34 -26 -36 M2 -12 Q-2 -24 -8 -32" stroke="#FFFFFF" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".8"/>')
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{c}</g>'


def neige_papa():
    """Papa rentré couvert de neige et grelottant, dans son repère, à ajouter après lui (avec chapeau='noel') :
    neige sur le bonnet et les épaules, petits glaçons dans la barbe, traits de frisson de chaque côté."""
    return ('<ellipse cx="3" cy="-23" rx="9" ry="3.6" fill="#FFFFFF"/><ellipse cx="15" cy="-19" rx="5" ry="2.6" fill="#FFFFFF"/>'
            '<ellipse cx="-13" cy="35.5" rx="9" ry="3.2" fill="#FFFFFF"/><ellipse cx="13" cy="35.5" rx="9" ry="3.2" fill="#FFFFFF"/>'
            '<path d="M-8 31 L-6 37.5 L-4 31 Z M-1.6 32.4 L0 39.5 L1.6 32.4 Z M4 31 L6 37.5 L8 31 Z" fill="#DDEEFA" stroke="#85B7EB" stroke-width=".6" stroke-linejoin="round"/>'
            '<path d="M-36 40 l-4 4 4 4 -4 4 M-42 47 l-4 4 4 4 -4 4 M52 16 l4 4 -4 4 4 4 M58 24 l4 4 -4 4 4 4" stroke="#85B7EB" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


# ------------------------------------------------------------ Noël, le cadeau géant (ajoutés le 2026-12-25)
def cadeau_geant(x, y, w=140, h=116, couleur='#C0392B', ruban='#F5C542', pois='#F7F5EF'):
    """Grand paquet cadeau emballé, posé en (x, y) (milieu du dessous), corps de w × h, couvercle un peu plus large,
    ruban croisé et gros nœud qui dépasse d'environ 26 au-dessus du couvercle (haut du couvercle en y - h - 4)."""
    x0, yt = x - w / 2, y - h
    s = f'<ellipse cx="{x}" cy="{y}" rx="{w * .56:.1f}" ry="5" fill="#000" opacity=".13"/>'
    s += f'<rect x="{x0}" y="{yt}" width="{w}" height="{h}" rx="3" fill="{couleur}" stroke="#7A1F18" stroke-width="1.5"/>'
    s += ''.join(f'<circle cx="{x0 + 12 + i * 22 + (11 if j % 2 else 0):.1f}" cy="{yt + 30 + j * 20}" r="3.2" fill="{pois}" opacity=".85"/>'
                 for j in range(int((h - 34) // 20) + 1) for i in range(int((w - 24) // 22) + 1)
                 if x0 + 12 + i * 22 + (11 if j % 2 else 0) < x0 + w - 6)
    s += (f'<rect x="{x - 9}" y="{yt}" width="18" height="{h}" fill="{ruban}"/>'
          f'<rect x="{x0 - 5}" y="{yt - 4}" width="{w + 10}" height="22" rx="3" fill="{couleur}" stroke="#7A1F18" stroke-width="1.5"/>'
          + ''.join(f'<circle cx="{x0 + 6 + i * 22:.1f}" cy="{yt + 7}" r="3" fill="{pois}" opacity=".85"/>' for i in range(int((w - 4) // 22) + 1))
          + f'<rect x="{x - 9}" y="{yt - 4}" width="18" height="22" fill="{ruban}"/>'
          f'<path d="M{x - 9} {yt + 18} L{x + 9} {yt + 18}" stroke="#7A1F18" stroke-width="1.2" opacity=".5"/>')
    # gros nœud : deux boucles, deux pans et le nœud central
    s += (f'<path d="M{x - 2} {yt - 6} C{x - 30} {yt - 34} {x - 44} {yt - 6} {x - 4} {yt - 2} Z" fill="{ruban}" stroke="#B5862A" stroke-width="1.2"/>'
          f'<path d="M{x + 2} {yt - 6} C{x + 30} {yt - 34} {x + 44} {yt - 6} {x + 4} {yt - 2} Z" fill="{ruban}" stroke="#B5862A" stroke-width="1.2"/>'
          f'<path d="M{x - 3} {yt - 3} L{x - 16} {yt + 16} L{x - 9} {yt + 13} L{x - 6} {yt + 20} L{x + 1} {yt - 1} Z" fill="{ruban}" stroke="#B5862A" stroke-width="1"/>'
          f'<path d="M{x + 3} {yt - 3} L{x + 16} {yt + 16} L{x + 9} {yt + 13} L{x + 6} {yt + 20} L{x - 1} {yt - 1} Z" fill="{ruban}" stroke="#B5862A" stroke-width="1"/>'
          f'<ellipse cx="{x}" cy="{yt - 4}" rx="7" ry="6" fill="#E8B22E" stroke="#B5862A" stroke-width="1.2"/>')
    return s


def papiers_cadeau(x, y, s=1, couleur='#C0392B', pois='#F7F5EF', ruban='#F5C542'):
    """Bouts de papier cadeau déchiré et ruban frisé qui traînent par terre, autour de (x, y), environ 90 × 24 à s=1."""
    c = ''
    for (dx, dy, pts) in [(-34, -4, 'M-14 4 L-10 -7 L2 -9 L13 -3 L9 6 Z'), (0, -2, 'M-12 5 L-8 -6 L6 -8 L12 2 L4 7 Z'),
                          (32, -5, 'M-13 6 L-11 -5 L-1 -10 L12 -4 L10 5 L0 8 Z')]:
        c += (f'<g transform="translate({dx},{dy})"><path d="{pts}" fill="{couleur}" stroke="#7A1F18" stroke-width="1" stroke-linejoin="round"/>'
              f'<circle cx="-3" cy="-1" r="2" fill="{pois}"/><circle cx="5" cy="2" r="1.6" fill="{pois}"/></g>')
    c += f'<path d="M-8 6 q6 -10 12 -2 q6 8 12 -2 q5 -8 11 0" stroke="{ruban}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def carton_ouvert(x, y, w=140, h=116):
    """Le grand carton du cadeau, ouvert, posé en (x, y) (milieu du dessous), face avant de w × h.
    Ses rabats ouverts dépassent d'environ 40 au-dessus et de 28 sur les côtés."""
    x0, x1, yt = x - w / 2, x + w / 2, y - h
    d = 16
    s = (f'<ellipse cx="{x}" cy="{y}" rx="{w * .56:.1f}" ry="5" fill="#000" opacity=".13"/>'
         f'<path d="M{x0 + 12} {yt - d} L{x1 - 12} {yt - d} L{x1 - 20} {yt - d - 26} L{x0 + 20} {yt - d - 26} Z" fill="#C98F55" stroke="#8A5A2B" stroke-width="1.3" stroke-linejoin="round"/>'
         f'<path d="M{x0} {yt} L{x1} {yt} L{x1 - 12} {yt - d} L{x0 + 12} {yt - d} Z" fill="#6B4423" stroke="#8A5A2B" stroke-width="1.3" stroke-linejoin="round"/>'
         f'<path d="M{x0} {yt} L{x0 + 12} {yt - d} L{x0 - 18} {yt - d - 14} L{x0 - 28} {yt - 6} Z" fill="#C98F55" stroke="#8A5A2B" stroke-width="1.3" stroke-linejoin="round"/>'
         f'<path d="M{x1} {yt} L{x1 - 12} {yt - d} L{x1 + 18} {yt - d - 14} L{x1 + 28} {yt - 6} Z" fill="#C98F55" stroke="#8A5A2B" stroke-width="1.3" stroke-linejoin="round"/>'
         f'<rect x="{x0}" y="{yt}" width="{w}" height="{h}" rx="1.5" fill="#D9A066" stroke="#8A5A2B" stroke-width="1.5"/>'
         f'<path d="M{x0 + 1} {yt} L{x1 - 1} {yt} L{x1 - 6} {yt + 24} L{x0 + 6} {yt + 24} Z" fill="#E3AE74" stroke="#8A5A2B" stroke-width="1.2" stroke-linejoin="round"/>'
         f'<path d="M{x - 7} {yt + 24} L{x - 6} {yt + 36} L{x + 1} {yt + 33} L{x + 6} {yt + 37} L{x + 7} {yt + 24} Z" fill="#EAD9B8" opacity=".9"/>')
    # pictogramme « haut » imprimé sur le carton
    fx, fy = x1 - 30, y - 34
    s += (f'<path d="M{fx - 8} {fy + 14} L{fx - 8} {fy} M{fx - 13} {fy + 5} L{fx - 8} {fy} L{fx - 3} {fy + 5} '
          f'M{fx + 6} {fy + 14} L{fx + 6} {fy} M{fx + 1} {fy + 5} L{fx + 6} {fy} L{fx + 11} {fy + 5} M{fx - 14} {fy + 18} L{fx + 12} {fy + 18}" '
          f'stroke="#8A5A2B" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return s


def maison_carton(x, y, w=160, h=130, dedans=''):
    """Le grand carton devenu une maison, dessinée au feutre par fiston : posé en (x, y) (milieu du dessous), murs de w × h,
    toit pointu fait des rabats (sommet en y - h - 0,32 × w) avec des panneaux solaires dessinés au feutre.
    Porte en arc découpée à gauche (de x - 0,4 w à x - 0,12 w, à partir de y - 0,52 h),
    fenêtre découpée à droite (de x + 0,04 w à x + 0,42 w, de y - 0,9 h à y - 0,5 h).
    dedans : dessin placé derrière la façade (fiston, le sanglier…), visible seulement par la porte et la fenêtre."""
    import math
    x0, x1, yt = x - w / 2, x + w / 2, y - h
    px0, px1, py0 = x - .4 * w, x + -.12 * w, y - .52 * h
    pr = (px1 - px0) / 2
    fx0, fx1, fy0, fy1 = x + .04 * w, x + .42 * w, y - .9 * h, y - .5 * h
    sommet = yt - .32 * w
    s = (f'<ellipse cx="{x}" cy="{y}" rx="{w * .56:.1f}" ry="5" fill="#000" opacity=".13"/>'
         # toit : deux rabats qui se rejoignent
         f'<path d="M{x0 - 12} {yt + 4} L{x} {sommet} L{x1 + 12} {yt + 4} Z" fill="#C98F55" stroke="#8A5A2B" stroke-width="1.5" stroke-linejoin="round"/>'
         f'<path d="M{x} {sommet + 3} L{x} {yt}" stroke="#8A5A2B" stroke-width="1.2" opacity=".6"/>')
    # panneaux solaires au feutre sur le pan droit du toit
    pente = math.degrees(math.atan2(yt + 4 - sommet, x1 + 12 - x))
    for k in range(2):
        t = .22 + k * .36
        cx, cy = x + (x1 + 12 - x) * t, sommet + (yt + 4 - sommet) * t
        s += (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({pente:.1f})">'
              '<rect x="1" y="3" width="26" height="15" fill="#4FA3E0" stroke="#1B3A5C" stroke-width="1.6" stroke-linejoin="round"/>'
              '<path d="M9.7 3 L9.7 18 M18.3 3 L18.3 18 M1 10.5 L27 10.5" stroke="#1B3A5C" stroke-width="1.1"/></g>')
    # soleil au feutre sur le pan gauche
    sx_, sy_ = x - w * .2, sommet + (yt - sommet) * .62
    s += (f'<circle cx="{sx_:.1f}" cy="{sy_:.1f}" r="7" fill="#F5C542" stroke="#D9A72E" stroke-width="1"/>'
          + ''.join(f'<path d="M{sx_ + 10 * math.cos(a):.1f} {sy_ + 10 * math.sin(a):.1f} L{sx_ + 14 * math.cos(a):.1f} {sy_ + 14 * math.sin(a):.1f}" stroke="#D9A72E" stroke-width="1.6" stroke-linecap="round"/>'
                    for a in [i * math.pi / 4 for i in range(8)]))
    # l'intérieur sombre, puis ce qu'il y a dedans
    s += f'<rect x="{x0}" y="{yt}" width="{w}" height="{h}" fill="#4A2F18"/>' + dedans
    # façade percée de la porte et de la fenêtre
    trous = (f'M{px0:.1f} {y} L{px0:.1f} {py0 + pr:.1f} A{pr:.1f} {pr:.1f} 0 0 1 {px1:.1f} {py0 + pr:.1f} L{px1:.1f} {y} Z '
             f'M{fx0:.1f} {fy0:.1f} L{fx1:.1f} {fy0:.1f} L{fx1:.1f} {fy1:.1f} L{fx0:.1f} {fy1:.1f} Z')
    s += (f'<path d="M{x0} {yt} L{x1} {yt} L{x1} {y} L{x0} {y} Z {trous}" fill="#D9A066" fill-rule="evenodd" stroke="#8A5A2B" stroke-width="1.5" stroke-linejoin="round"/>'
          f'<path d="{trous}" fill="none" stroke="#2C2C2A" stroke-width="2.2" stroke-linejoin="round"/>')
    # rideaux, poignée, caméra et cœur au feutre
    s += (f'<path d="M{fx0 - 4:.1f} {fy0 - 5:.1f} L{fx1 + 4:.1f} {fy0 - 5:.1f}" stroke="#2C2C2A" stroke-width="2" stroke-linecap="round"/>'
          f'<path d="M{fx0:.1f} {fy0:.1f} L{fx0 + 12:.1f} {fy0:.1f} Q{fx0 + 4:.1f} {fy0 + 12:.1f} {fx0:.1f} {fy0 + 22:.1f} Z" fill="#E8473F" opacity=".9"/>'
          f'<path d="M{fx1:.1f} {fy0:.1f} L{fx1 - 12:.1f} {fy0:.1f} Q{fx1 - 4:.1f} {fy0 + 12:.1f} {fx1:.1f} {fy0 + 22:.1f} Z" fill="#E8473F" opacity=".9"/>'
          f'<rect x="{x0 + 42:.1f}" y="{yt + 9:.1f}" width="12" height="8" rx="1.5" fill="none" stroke="#2C2C2A" stroke-width="1.6"/>'
          f'<circle cx="{x0 + 48:.1f}" cy="{yt + 13:.1f}" r="2" fill="#2C2C2A"/><path d="M{x0 + 42:.1f} {yt + 13:.1f} L{x0 + 37:.1f} {yt + 11:.1f}" stroke="#2C2C2A" stroke-width="1.6" stroke-linecap="round"/>'
          f'<path d="M{(fx0 + fx1) / 2:.1f} {fy1 + 28:.1f} c-3 -3 -9 -3 -9 3 c0 5 7 8 9 11 c2 -3 9 -6 9 -11 c0 -6 -6 -6 -9 -3 Z" fill="#E8473F" stroke="#B3261E" stroke-width="1"/>'
          f'<path d="M{x0 + 6} {yt + 3} L{x0 + 30} {yt + 3} M{x1 - 34} {y - 4} L{x1 - 8} {y - 4}" stroke="#EAD9B8" stroke-width="6" opacity=".85"/>')
    return s


def robot_jouet(x, y, s=1, allume=False):
    """Petit robot jouet à chenilles, posé en (x, y) (milieu du dessous), environ 30 × 48 à s=1.
    allume=True : yeux et antenne allumés, avec un halo."""
    yeux = '#F5C542' if allume else '#2C2C2A'
    c = ''
    if allume:
        c += '<circle cx="0" cy="-47" r="6" fill="#E8473F" opacity=".3"/><circle cx="0" cy="-34" r="13" fill="#F5C542" opacity=".18"/>'
    c += ('<rect x="-15" y="-9" width="30" height="9" rx="4.5" fill="#5F5E5A"/>'
          '<circle cx="-9.5" cy="-4.5" r="2.6" fill="#888780"/><circle cx="0" cy="-4.5" r="2.6" fill="#888780"/><circle cx="9.5" cy="-4.5" r="2.6" fill="#888780"/>'
          '<path d="M-11 -20 L-17 -13 M11 -20 L17 -13" stroke="#B4B2A9" stroke-width="2.6" stroke-linecap="round"/>'
          '<path d="M-19 -14 L-17 -10 L-14 -12 M19 -14 L17 -10 L14 -12" stroke="#5F5E5A" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
          '<rect x="-11" y="-27" width="22" height="18" rx="3" fill="#4FA3E0" stroke="#1B3A5C" stroke-width="1"/>'
          '<rect x="-6.5" y="-23.5" width="13" height="8" rx="1.5" fill="#2C2C2A"/>'
          f'<circle cx="-3" cy="-19.5" r="1.4" fill="{"#5CC98A" if allume else "#5F5E5A"}"/><circle cx="1" cy="-19.5" r="1.4" fill="{"#E8473F" if allume else "#5F5E5A"}"/><circle cx="5" cy="-19.5" r="1" fill="#5F5E5A"/>'
          '<rect x="-2.2" y="-30" width="4.4" height="4" fill="#888780"/>'
          '<rect x="-10.5" y="-42" width="21" height="13" rx="3.5" fill="#D3D1C7" stroke="#888780" stroke-width="1"/>'
          f'<circle cx="-4.6" cy="-35.5" r="2.8" fill="{yeux}" stroke="#2C2C2A" stroke-width=".8"/><circle cx="4.6" cy="-35.5" r="2.8" fill="{yeux}" stroke="#2C2C2A" stroke-width=".8"/>'
          '<path d="M0 -42 L0 -46" stroke="#5F5E5A" stroke-width="1.4"/>'
          f'<circle cx="0" cy="-47" r="2.3" fill="{"#E8473F" if allume else "#B3261E"}"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Lendemain de Noël, le jour des restes (ajoutés le 2026-12-26)
CHOU, CHOU_FONCE, CHOU_CLAIR = '#6FA03A', '#3F6B1C', '#A6CF6A'


def chou_bruxelles(x, y, s=1, angle=0):
    """Un chou de Bruxelles centré en (x, y), environ 13 × 15 à s=1 : feuilles serrées et petit pied clair en bas."""
    c = ('<path d="M-2.2 4.6 L-1.6 7.6 L1.6 7.6 L2.2 4.6 Z" fill="#E3DDB8" stroke="#B9B28A" stroke-width=".5"/>'
         f'<circle cx="0" cy="0" r="6.4" fill="{CHOU}" stroke="{CHOU_FONCE}" stroke-width=".8"/>'
         f'<path d="M-6 1.6 Q-3 -1 -.4 -6.2 Q-4.6 -3.6 -6 1.6 Z" fill="#5C8F2E"/>'
         f'<path d="M-5.2 3.4 Q-1 .4 1.4 -6 M5.8 1.8 Q1.6 1.2 -1 -5.6 M-3.6 5 Q1 3.2 5.2 4.2" stroke="#4E8226" stroke-width=".9" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="-2" cy="-2.6" rx="2.2" ry="1.3" fill="{CHOU_CLAIR}" opacity=".85"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def bol_choux(x, y, s=1, n=15, couleur='#F7F5EF', bande='#C0392B'):
    """Bol de choux de Bruxelles posé en (x, y) (dessous), environ 72 × 64 à s=1 quand il est plein.
    n : nombre de choux en tas (0 à 15) ; on enlève d'abord ceux du haut. n=0 : bol vide, avec une feuille au fond."""
    tas = ([(-24, -22), (-12, -23), (0, -22), (12, -23), (24, -22)] + [(-18, -31), (-6, -32), (6, -32), (18, -31)]
           + [(-12, -40), (0, -41), (12, -40)] + [(-6, -49), (6, -49)] + [(0, -57)])[:max(0, min(15, n))]
    c = '<ellipse cx="0" cy="-21" rx="35" ry="5" fill="#D9D4C6"/>'
    if not tas:
        c += f'<path d="M-6 -21 Q0 -25 7 -21.5 Q1 -19 -6 -21 Z" fill="{CHOU}"/>'
    angles = [-14, 8, -4, 12, -10, 6, -8, 14, -2, 10, -12, 4, -6, 9, 0]
    c += ''.join(chou_bruxelles(cx, cy, 1, angles[i]) for i, (cx, cy) in reversed(list(enumerate(tas))))
    c += (f'<path d="M-35 -21 Q-33 0 0 0 Q33 0 35 -21 Q20 -15 0 -15 Q-20 -15 -35 -21 Z" fill="{couleur}" stroke="#C9C6BD" stroke-width="1.2"/>'
          f'<path d="M-33.4 -14 Q0 -6 33.4 -14" stroke="{bande}" stroke-width="3" fill="none"/>'
          '<path d="M-26 -10 Q-14 -4.5 -2 -4.5" stroke="#fff" stroke-width="2" fill="none" opacity=".6" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


BUCHE_CHOCO, BUCHE_FONCE, BUCHE_CREME = '#6B3E1E', '#4A2A12', '#F3E3C3'


def _spirale(cx, cy, rx, ry):
    """Spirale de crème vue en coupe dans un rouleau de bûche, ellipse de rx × ry centrée en (cx, cy)."""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{BUCHE_CREME}"/>'
            f'<path d="M{cx} {cy} q{rx * .3:.2f} {-ry * .2:.2f} {rx * .3:.2f} {ry * .15:.2f} q0 {ry * .45:.2f} {-rx * .5:.2f} {ry * .4:.2f} '
            f'q{-rx * .55:.2f} {-ry * .1:.2f} {-rx * .45:.2f} {-ry * .65:.2f} q{rx * .15:.2f} {-ry * .5:.2f} {rx * .75:.2f} {-ry * .45:.2f} '
            f'q{rx * .55:.2f} {ry * .15:.2f} {rx * .45:.2f} {ry * .85:.2f}" stroke="{BUCHE_CHOCO}" stroke-width="{max(rx, ry) * .16:.2f}" fill="none" stroke-linecap="round"/>')


def buche_noel(x, y, s=1, entamee=False):
    """Bûche de Noël au chocolat sur son plat long, posée en (x, y) (milieu du dessous), environ 100 × 52 à s=1 (déco comprise).
    Écorce striée, coupe roulée à droite, branche coupée, champignon en meringue, houx et sucre glace.
    entamee=True : il manque une bonne part à droite (la coupe est alors en x = 18 dans son repère)."""
    fin = 18 if entamee else 38
    c = ('<ellipse cx="0" cy="-2" rx="50" ry="5.5" fill="#F7F5EF" stroke="#C9C6BD" stroke-width="1.2"/>'
         '<ellipse cx="0" cy="-3" rx="40" ry="3" fill="none" stroke="#E2DED3" stroke-width="1"/>'
         f'<path d="M-38 -35 L{fin} -35 L{fin} -5 L-38 -5 A8 15 0 0 1 -38 -35 Z" fill="{BUCHE_CHOCO}"/>'
         + ''.join(f'<path d="M-40 {yy} q8 -2 16 0 t16 0 t16 0 t16 0 t16 0" stroke="{BUCHE_FONCE}" stroke-width="1.3" fill="none" '
                   f'stroke-linecap="round" stroke-dasharray="{8 + i * 3} 5"/>' for i, yy in enumerate((-29, -22, -15, -9)))
         # branche coupée sur le dessus
         + f'<path d="M-18 -33 L-16 -45 L-6 -45 L-4 -33 Z" fill="{BUCHE_CHOCO}"/>'
         + _spirale(-11, -45, 5, 2.4)
         # champignon en meringue
         + '<path d="M-31 -34 L-30 -41 L-26 -41 L-25 -34 Z" fill="#F7F5EF" stroke="#D9D4C6" stroke-width=".6"/>'
         '<path d="M-35 -40 Q-28 -50 -21 -40 Z" fill="#E8D5B5" stroke="#C9A97F" stroke-width=".7"/>'
         '<circle cx="-30" cy="-43.5" r="1" fill="#B38450"/><circle cx="-26" cy="-42" r=".8" fill="#B38450"/>'
         # houx
         '<path d="M6 -36 q-6 -5 -12 -2 q2 -2 1 -4 q4 1 6 -1 q0 3 5 7 Z" fill="#2F6B1E"/>'
         '<path d="M8 -36 q6 -5 12 -2 q-2 -2 -1 -4 q-4 1 -6 -1 q0 3 -5 7 Z" fill="#3B7D24"/>'
         '<circle cx="5" cy="-38" r="2" fill="#D7372B"/><circle cx="9" cy="-39" r="2" fill="#D7372B"/><circle cx="7" cy="-35.5" r="2" fill="#C0392B"/>'
         # sucre glace
         + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#FFFFFF" opacity=".85"/>' for a, b, r in [(-34, -33, 1.1), (-20, -34.5, .9), (-2, -34, 1), (14, -34.6, .8), (24, -33.5, 1.1), (-40, -24, .8)] if a < fin - 2)
         # la coupe roulée
         + f'<ellipse cx="{fin}" cy="-20" rx="8" ry="15" fill="{BUCHE_FONCE}"/>'
         + _spirale(fin, -20, 6.4, 12.6))
    if entamee:
        c += ''.join(f'<circle cx="{fin + a}" cy="{b}" r="{r}" fill="{BUCHE_CHOCO}"/>' for a, b, r in [(14, -4, 1.4), (20, -3.5, 1), (26, -4.5, 1.2)])
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def part_buche(x, y, s=1):
    """Une part de bûche vue de face (la coupe roulée), centrée en (x, y), environ 16 × 18 à s=1."""
    c = (f'<ellipse cx="0" cy="0" rx="8" ry="9" fill="{BUCHE_FONCE}"/>' + _spirale(0, 0, 6.4, 7.4)
         + f'<path d="M-6 -7.4 q6 -2 12 0" stroke="{BUCHE_CHOCO}" stroke-width="1.4" fill="none"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def table_nappe(x0, x1, y=296, sol=372, ourlet=342, couleur='#C0392B'):
    """Table de cuisine couverte d'une nappe de fête à carreaux : dessus de x0 à x1 en y, la nappe tombe jusqu'à ourlet
    (bord ondulé), et on voit les pieds de la table en dessous. Ce qui est dessiné avant elle passe derrière la nappe."""
    ident = f'nappe-{x0}-{x1}'
    a, b = x0 - 6, x1 + 6
    vagues = ''.join(f' Q{b - (i + .5) * (b - a) / 8:.1f} {ourlet + (4 if i % 2 == 0 else -2)} {b - (i + 1) * (b - a) / 8:.1f} {ourlet}' for i in range(8))
    forme = f'M{x0 - 3} {y} L{x1 + 3} {y} L{b} {ourlet}{vagues} Z'
    s = (f'<rect x="{x0 + 12}" y="{ourlet - 6}" width="8" height="{sol - ourlet + 6}" fill="#6B4423"/>'
         f'<rect x="{x1 - 20}" y="{ourlet - 6}" width="8" height="{sol - ourlet + 6}" fill="#6B4423"/>'
         f'<defs><clipPath id="{ident}"><path d="{forme}"/></clipPath></defs>'
         f'<path d="{forme}" fill="{couleur}"/>'
         f'<g clip-path="url(#{ident})" opacity=".32">'
         + ''.join(f'<rect x="{xx}" y="{y}" width="6" height="{ourlet - y + 6}" fill="#FFFFFF"/>' for xx in range(int(a), int(b) + 1, 12))
         + ''.join(f'<rect x="{a}" y="{yy}" width="{b - a}" height="6" fill="#FFFFFF"/>' for yy in range(y + 8, ourlet + 6, 12))
         + '</g>'
         f'<path d="M{x0 - 3} {y} L{x1 + 3} {y} L{x1 + 3.6} {y + 7} L{x0 - 3.6} {y + 7} Z" fill="#FFFFFF" opacity=".22"/>'
         f'<path d="{forme}" fill="none" stroke="#8E2A20" stroke-width="1.4" stroke-linejoin="round"/>'
         + ''.join(f'<path d="M{xx} {y + 12} Q{xx + 2} {(y + ourlet) / 2:.0f} {xx - 1} {ourlet - 4}" stroke="#8E2A20" stroke-width="1" fill="none" opacity=".45"/>'
                   for xx in (x0 + (x1 - x0) * .22, x0 + (x1 - x0) * .55, x0 + (x1 - x0) * .82)))
    return s


# ------------------------------------------------------------ Journée des flocons en papier (ajoutés le 2026-12-27)
def flocon_papier(x, y, r=14, angle=0, aplati=1, couleur='#FFFFFF', trait='#9FB0BF', ramures=2):
    """Flocon découpé dans du papier, centré en (x, y), de rayon r : six branches et leurs petites ramures, bord gris.
    angle le fait tourner ; aplati < 1 l'écrase en hauteur, pour un flocon posé par terre.
    ramures=1 : une seule paire de ramures par branche (plus léger, pour les petits flocons nombreux)."""
    import math
    f = lambda v: f'{v:.1f}'.replace('.0', '') if abs(v - round(v)) < .05 else f'{v:.1f}'
    d = ''
    paires = ((.48, .34), (.76, .22)) if ramures == 2 else ((.6, .32),)
    for k in range(6):
        a = math.radians(angle + 60 * k)
        ca, sa = math.cos(a), math.sin(a)
        d += f'M0 0l{f(r * ca)} {f(r * sa)}'
        for t, l in paires:
            bx, by = t * r * ca, t * r * sa
            for sg in (-1, 1):
                b = a + sg * math.radians(52)
                d += f'M{f(bx)} {f(by)}l{f(l * r * math.cos(b))} {f(l * r * math.sin(b))}'
    w = max(r * .17, 1.3)
    c = (f'<path d="{d}" stroke="{trait}" stroke-width="{f(w + 1.6)}" stroke-linecap="round"/>'
         f'<circle r="{f(r * .26 + .8)}" fill="{trait}"/>'
         f'<path d="{d}" stroke="{couleur}" stroke-width="{f(w)}" stroke-linecap="round"/>'
         f'<circle r="{f(r * .26)}" fill="{couleur}"/><circle r="{f(r * .08)}" fill="{trait}"/>')
    echelle = '' if aplati == 1 else f' scale(1,{aplati})'
    return f'<g transform="translate({x},{y}){echelle}">{c}</g>'


def semis_flocons(x0, y0, x1, y1, n=20, graine=11, rmin=5, rmax=9, aplati=1, sauf=(), ramures=1):
    """Flocons de papier éparpillés dans le rectangle (x0, y0)–(x1, y1) : en l'air (aplati=1) ou par terre (aplati≈.45).
    sauf : liste de rectangles (x0, y0, x1, y1) où l'on n'en met pas (place nette derrière le robot, par exemple)."""
    import random
    rnd = random.Random(graine)
    s = ''
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r, a = rnd.uniform(rmin, rmax), rnd.uniform(0, 60)
        if any(a0 <= x <= a1 and b0 <= y <= b1 for a0, b0, a1, b1 in sauf):
            continue
        s += flocon_papier(round(x, 1), round(y, 1), round(r, 1), round(a), aplati, ramures=ramures)
    return s


def ciseaux(x, y, s=1, angle=0, couleur='#E8473F'):
    """Paire de ciseaux entrouverte, vis en (x, y), lames vers la droite, environ 42 × 18 à s=1."""
    c = ('<path d="M0 -1.6 L22 -6.5 L22.6 -5 L0 1 Z" fill="#C9CCCF" stroke="#5F5E5A" stroke-width=".7" stroke-linejoin="round"/>'
         '<path d="M0 1.6 L22 6.5 L22.6 5 L0 -1 Z" fill="#DADDE0" stroke="#5F5E5A" stroke-width=".7" stroke-linejoin="round"/>'
         f'<path d="M0 -1 L-8 -4.5 M0 1 L-8 4.5" stroke="{couleur}" stroke-width="3" stroke-linecap="round"/>'
         f'<ellipse cx="-13" cy="-5.5" rx="6" ry="4.2" fill="none" stroke="{couleur}" stroke-width="3"/>'
         f'<ellipse cx="-13" cy="5.5" rx="6" ry="4.2" fill="none" stroke="{couleur}" stroke-width="3"/>'
         '<circle r="1.4" fill="#5F5E5A"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def pile_papier(x, y, s=1, n=4):
    """Pile de feuilles blanches posée en (x, y) (milieu du dessous), vue un peu de dessus, environ 56 × 4 + 2,4 × n à s=1."""
    c = ''
    for i in range(n):
        yy = -2.4 * i
        dx = (-1.5, 1, -.5, 1.8, 0)[i % 5]
        c += (f'<path d="M{-24 + dx} {yy} L{22 + dx} {yy} L{28 + dx} {yy - 5} L{-18 + dx} {yy - 5} Z" '
              'fill="#FFFFFF" stroke="#9FB0BF" stroke-width=".8" stroke-linejoin="round"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def chutes_papier(x, y, s=1):
    """Quelques chutes de papier découpé sur la table, autour de (x, y), environ 60 × 10 à s=1."""
    c = ''.join(f'<path d="{d}" fill="#FFFFFF" stroke="#9FB0BF" stroke-width=".7" stroke-linejoin="round"/>'
                for d in ('M-28 0 L-20 -5 L-17 0 Z', 'M-10 0 L-4 -3.5 L-1 -1 L-6 0 Z', 'M6 0 L10 -6 L15 -2 L13 0 Z', 'M20 0 L27 -3 L29 0 Z'))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def fenetre_pluie(x, y, w=110, h=90):
    """À poser sur la fenêtre de cuisine() ou de salon() dont le vitrage a son coin haut gauche en (x, y) :
    ciel gris de redoux, nuages, pluie en biais et gouttes sur la vitre. Redessine les croisillons par-dessus."""
    import random
    rnd = random.Random(27)
    ciel = (f'M{x} {y} L{x + w} {y} L{x + w} {y + 46} C{x + 70} {y + 54} {x + 30} {y + 48} {x} {y + 58} Z')
    s = (f'<path d="{ciel}" fill="#8C9AA8" opacity=".55"/>'
         + nuage(x + 4, y + 4, .62, '#A9B4BE') + nuage(x + 58, y + 10, .56, '#B7C0C8'))
    traits = ''
    for _ in range(22):
        px, py = rnd.uniform(x + 4, x + w - 6), rnd.uniform(y + 4, y + h - 12)
        traits += f'M{px:.1f} {py:.1f} l-2.6 7.5 '
    s += f'<path d="{traits}" stroke="#5E7C99" stroke-width="1.3" stroke-linecap="round" opacity=".8"/>'
    s += ''.join(f'<ellipse cx="{rnd.uniform(x + 6, x + w - 6):.1f}" cy="{rnd.uniform(y + 6, y + h - 6):.1f}" rx="1.3" ry="1.9" fill="#DCE8F2" opacity=".85"/>' for _ in range(8))
    s += f'<path d="M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y + h / 2} L{x + w} {y + h / 2}" stroke="#8A5A2B" stroke-width="4"/>'
    return s


def robot_aspirateur(x, y, s=1, sx=None, actif=False, plein=False):
    """Robot aspirateur rond vu un peu de dessus, tourné vers la gauche (brosse latérale à l'avant gauche),
    posé en (x, y) (milieu du dessous), environ 64 × 24 à s=1. actif=True : voyant vert et brosse qui tourne.
    plein=True : des flocons de papier débordent du dessus. sx=-s : tourné vers la droite."""
    sx = s if sx is None else sx
    c = ('<ellipse cx="0" cy="0" rx="31" ry="3.2" fill="#000" opacity=".18"/>'
         '<path d="M-30 -15 L-30 -8 A30 8 0 0 0 30 -8 L30 -15 Z" fill="#6B6F73"/>'
         '<path d="M-30 -15 L-30 -8 A30 8 0 0 0 -12 -.67 L-12 -7.67 A30 8 0 0 1 -30 -15 Z" fill="#3A3F44"/>'
         '<ellipse cx="0" cy="-15" rx="30" ry="8" fill="#DADCDF" stroke="#888780" stroke-width=".8"/>'
         '<ellipse cx="2" cy="-15" rx="20" ry="5" fill="none" stroke="#B4B2A9" stroke-width=".8"/>'
         '<rect x="-7" y="-21" width="14" height="5" fill="#2C2C2A"/><ellipse cx="0" cy="-21" rx="7" ry="2.6" fill="#444441"/>'
         f'<ellipse cx="-17" cy="-14" rx="2.2" ry="1.3" fill="{"#5CC98A" if actif else "#888780"}"/>')
    if actif:
        c += '<ellipse cx="-17" cy="-14" rx="4.5" ry="2.8" fill="#5CC98A" opacity=".3"/>'
    c += ('<g stroke="#5F5E5A" stroke-width="1.1" stroke-linecap="round">'
          '<path d="M-25 -1 L-33 -3 M-25 -1 L-29 3.5 M-25 -1 L-20 2.5 M-25 -1 L-24 -5"/></g>'
          '<circle cx="-25" cy="-1" r="1.6" fill="#2C2C2A"/>')
    if actif:
        c += '<path d="M-35 -6 A10 5 0 0 0 -33 4 M-17 4.5 A10 5 0 0 0 -16 -4" stroke="#888780" stroke-width=".9" fill="none" stroke-linecap="round"/>'
    if plein:
        c += (flocon_papier(-9, -25, 8, 10) + flocon_papier(11, -26, 9, 35) + flocon_papier(1, -30, 7, 20)
              + flocon_papier(19, -20, 6, 5))
    return f'<g transform="translate({x},{y}) scale({sx},{s})">{c}</g>'


# ------------------------------------------------------------ Journée du court métrage (ajoutés le 2026-12-28)
def drap_ecran(x0, x1, y=74, bas=326, fente=None, sombre=False):
    """Drap blanc tendu sur une corde en guise d'écran de cinéma, de x0 à x1, du haut y jusqu'à l'ourlet (bas, ondulé).
    La corde passe un peu au-dessus de y, accrochée à deux clous ; quatre pinces à linge tiennent le drap.
    fente=x : le drap est fait de deux pans qui se rejoignent en x (fine couture verticale).
    sombre=True : le salon est dans le noir, le drap prend une teinte bleutée."""
    tissu, pli = ('#8E95A6', '#6E7586') if sombre else ('#FBFAF6', '#D6D2C6')
    n = 6
    pas = (x1 - x0) / n
    ourlet = ''.join(f' Q{x1 - pas * (k + .5):.1f} {bas + (4 if k % 2 == 0 else -2)} {x1 - pas * (k + 1):.1f} {bas}' for k in range(n))
    s = (f'<path d="M{x0 - 6} {y - 5} Q{(x0 + x1) / 2} {y + 1} {x1 + 6} {y - 5}" stroke="#5F5E5A" stroke-width="1.6" fill="none"/>'
         f'<circle cx="{x0 - 6}" cy="{y - 5}" r="2.2" fill="#888780"/><circle cx="{x1 + 6}" cy="{y - 5}" r="2.2" fill="#888780"/>'
         f'<path d="M{x0} {y - 3} Q{(x0 + x1) / 2} {y + 3} {x1} {y - 3} L{x1 + 2} {bas}{ourlet} Z" fill="{tissu}" stroke="{pli}" stroke-width="1.2" stroke-linejoin="round"/>'
         + ''.join(f'<path d="M{x0 + pas * k:.1f} {y + 8} Q{x0 + pas * k + 3:.1f} {(y + bas) / 2:.1f} {x0 + pas * k - 1:.1f} {bas - 4}" stroke="{pli}" stroke-width="1" fill="none" opacity=".7"/>'
                   for k in (1, 2, 4, 5)))
    if fente is not None:
        s += f'<path d="M{fente} {y} L{fente + 1} {bas + 2}" stroke="{pli}" stroke-width="1.4"/>'
    for k in range(4):
        px = x0 + 10 + (x1 - x0 - 20) * k / 3
        py = y - 4 + 3 * (1 - abs(2 * (px - x0) / (x1 - x0) - 1))
        s += f'<rect x="{px - 2:.1f}" y="{py - 6:.1f}" width="4" height="10" rx="1" fill="#C98F55" stroke="#8A5A2B" stroke-width=".7"/>'
    return s


def film_train(x, y, w=150, h=112, avance=1.0, ident='film'):
    """Image projetée d'un vieux film muet en noir et blanc : une locomotive à vapeur qui arrive de face en gare,
    avec ses rails, son quai, sa fumée, des rayures de pellicule et un bord assombri. Coin haut gauche en (x, y), taille w × h.
    avance (de .5 à 1) : plus la valeur est grande, plus la locomotive est proche et grande.
    ident : préfixe des id SVG (dégradé et découpe), à changer si l'image apparaît deux fois dans la même case."""
    k = avance
    loco = ('<path d="M62 2 C48 -6 34 4 40 12 C26 12 26 26 40 24 C46 30 58 26 60 20 C70 26 84 18 78 10 C86 4 74 -4 62 2 Z" fill="#EFEDE6"/>'
            '<rect x="44" y="26" width="72" height="48" fill="#6A6862"/>'
            '<rect x="49" y="32" width="11" height="13" fill="#CFCCC2"/><rect x="100" y="32" width="11" height="13" fill="#CFCCC2"/>'
            '<rect x="40" y="21" width="80" height="7" rx="2" fill="#4A4843"/>'
            '<circle cx="80" cy="60" r="25" fill="#3F3D39"/><circle cx="80" cy="60" r="18" fill="#55534D" stroke="#2E2C29" stroke-width="1.5"/>'
            '<path d="M72 60 L88 60 M80 52 L80 68" stroke="#2E2C29" stroke-width="2" stroke-linecap="round"/><circle cx="80" cy="60" r="2.5" fill="#8A8880"/>'
            '<rect x="73" y="14" width="14" height="24" fill="#33312D"/><rect x="69.5" y="11" width="21" height="6" rx="1.5" fill="#2E2C29"/>'
            '<circle cx="80" cy="40" r="4.5" fill="#F7F5EF"/><circle cx="80" cy="40" r="8" fill="#F7F5EF" opacity=".35"/>'
            '<rect x="44" y="83" width="72" height="8" fill="#2E2C29"/>'
            '<circle cx="51" cy="87" r="5" fill="#77756E" stroke="#2E2C29" stroke-width="1.2"/><circle cx="109" cy="87" r="5" fill="#77756E" stroke="#2E2C29" stroke-width="1.2"/>'
            '<circle cx="62" cy="79" r="3" fill="#F7F5EF"/><circle cx="98" cy="79" r="3" fill="#F7F5EF"/>'
            '<ellipse cx="57" cy="99" rx="7" ry="7.5" fill="#2E2C29"/><ellipse cx="103" cy="99" rx="7" ry="7.5" fill="#2E2C29"/>'
            '<path d="M60 91 L100 91 L109 106 L51 106 Z" fill="#3F3D39"/><path d="M66 92 L62 105 M74 92 L72 105 M80 92 L80 105 M86 92 L88 105 M94 92 L98 105" stroke="#2E2C29" stroke-width="1.3"/>')
    c = (f'<defs><clipPath id="{ident}-cadre"><rect width="160" height="120"/></clipPath>'
         f'<radialGradient id="{ident}-bord" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#2C2C2A" stop-opacity="0"/><stop offset="1" stop-color="#2C2C2A" stop-opacity=".55"/></radialGradient></defs>'
         '<rect x="-5" y="-5" width="170" height="130" rx="6" fill="#FFF6CC" opacity=".55"/>'
         f'<g clip-path="url(#{ident}-cadre)">'
         '<rect width="160" height="120" fill="#D9D6CC"/><rect y="62" width="160" height="58" fill="#A9A69C"/>'
         '<path d="M98 62 L160 57 L160 120 L122 120 Z" fill="#C3C0B6"/><path d="M98 62 L122 120" stroke="#8A8880" stroke-width="1.2"/>'
         '<path d="M0 59 L60 62 L36 120 L0 120 Z" fill="#BAB7AD"/><path d="M60 62 L36 120" stroke="#8A8880" stroke-width="1.2"/>'
         '<path d="M102 0 L160 0 L160 30 L110 21 Z" fill="#7C7A72"/><path d="M126 25 L126 62 M146 28 L146 60" stroke="#7C7A72" stroke-width="2.5"/>'
         '<path d="M70 62 L52 120 M90 62 L108 120" stroke="#5F5D57" stroke-width="2"/>'
         + ''.join(f'<path d="M{80 - (10 + 30 * t):.1f} {62 + 58 * t:.1f} L{80 + (10 + 30 * t):.1f} {62 + 58 * t:.1f}" stroke="#6E6C66" stroke-width="1.4"/>'
                   for t in (.15, .35, .58, .85))
         + f'<g transform="translate(80,106) scale({k}) translate(-80,-106)">{loco}</g>'
         '<path d="M23 0 L22 48 M23 70 L24 120 M131 0 L132 120 M88 0 L88 26" stroke="#FFFFFF" stroke-width=".8" opacity=".55"/>'
         '<circle cx="34" cy="30" r="1.2" fill="#2C2C2A" opacity=".5"/><circle cx="140" cy="88" r="1" fill="#2C2C2A" opacity=".5"/><circle cx="116" cy="16" r=".9" fill="#2C2C2A" opacity=".45"/>'
         f'<rect width="160" height="120" fill="url(#{ident}-bord)"/></g>')
    return f'<g transform="translate({x},{y}) scale({w / 160:.4f},{h / 120:.4f})">{c}</g>'


def projecteur(x, y, s=1, allume=False):
    """Projecteur de cinéma à l'ancienne, à deux bobines, posé en (x, y) (milieu du dessous), objectif tourné vers la gauche.
    Environ 58 × 50 à s=1 ; le centre de l'objectif est en (x - 31 × s, y - 15 × s). allume=True : objectif lumineux."""
    import math
    c = ('<rect x="-24" y="-4" width="48" height="4" rx="1.5" fill="#3A3F44"/>'
         '<rect x="-20" y="-27" width="40" height="24" rx="3" fill="#4A4F55"/><rect x="-16" y="-23" width="20" height="16" rx="2" fill="#5A6066"/>'
         '<path d="M8 -22 L16 -22 M8 -18 L16 -18 M8 -14 L16 -14 M8 -10 L16 -10" stroke="#3A3F44" stroke-width="1.4"/>'
         '<rect x="-30" y="-20" width="11" height="10" rx="1.5" fill="#2C2C2A"/>'
         '<path d="M20 -15 L27 -10" stroke="#2C2C2A" stroke-width="2"/><circle cx="27.5" cy="-9.5" r="2" fill="#C0392B"/>'
         '<path d="M-10 -27 L-10 -32 M11 -27 L11 -32" stroke="#2C2C2A" stroke-width="2.4"/>'
         '<path d="M-10 -48 L-19 -23 M11 -48 L-19 -21" stroke="#2C2C2A" stroke-width="1.2" fill="none"/>')
    for cx in (-10, 11):
        c += (f'<circle cx="{cx}" cy="-41" r="11" fill="#6B6F73" stroke="#2C2C2A" stroke-width="1.4"/>'
              + ''.join(f'<circle cx="{cx + 6 * math.cos(a):.1f}" cy="{-41 + 6 * math.sin(a):.1f}" r="2.4" fill="#3A3F44"/>' for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6))
              + f'<circle cx="{cx}" cy="-41" r="1.8" fill="#2C2C2A"/>')
    if allume:
        c += ('<circle cx="-31" cy="-15" r="9" fill="#FFF6CC" opacity=".45"/>'
              '<ellipse cx="-31" cy="-15" rx="2.4" ry="5" fill="#FFF6CC"/>')
    else:
        c += '<ellipse cx="-31" cy="-15" rx="2.4" ry="5" fill="#85B7EB" stroke="#2C2C2A" stroke-width=".8"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def faisceau(source, x0, y0, x1, y1, opacite=.2, graine=8):
    """Faisceau de lumière du projecteur, de source (x, y) vers l'image (x0, y0)–(x1, y1), avec quelques poussières.
    À dessiner avant l'image : seule la partie entre l'objectif et l'image reste visible."""
    import random
    rnd = random.Random(graine)
    sx, sy = source
    s = f'<path d="M{sx} {sy} L{x0} {y1} L{x0} {y0} L{x1} {y0} L{x1} {y1} Z" fill="#FFF6CC" opacity="{opacite}"/>'
    for _ in range(9):
        t, u = rnd.uniform(.08, .85), rnd.uniform(.1, .9)
        px, py = sx + (x0 + (x1 - x0) * u - sx) * t, sy + (y1 - sy) * t
        s += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rnd.choice([.8, 1, 1.3])}" fill="#FFF6CC" opacity=".8"/>'
    return s


def penombre(opacite=.68, couleur='#0F1A2E'):
    """Voile sombre sur toute la case : la pièce est dans le noir. À poser sur le décor, avant ce qui reste éclairé."""
    return f'<rect width="400" height="400" fill="{couleur}" opacity="{opacite}"/>'


def bol_popcorn(x, y, s=1, vole=False):
    """Bol à rayures rouges et blanches rempli de pop-corn, posé en (x, y) (milieu du dessous), environ 32 × 24 à s=1.
    vole=True : des grains de pop-corn sautent de chaque côté du bol et bien au-dessus (sans cacher le visage de qui le tient)."""
    grain = lambda gx, gy: (f'<g transform="translate({gx},{gy})"><circle cx="-1.6" cy=".4" r="2.4"/><circle cx="1.6" cy=".6" r="2.3"/>'
                            '<circle cx="0" cy="-1.6" r="2.4"/></g>')
    c = '<g fill="#FFF8E1" stroke="#E0C77A" stroke-width=".6">' + ''.join(grain(gx, gy) for gx, gy in
                                                                         [(-11, -17), (-6, -20), (0, -18), (6, -21), (11, -17), (-3, -24), (4, -26), (-8, -15), (8, -15)])
    if vole:
        c += ''.join(grain(gx, gy) for gx, gy in [(-30, -30), (30, -36), (-34, -54), (33, -60), (-16, -80), (14, -86)])
    c += '</g>'
    c += '<path d="M-16 -15 L16 -15 L11 0 L-11 0 Z" fill="#F7F5EF" stroke="#B3261E" stroke-width="1"/>'
    for k in range(4):
        a, b = -16 + 8 * k, -11 + 5.5 * k
        c += f'<path d="M{a + 2} -15 L{a + 6} -15 L{b + 4.1} 0 L{b + 1.4} 0 Z" fill="#E8473F"/>'
    c += '<path d="M-17 -15 L17 -15" stroke="#B3261E" stroke-width="2" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Journée du tic-tac (ajoutés le 2026-12-29)
POLICE_FEUTRE = "'Comic Sans MS','Chalkboard SE','Segoe Print',cursive"


def horloge(x, y, r=24, heure=10, minute=10):
    """Horloge murale ronde centrée en (x, y), de rayon r (cadre en bois compris) : cadran crème, 12 repères et deux aiguilles."""
    import math
    c = (f'<circle cx="0" cy="2.5" r="{r + 1}" fill="#000" opacity=".12"/>'
         f'<circle cx="0" cy="0" r="{r}" fill="#8A5A2B"/><circle cx="0" cy="0" r="{r * .84:.1f}" fill="#FFFDF6"/>')
    for i in range(12):
        a = i * math.pi / 6
        l0, l1 = r * .74, r * (.56 if i % 3 == 0 else .66)
        c += (f'<line x1="{math.sin(a) * l0:.1f}" y1="{-math.cos(a) * l0:.1f}" x2="{math.sin(a) * l1:.1f}" y2="{-math.cos(a) * l1:.1f}" '
              f'stroke="#5F5E5A" stroke-width="{r * (.07 if i % 3 == 0 else .04):.1f}" stroke-linecap="round"/>')

    def aiguille(a, l, e):
        return (f'<line x1="0" y1="0" x2="{math.sin(a) * l:.1f}" y2="{-math.cos(a) * l:.1f}" '
                f'stroke="#2C2C2A" stroke-width="{e:.1f}" stroke-linecap="round"/>')
    c += aiguille((heure % 12 + minute / 60) * math.pi / 6, r * .4, r * .1) + aiguille(minute * math.pi / 30, r * .62, r * .065)
    c += f'<circle cx="0" cy="0" r="{r * .09:.1f}" fill="#E8473F"/>'
    return f'<g transform="translate({x},{y})">{c}</g>'


def _griffonnage(x0, x1, y, couleur='#2B4C8C', e=1.0, n=5):
    """Ligne d'écriture illisible, en vaguelettes, de x0 à x1."""
    pas = (x1 - x0) / n
    d = f'M{x0:.1f} {y:.1f}' + ''.join(f' q{pas / 2:.1f} {-1.3 if k % 2 else 1.3} {pas:.1f} 0' for k in range(n))
    return f'<path d="{d}" stroke="{couleur}" stroke-width="{e}" fill="none" stroke-linecap="round"/>'


def case_a_cocher(x, y, b, cochee=False):
    """Case carrée de côté b, coin haut gauche en (x, y) ; cochee=True : grande coche verte qui déborde un peu."""
    s = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" height="{b:.1f}" rx="1" fill="#FFFFFF" '
         f'stroke="#2C2C2A" stroke-width="{max(.6, b * .1):.1f}"/>')
    if cochee:
        s += (f'<path d="M{x + b * .1:.1f} {y + b * .5:.1f} L{x + b * .42:.1f} {y + b * .88:.1f} L{x + b * 1.18:.1f} {y - b * .32:.1f}" '
              f'stroke="#2E9E4F" stroke-width="{b * .26:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return s


def hauteur_liste(n, taille=12, titre=True):
    """Hauteur d'une liste() de n lignes."""
    return 12 + (taille * 1.5 if titre else 0) + n * taille * 1.55 + 2


def liste(x, y, w, lignes, coches=(), titre=None, taille=12, angle=0):
    """Liste de choses à faire écrite au feutre : coin haut gauche en (x, y), largeur w, hauteur hauteur_liste(len(lignes), taille, titre).
    Chaque ligne a sa case à cocher ; coches : numéros (à partir de 0) des lignes cochées en vert. Une ligne vide '' est un griffonnage.
    titre : en rouge et souligné. angle : inclinaison en degrés autour du centre."""
    lh = taille * 1.55
    h = hauteur_liste(len(lignes), taille, bool(titre))
    cx, cy = x + w / 2, y + h / 2
    c = f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="2" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1.2"/>'
    y0 = y + 6
    if titre:
        tw = len(titre) * taille * .55
        c += (f'<text x="{cx:.1f}" y="{y0 + taille * 1.02:.1f}" text-anchor="middle" font-family="{POLICE_FEUTRE}" font-size="{taille}" '
              f'font-weight="700" fill="#C0392B">{titre}</text>'
              f'<path d="M{cx - tw / 2:.1f} {y0 + taille * 1.3:.1f} L{cx + tw / 2:.1f} {y0 + taille * 1.25:.1f}" stroke="#C0392B" stroke-width="1.1" stroke-linecap="round"/>')
        y0 += taille * 1.5
    b = taille * .78
    for i, l in enumerate(lignes):
        ly = y0 + i * lh
        bx, by = x + 6, ly + (lh - b) / 2
        tx = bx + b + taille * .45
        if l:
            c += (f'<text x="{tx:.1f}" y="{ly + lh / 2 + taille * .36:.1f}" font-family="{POLICE_FEUTRE}" font-size="{taille}" '
                  f'font-weight="700" fill="#2B4C8C">{l}</text>')
        else:
            c += _griffonnage(tx, x + w - 6, ly + lh / 2, n=3)
        c += case_a_cocher(bx, by, b, i in coches)
    return f'<g transform="rotate({angle} {cx:.1f} {cy:.1f})">{c}</g>'


def liste_longue(x, y, w=36, sol=372, long=70, titre='2026', lignes=(), taille=11):
    """Liste interminable : bande de papier de largeur w qui pend depuis son coin haut gauche (x, y), là où on la tient,
    jusqu'au sol (sol = niveau des pieds), puis se déroule par terre vers la droite sur long pixels et finit en rouleau.
    En haut : le titre en rouge et les lignes lisibles, avec leurs cases vides ; ensuite des griffonnages jusqu'en bas."""
    x1, fin = x + w, x + w + long
    d = (f'M{x} {y} L{x1} {y} L{x1} {sol - 3} L{fin} {sol - 3} L{fin} {sol + 9} '
         f'L{x + 8} {sol + 9} Q{x} {sol + 9} {x} {sol + 1} Z')
    c = (f'<path d="M{x + 4} {sol + 10} L{fin} {sol + 10}" stroke="#000" stroke-width="2.5" opacity=".12"/>'
         f'<path d="{d}" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1.2" stroke-linejoin="round"/>'
         f'<path d="M{x + 1} {sol - 3} L{x1} {sol - 3}" stroke="#D8D4C8" stroke-width="1"/>')
    y0 = y + 5
    if titre:
        tt = min(taille, w / (len(titre) * .62))
        c += (f'<text x="{x + w / 2:.1f}" y="{y0 + tt:.1f}" text-anchor="middle" font-family="{POLICE_FEUTRE}" font-size="{tt:.1f}" '
              f'font-weight="700" fill="#C0392B">{titre}</text>')
        y0 += tt * 1.5
    lh = taille * 1.55
    b = taille * .72
    for l in lignes:
        c += case_a_cocher(x + 5, y0 + (lh - b) / 2, b)
        c += (f'<text x="{x + 5 + b + taille * .45:.1f}" y="{y0 + lh / 2 + taille * .36:.1f}" font-family="{POLICE_FEUTRE}" '
              f'font-size="{taille}" font-weight="700" fill="#2B4C8C">{l}</text>')
        y0 += lh
    pas = 9.5
    bb = min(6.0, b)
    while y0 + pas < sol - 6:
        c += case_a_cocher(x + 5, y0 + (pas - bb) / 2, bb)
        c += _griffonnage(x + 5 + bb + 3, x1 - 5, y0 + pas / 2, e=.9, n=4 if w > 60 else 2)
        y0 += pas
    tx = x1 + 6
    while tx < fin - 9:
        c += f'<path d="M{tx:.1f} {sol - .5} l-1.2 7" stroke="#2B4C8C" stroke-width=".9" stroke-linecap="round" opacity=".75"/>'
        tx += 6.5
    c += (f'<circle cx="{fin}" cy="{sol + 3}" r="7" fill="#F3EFE3" stroke="#8E8B82" stroke-width="1.2"/>'
          f'<path d="M{fin} {sol + 3} m-1.5 0 a1.5 1.5 0 1 1 3 0 a3 3 0 1 1 -6 0 a4.5 4.5 0 1 1 9 0" stroke="#B4B2A9" stroke-width=".9" fill="none"/>')
    return c


def corbeille(x, y, s=1, pleine=True):
    """Corbeille à papier en osier posée en (x, y) (milieu du dessous), environ 34 × 36 à s=1.
    pleine=True : des boules de papier froissé dépassent, et un bout de longue liste pend par-dessus le bord."""
    c = ''
    if pleine:
        for bx, by, r in [(-8, -37, 7.5), (6, -39, 8), (-1, -43, 6.5)]:
            c += (f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1"/>'
                  f'<path d="M{bx - r * .6:.1f} {by - r * .1:.1f} l{r * .4:.1f} {r * .3:.1f} l{r * .3:.1f} {-r * .5:.1f} l{r * .5:.1f} {r * .4:.1f} '
                  f'M{bx - r * .2:.1f} {by + r * .5:.1f} l{r * .3:.1f} {-r * .3:.1f}" stroke="#B4B2A9" stroke-width=".8" fill="none"/>')
    c += '<path d="M-17 -36 L17 -36 L13 0 L-13 0 Z" fill="#C9A25E" stroke="#8A6A30" stroke-width="1.2" stroke-linejoin="round"/>'
    c += ''.join(f'<path d="M{-14 + 7 * i} -34 L{-11 + 5.5 * i:.1f} -2" stroke="#A88440" stroke-width="1"/>' for i in range(5))
    c += '<path d="M-15.5 -18 L15.5 -18" stroke="#A88440" stroke-width="1"/><rect x="-18.5" y="-38.5" width="37" height="5" rx="2.5" fill="#A88440"/>'
    if pleine:
        c += ('<path d="M4 -40 L13 -40 Q16 -40 16 -36 L17 -6 L9 -6 L8.5 -35 Q8.5 -37 4 -37 Z" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1" stroke-linejoin="round"/>'
              + ''.join(f'<path d="M10.5 {-32 + 6 * k} l2 0 M13.6 {-32 + 6 * k} l2 0" stroke="#2B4C8C" stroke-width=".9" stroke-linecap="round"/>' for k in range(4)))
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


# ------------------------------------------------------------ Gudde Rutsch, le verglas (ajoutés le 2026-12-30)
def calendrier_mural(x, y, jour='30', mois='DÉC', s=1):
    """Éphéméride accrochée à un clou : coin haut gauche du bloc en (x, y), environ 44 × 50 à s=1, clou en (x + 22, y - 4)."""
    c = ('<circle cx="22" cy="-4" r="2.2" fill="#5F5E5A"/>'
         '<rect x="1.5" y="3.5" width="44" height="50" rx="3" fill="#000" opacity=".1"/>'
         '<rect x="0" y="2" width="44" height="50" rx="3" fill="#FFFDF6" stroke="#8E8B82" stroke-width="1.4"/>'
         '<path d="M0 17 L0 5 Q0 2 3 2 L41 2 Q44 2 44 5 L44 17 Z" fill="#C0392B"/>'
         + ''.join(f'<circle cx="{10 + 8 * k}" cy="5" r="1.3" fill="#FFFDF6"/>' for k in range(4))
         + f'<text x="22" y="14.5" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="9" font-weight="800" fill="#FFFFFF">{mois}</text>'
         f'<text x="22" y="44" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="23" font-weight="900" fill="#2C2C2A">{jour}</text>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def facade_jour(x0, x1, toit=122, sol=372, glacons=True):
    """Mur en bardage de la maison, de jour, vu de l'extérieur, de x0 à x1, avec le bord du toit enneigé en y=toit
    (arrondi au bout droit) et, si glacons=True, des petits glaçons sous la gouttière."""
    s = (f'<rect x="{x0}" y="{toit}" width="{x1 - x0}" height="{sol - toit}" fill="url(#clad)"/>'
         f'<rect x="{x1 - 5}" y="{toit}" width="5" height="{sol - toit}" fill="#854F0B"/>'
         f'<rect x="{x0}" y="{sol - 14}" width="{x1 - x0}" height="14" fill="#5F5E5A"/>'
         f'<rect x="{x0 - 12}" y="{toit - 8}" width="{x1 - x0 + 24}" height="12" fill="#2C2C2A"/>'
         f'<path d="M{x0 - 14} {toit - 6} Q{x0 - 12} {toit - 20} {x0 + 6} {toit - 20} L{x1 + 4} {toit - 20} '
         f'Q{x1 + 14} {toit - 20} {x1 + 14} {toit - 6} Z" fill="#F7F5EF"/>')
    if glacons:
        n = max(2, int((x1 - x0) / 22))
        for k in range(n):
            gx = x0 + 8 + k * (x1 - x0 - 16) / max(1, n - 1)
            l = (9, 15, 7, 12)[k % 4]
            s += (f'<path d="M{gx - 3:.1f} {toit + 4} L{gx:.1f} {toit + 4 + l} L{gx + 3:.1f} {toit + 4} Z" '
                  'fill="#DDEEFA" stroke="#85B7EB" stroke-width=".8" stroke-linejoin="round"/>')
    return s


def porte_entree_ouverte(x, y=180, w=78, sol=372, contenu='', couleur='#3F5E4B'):
    """Porte d'entrée ouverte vue de l'extérieur, de jour : embrasure de w de large, coin haut gauche en (x, y),
    entrée éclairée derrière, battant rabattu à droite vers l'intérieur. contenu : un personnage sur le seuil,
    pieds en y=sol (il est coupé au bord de l'embrasure)."""
    ident = f'entree{int(x)}-{int(y)}'
    return (f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="{sol - y}"/></clipPath></defs>'
            f'<rect x="{x - 7}" y="{y - 7}" width="{w + 14}" height="{sol - y + 7}" fill="#F7F5EF"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{sol - y}" fill="#FBE3AE"/>'
            f'<rect x="{x}" y="{sol - 30}" width="{w}" height="30" fill="#D9B98A"/>'
            f'<path d="M{x + w - 15} {y + 6} L{x + w} {y} L{x + w} {sol} L{x + w - 15} {sol - 8} Z" fill="{couleur}"/>'
            f'<rect x="{x + w - 13}" y="{y + 92}" width="4" height="12" rx="1.5" fill="#D3D1C7"/>'
            f'<rect x="{x - 10}" y="{sol - 3}" width="{w + 20}" height="8" rx="2" fill="#888780"/>'
            f'<g clip-path="url(#{ident})">{contenu}</g>')


def allee_verglas(x0, x1, y=372, h=22):
    """Allée verglacée qui brille, de x0 à x1, posée sur la neige : dessus vers y - 4 (là où l'on pose les pieds), h d'épaisseur."""
    w = x1 - x0
    s = (f'<path d="M{x0} {y - 2} C{x0 + w * .35:.0f} {y - 7} {x0 + w * .7:.0f} {y - 1} {x1} {y - 6} '
         f'L{x1} {y + h} C{x0 + w * .6:.0f} {y + h + 4} {x0 + w * .3:.0f} {y + h - 2} {x0} {y + h + 2} Z" '
         'fill="#CFE6F5" stroke="#9CC7E6" stroke-width="1.5"/>')
    for t in (.06, .2, .35, .5, .64, .79, .93):
        xx = x0 + w * t
        s += (f'<path d="M{xx:.0f} {y + 7} l9 -3.5 M{xx + 6:.0f} {y + 13} l5 -2" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"/>')
    return s


def sac_sel(x, y, s=1, angle=0):
    """Sac de sel de déneigement bleu, étiquette « SEL », centré en (x, y), environ 34 × 50 à s=1, ouvert en haut."""
    c = ('<path d="M-15 -18 Q-16 -22 -12 -23 L12 -23 Q16 -22 15 -18 L17 18 Q17 23 12 23 L-12 23 Q-17 23 -17 18 Z" fill="#4FA3E0" stroke="#2B6FA8" stroke-width="1.5"/>'
         '<path d="M-12 -23 L-9 -28 L-4 -23.5 L1 -29 L5 -23.5 L10 -28 L12 -23 Z" fill="#7FBDEB" stroke="#2B6FA8" stroke-width="1.2" stroke-linejoin="round"/>'
         '<rect x="-12" y="-9" width="24" height="16" rx="2" fill="#FFFFFF"/>'
         f'<text x="0" y="3.8" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="10.5" font-weight="900" fill="#2B6FA8">SEL</text>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def grains_sel(x0, y0, x1, y1, n=14, graine=4, couleur='#FFFFFF', trait='#9FB0BF'):
    """Grains de sel éparpillés dans le rectangle (x0, y0)–(x1, y1)."""
    import random
    rnd = random.Random(graine)
    s = ''
    for _ in range(n):
        gx, gy, r = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1.6, 2.6)
        s += (f'<rect x="{gx:.1f}" y="{gy:.1f}" width="{r:.1f}" height="{r:.1f}" transform="rotate({rnd.uniform(0, 90):.0f} {gx:.1f} {gy:.1f})" '
              f'fill="{couleur}" stroke="{trait}" stroke-width=".5"/>')
    return s


def congere(x0, x1, haut, sol=400):
    """Tas de neige au bout de l'allée, de x0 à x1, sommet arrondi en y=haut, jusqu'en bas (sol).
    À dessiner après un personnage pour l'enfoncer dedans, avec quelques paquets de neige projetés autour du sommet."""
    w = x1 - x0
    m = x0 + w / 2
    s = (f'<path d="M{x0} {sol} C{x0 + w * .05:.0f} {haut + 34} {x0 + w * .22:.0f} {haut} {m:.0f} {haut} '
         f'C{x1 - w * .22:.0f} {haut} {x1 - w * .05:.0f} {haut + 30} {x1} {sol} Z" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="2"/>'
         f'<path d="M{x0 + w * .2:.0f} {haut + 30} Q{x0 + w * .32:.0f} {haut + 18} {x0 + w * .44:.0f} {haut + 26}" stroke="#DCE6EF" stroke-width="2" fill="none" stroke-linecap="round"/>'
         f'<path d="M{x0 + w * .58:.0f} {haut + 42} Q{x0 + w * .7:.0f} {haut + 30} {x0 + w * .82:.0f} {haut + 40}" stroke="#DCE6EF" stroke-width="2" fill="none" stroke-linecap="round"/>')
    for dx, dy, r in [(-.36, -6, 5), (-.44, -18, 3.5), (-.3, -26, 2.6), (.34, -8, 4.5), (.42, -20, 3.2), (.3, -30, 2.2), (-.18, -12, 3)]:
        s += f'<circle cx="{m + dx * w:.0f}" cy="{haut + dy}" r="{r}" fill="#FFFFFF" stroke="#C9D6E3" stroke-width="1"/>'
    return s


def carton_note(x, y, texte='10', w=44, h=34, baton=40, angle=0):
    """Carton de note de jury au bout d'un bâton : bas du bâton en (x, y), là où on le tient (dessiner avant la patte ou la main)."""
    c = (f'<path d="M0 4 L0 {-baton}" stroke="#8A5A2B" stroke-width="3.2" stroke-linecap="round"/>'
         f'<rect x="{-w / 2}" y="{-baton - h}" width="{w}" height="{h}" rx="3" fill="#FFFDF6" stroke="#2C2C2A" stroke-width="2"/>'
         f'<text x="0" y="{-baton - h / 2 + 9.5:.1f}" text-anchor="middle" font-family="{POLICE_BULLE}" font-size="27" font-weight="900" fill="#E8473F">{texte}</text>')
    return f'<g transform="translate({x},{y}) rotate({angle})">{c}</g>'


# ------------------------------------------------------------ Saint-Sylvestre (ajoutés le 2026-12-31)
def chapeau_fete(x=0, y=-12, l=10, haut=30, angle=0, couleur='#D6409F', pois='#F5C542'):
    """Chapeau pointu de fête à pois et à pompon, dans le repère d'un personnage, à ajouter après lui :
    base centrée en (x, y), demi-largeur l, hauteur haut, penché de angle degrés (vers la droite si positif).
    Pour papa : g(papa(...) + chapeau_fete(2, -12, 10, 30, 10), x, y, s) ; pour fiston : chapeau_fete(1, -3, 8.5, 25, -8) ;
    pour le sanglier : chapeau_fete(-12.5, -20, 5.5, 16, -15)."""
    c = (f'<path d="M{-l} 0 L0 {-haut} L{l} 0 Q0 {l * .3:.1f} {-l} 0 Z" fill="{couleur}"/>'
         + ''.join(f'<circle cx="{l * dx:.1f}" cy="{-haut * dy:.1f}" r="{l * .16:.1f}" fill="{pois}"/>'
                   for dx, dy in [(-.42, .22), (.38, .3), (-.08, .52), (.05, .74)])
         + f'<path d="M{-l} 0 Q0 {l * .3:.1f} {l} 0" stroke="#FFFFFF" stroke-width="{l * .28:.1f}" fill="none" stroke-linecap="round"/>'
         + f'<circle cx="0" cy="{-haut}" r="{l * .36:.1f}" fill="{pois}"/>')
    return f'<g transform="translate({x},{y}) rotate({angle})">{c}</g>'


def feu_artifice(x, y, r=18, couleur='#F5C542', rayons=12, trainee=True):
    """Gerbe de feu d'artifice centrée en (x, y), de rayon r : halo, rayons et étincelles au bout.
    trainee=True : la traînée pointillée de la fusée, en dessous."""
    import math
    s = ''
    if trainee:
        s += (f'<path d="M{x - r * .15:.1f} {y + r * 2.4:.1f} Q{x + r * .1:.1f} {y + r * 1.2:.1f} {x:.1f} {y + r * .35:.1f}" '
              f'stroke="{couleur}" stroke-width="{max(.8, r * .05):.1f}" stroke-dasharray="{r * .12:.1f} {r * .1:.1f}" fill="none" opacity=".6"/>')
    s += f'<circle cx="{x}" cy="{y}" r="{r * 1.15:.1f}" fill="{couleur}" opacity=".16"/>'
    for i in range(rayons):
        a = 2 * math.pi * i / rayons + .2
        c, sn = math.cos(a), math.sin(a)
        s += (f'<line x1="{x + c * r * .3:.1f}" y1="{y + sn * r * .3:.1f}" x2="{x + c * r * .82:.1f}" y2="{y + sn * r * .82:.1f}" '
              f'stroke="{couleur}" stroke-width="{max(.8, r * .08):.1f}" stroke-linecap="round"/>'
              f'<circle cx="{x + c * r:.1f}" cy="{y + sn * r:.1f}" r="{max(.7, r * .07):.1f}" fill="{couleur}"/>')
    return s + f'<circle cx="{x}" cy="{y}" r="{max(1, r * .12):.1f}" fill="#FFFFFF"/>'


def fenetre_nuit(x, y, feux=()):
    """Fenêtre du salon en pleine nuit, même cadre que salon(fenetre=(x, y)) : vitrage de 110 × 90, coin haut gauche en (x, y),
    ciel noir étoilé et Ardenne enneigée. À poser sur salon(fenetre=None).
    feux : feux d'artifice dans le ciel, liste de (dx, dy, r, couleur) comptés depuis le coin du vitrage."""
    ident = f'nuit{int(x)}-{int(y)}'
    s = (f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="110" height="90"/></clipPath></defs>'
         f'<rect x="{x - 7}" y="{y - 7}" width="124" height="104" rx="4" fill="#8A5A2B"/>'
         f'<rect x="{x}" y="{y}" width="110" height="90" fill="#13294A"/>'
         f'<g clip-path="url(#{ident})">'
         + ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="1.1" fill="#B5D4F4"/>' for dx, dy in [(8, 10), (47, 6), (96, 12), (20, 40), (100, 38), (70, 30)])
         + ''.join(feu_artifice(x + dx, y + dy, r, c) for dx, dy, r, c in feux)
         + f'<path d="M{x} {y + 62} C{x + 30} {y + 52} {x + 70} {y + 58} {x + 110} {y + 50} L{x + 110} {y + 90} L{x} {y + 90} Z" fill="#C9D6E3"/>'
         + pin_neige(x + 20, y + 62, .55, '#1F3D2A') + pin_neige(x + 88, y + 56, .5, '#1F3D2A')
         + '</g>'
         f'<path d="M{x + 55} {y} L{x + 55} {y + 90} M{x} {y + 45} L{x + 110} {y + 45}" stroke="#8A5A2B" stroke-width="4"/>'
         f'<rect x="{x - 11}" y="{y + 90}" width="132" height="8" rx="2" fill="#A0743F"/>')
    return s


def globe(x, y, s=1):
    """Globe terrestre sur son pied, posé en (x, y) (milieu du dessous), environ 40 × 56 à s=1 ; la boule est centrée en (x, y - 34 × s)."""
    ident = f'globe{int(x)}-{int(y)}'
    c = (f'<defs><clipPath id="{ident}"><circle cx="0" cy="-34" r="16"/></clipPath></defs>'
         '<ellipse cx="0" cy="-2.5" rx="13" ry="3.5" fill="#6B4423"/>'
         '<rect x="-2" y="-15" width="4" height="12" fill="#8A5A2B"/>'
         '<circle cx="0" cy="-34" r="16" fill="#4FA3E0"/>'
         f'<g clip-path="url(#{ident})" fill="#5CC98A">'
         '<path d="M-14 -44 Q-8 -49 -2 -45 Q1 -40 -4 -37 Q-6 -31 -11 -33 Q-16 -37 -14 -44 Z"/>'
         '<path d="M3 -40 Q9 -42 12 -37 Q13 -30 9 -24 Q6 -20 4 -25 Q2 -31 3 -40 Z"/>'
         '<path d="M-6 -27 Q-1 -26 -2 -21 Q-6 -19 -8 -23 Z"/></g>'
         '<path d="M-14 -40 Q0 -36 14 -40 M-15.5 -30 Q0 -26 15.5 -30" stroke="#FFFFFF" stroke-opacity=".35" stroke-width=".8" fill="none"/>'
         '<circle cx="-6" cy="-40" r="4" fill="#FFFFFF" opacity=".25"/>'
         '<path d="M0 -53.5 A19.5 19.5 0 0 1 0 -14.5" stroke="#C9A25E" stroke-width="2.6" fill="none"/>'
         '<circle cx="0" cy="-53.5" r="1.6" fill="#C9A25E"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def canape(x, sol=372, w=200, couleur='#7A8FB0'):
    """Canapé vu de face, centré en x, pieds au sol (sol = niveau des pieds des personnages), environ w × 120.
    Accoudoirs de 30 de large, dessus en y = sol - 92 ; dessus de l'assise en y = sol - 62, où se pose un personnage allongé."""
    x0, x1 = x - w / 2, x + w / 2
    s = (f'<ellipse cx="{x}" cy="{sol - 1}" rx="{w / 2}" ry="5" fill="#000" opacity=".12"/>'
         f'<rect x="{x0 + 16}" y="{sol - 12}" width="8" height="11" rx="2" fill="#5A3A1E"/>'
         f'<rect x="{x1 - 24}" y="{sol - 12}" width="8" height="11" rx="2" fill="#5A3A1E"/>'
         f'<rect x="{x0 + 12}" y="{sol - 120}" width="{w - 24}" height="74" rx="16" fill="{couleur}"/>'
         f'<rect x="{x0 + 12}" y="{sol - 120}" width="{w - 24}" height="74" rx="16" fill="#000" opacity=".1"/>'
         f'<path d="M{x} {sol - 114} L{x} {sol - 60}" stroke="#000" stroke-opacity=".16" stroke-width="1.6"/>'
         f'<rect x="{x0 + 22}" y="{sol - 62}" width="{w - 44}" height="24" rx="8" fill="{couleur}"/>'
         f'<path d="M{x} {sol - 60} L{x} {sol - 40}" stroke="#000" stroke-opacity=".16" stroke-width="1.6"/>'
         f'<rect x="{x0 + 8}" y="{sol - 42}" width="{w - 16}" height="32" rx="6" fill="{couleur}"/>'
         f'<rect x="{x0 + 8}" y="{sol - 42}" width="{w - 16}" height="32" rx="6" fill="#000" opacity=".16"/>')
    for ax in (x0, x1 - 30):
        s += (f'<rect x="{ax}" y="{sol - 92}" width="30" height="84" rx="14" fill="{couleur}"/>'
              f'<path d="M{ax + 7} {sol - 86} Q{ax + 15} {sol - 90} {ax + 23} {sol - 86}" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return s


# ------------------------------------------------------------ Jour de l'An, les pralines (ajoutés le 2027-01-01)
COULEURS_PRALINES = ('#5A3317', '#F3E6CF', '#7B4A24', '#3E2414', '#C98F4E', '#6B3A1C')


def praline(x, y, s=1, couleur='#5A3317'):
    """Praline ronde vue de face, centrée en (x, y), environ 10 × 9 à s=1."""
    filet = '#5A3317' if couleur in ('#F3E6CF', '#C98F4E') else '#F3E6CF'
    c = (f'<ellipse cx="0" cy="0" rx="5" ry="4.4" fill="{couleur}" stroke="#2A170C" stroke-width=".6"/>'
         f'<path d="M-3 -1 Q-1.5 -3 0 -1 T3 -1" stroke="{filet}" stroke-width=".9" fill="none" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def caissette(x, y, s=1, angle=0):
    """Caissette en papier plissé d'une praline, vide, base centrée en (x, y) : environ 16 × 6 à s=1."""
    c = ('<path d="M-6 0 L6 0 L8 -6 L-8 -6 Z" fill="#8B5A2B" stroke="#5A3A1E" stroke-width=".6" stroke-linejoin="round"/>'
         '<ellipse cx="0" cy="-6" rx="8" ry="1.6" fill="#6B4423"/>'
         '<path d="M-4 0 L-5.3 -6 M-1.3 0 L-1.8 -6 M1.3 0 L1.8 -6 M4 0 L5.3 -6" stroke="#B07A45" stroke-width=".6"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def ballotin(x, y, s=1, ferme=True, reste=6):
    """Ballotin de pralines vu de face, base centrée en (x, y), environ 64 × 36 à s=1 (46 de haut fermé, nœud compris).
    ferme=False : sans couvercle, on voit dépasser les pralines qui restent (0 à 6) et les caissettes vides."""
    c = ('<ellipse cx="0" cy="0" rx="30" ry="3" fill="#000" opacity=".12"/>'
         '<path d="M-26 0 L26 0 L32 -34 L-32 -34 Z" fill="#F4E6C8" stroke="#A88440" stroke-width="1.4" stroke-linejoin="round"/>'
         '<path d="M-27.5 -8 L27.5 -8" stroke="#C9A25E" stroke-width="2.2"/>'
         '<circle cx="0" cy="-20" r="6.5" fill="#C9A25E" stroke="#A88440" stroke-width="1"/>'
         '<path d="M0 -17 C-5 -20 -3 -25 0 -22 C3 -25 5 -20 0 -17 Z" fill="#C0392B"/>')
    if ferme:
        c += ('<rect x="-34" y="-41" width="68" height="9" rx="2" fill="#EAD6AC" stroke="#A88440" stroke-width="1.4"/>'
              '<rect x="-3" y="-41" width="6" height="41" fill="#C0392B"/>'
              '<path d="M-3 -41 L3 -41" stroke="#8E2A20" stroke-width=".8"/>'
              '<path d="M0 -43 C-6 -52 -16 -49 -12 -43 C-10 -40 -5 -41 0 -43 Z M0 -43 C6 -52 16 -49 12 -43 C10 -40 5 -41 0 -43 Z" fill="#E8473F" stroke="#8E2A20" stroke-width=".8"/>'
              '<path d="M-2 -42 L-7 -34 M2 -42 L7 -34" stroke="#C0392B" stroke-width="2.6" stroke-linecap="round"/>'
              '<circle cx="0" cy="-43" r="2.6" fill="#C0392B" stroke="#8E2A20" stroke-width=".8"/>')
    else:
        dessus = ''
        for i in range(6):
            px = -25 + i * 10
            if i < reste:
                dessus += praline(px, -36, 1, COULEURS_PRALINES[i])
            else:
                dessus += (f'<path d="M{px - 5} -34 L{px + 5} -34 L{px + 6.5} -37.5 L{px - 6.5} -37.5 Z" '
                           'fill="#8B5A2B" stroke="#5A3A1E" stroke-width=".5"/>')
        # les pralines et caissettes dépassent du bord : on les dessine avant la boîte
        c = c.replace('<path d="M-26 0', dessus + '<path d="M-26 0', 1)
    return f'<g transform="translate({x},{y}) scale({s})">{c}</g>'


def couvercle_ballotin(x, y, s=1, angle=0):
    """Couvercle du ballotin posé à plat, avec son ruban et son nœud : base centrée en (x, y), environ 68 × 14 à s=1."""
    c = ('<rect x="-34" y="-9" width="68" height="9" rx="2" fill="#EAD6AC" stroke="#A88440" stroke-width="1.4"/>'
         '<rect x="-3" y="-9" width="6" height="9" fill="#C0392B"/>'
         '<path d="M0 -10 C-6 -18 -15 -15 -11 -10 C-9 -8 -5 -9 0 -10 Z M0 -10 C6 -18 15 -15 11 -10 C9 -8 5 -9 0 -10 Z" fill="#E8473F" stroke="#8E2A20" stroke-width=".8"/>'
         '<circle cx="0" cy="-10" r="2.4" fill="#C0392B" stroke="#8E2A20" stroke-width=".8"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def chocolat_groin():
    """Traces de chocolat autour du groin du sanglier, dans son repère (tourné vers la gauche), à ajouter après lui."""
    return ('<g fill="#A86B3A">'
            '<circle cx="-28.2" cy="-9.6" r="1.2"/><circle cx="-25" cy="-7" r="1"/>'
            '<circle cx="-21.5" cy="-8.2" r=".9"/><circle cx="-23.5" cy="-10.4" r=".7"/></g>')


# ------------------------------------------------------------ Bises de Nouvel An (ajoutés le 2027-01-02)
def trace_groin(x, y, s=1, angle=0, couleur='#9A7452'):
    """Trace de bise du sanglier : empreinte de groin (ovale et deux narines), centrée en (x, y), environ 8 × 6 à s=1."""
    c = (f'<ellipse cx="0" cy="0" rx="4" ry="2.9" fill="{couleur}" opacity=".82"/>'
         '<ellipse cx="-1.5" cy=".1" rx=".8" ry="1.1" fill="#4A3324"/><ellipse cx="1.5" cy=".1" rx=".8" ry="1.1" fill="#4A3324"/>')
    return f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">{c}</g>'


def bises_papa(pull=True):
    """Traces de bises de groin sur les joues de papa (et sur son pull si pull=True), dans son repère,
    à ajouter après lui et après son bonnet."""
    pts = [(-12, 17, -12, .8), (12, 17, 14, .8), (0, 19.5, 0, .65)]          # joues et nez (tête remontée de 5)
    if pull:
        pts += [(-11, 44, -20, 1), (9, 49, 18, 1), (-3, 59, 6, 1), (12, 64, -10, 1), (-13, 69, 12, .9)]
    return ''.join(trace_groin(x, y, s, a, '#C9A27E' if y > 30 else '#9A7452') for x, y, a, s in pts)


def petit_coeur(x, y, s=1, couleur='#E8473F', angle=0):
    """Petit cœur centré en (x, y), environ 12 × 11 à s=1."""
    return (f'<g transform="translate({x},{y}) rotate({angle}) scale({s})">'
            f'<path d="M0 5 C-7 0 -7 -6 -3 -6 C-1 -6 0 -4.5 0 -3.5 C0 -4.5 1 -6 3 -6 C7 -6 7 0 0 5 Z" fill="{couleur}" stroke="#8E2A20" stroke-width=".8"/></g>')
