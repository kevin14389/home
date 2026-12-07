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
    return '<path d="M347 268 C352 322 312 330 288 338" stroke="#2C2C2A" stroke-width="3" fill="none"/>'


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
