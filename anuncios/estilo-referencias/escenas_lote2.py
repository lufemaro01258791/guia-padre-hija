# -*- coding: utf-8 -*-
"""Escenas del lote 2 (29 dic 2026), dibujadas con código (SVG 1080x1920). Todo es original: formas propias, degradados y grano.
El centro (y 285 a 1635) es lo que se ve en la publicación 4:5.
  pared_calida   pared de estuco con sol de la tarde, buganvilla, y un adulto con una niña caminando de la mano (de espaldas)
  acuarela_marco acuarela de otoño con mariposas y un marco dorado geométrico (el panel del centro queda libre para el texto)
"""
import math
import random

from escenas import _marco, W, H


# ---------------------------------------------------------------- pared cálida con dos figuras caminando
def _hoja_buganvilla(x, y, ang, tam, col):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    p1 = (x + dx * tam, y + dy * tam)
    c1 = (x + dx * tam * .45 + px * tam * .42, y + dy * tam * .45 + py * tam * .42)
    c2 = (x + dx * tam * .45 - px * tam * .42, y + dy * tam * .45 - py * tam * .42)
    return f'<path d="M{x:.1f} {y:.1f} Q{c1[0]:.1f} {c1[1]:.1f} {p1[0]:.1f} {p1[1]:.1f} Q{c2[0]:.1f} {c2[1]:.1f} {x:.1f} {y:.1f} Z" fill="{col}"/>'


def pared_calida():
    d = ('<linearGradient id="est" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#f3d49c"/><stop offset="0.5" stop-color="#ebbf80"/><stop offset="1" stop-color="#d89c58"/></linearGradient>'
         '<radialGradient id="solp" cx="0.25" cy="0.3" r="0.9"><stop offset="0" stop-color="#fff0c4" stop-opacity="0.55"/><stop offset="1" stop-color="#8a4a1c" stop-opacity="0.28"/></radialGradient>'
         '<filter id="estuco" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="4" seed="8" result="n"/>'
         '<feDiffuseLighting in="n" lighting-color="#fff2d2" surfaceScale="2.2" result="l"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>'
         '<feComposite in="l" in2="SourceGraphic" operator="in"/></filter>'
         '<linearGradient id="piso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c79a6b"/><stop offset="1" stop-color="#8f6a49"/></linearGradient>'
         '<linearGradient id="camisa" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4ecdd"/><stop offset="1" stop-color="#d9cdb8"/></linearGradient>'
         '<linearGradient id="pantalon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a6603a"/><stop offset="1" stop-color="#7f4426"/></linearGradient>'
         '<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#est)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#solp)"/>',
         f'<rect width="{W}" height="1640" filter="url(#estuco)" opacity="0.55"/>']
    # desconchados suaves
    rnd = random.Random(14)
    for _ in range(26):
        x, y = rnd.randint(0, 760), rnd.randint(300, 1550)
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(30, 120)}" ry="{rnd.randint(14, 50)}" fill="#c58a4a" opacity="{rnd.uniform(.05, .14):.2f}" filter="url(#blur14)"/>')
    # ventana con reja (derecha)
    b.append('<g>'
             '<rect x="872" y="640" width="260" height="620" fill="#d9b982"/>'
             '<rect x="896" y="670" width="200" height="560" fill="#2b1c16"/>'
             + ''.join(f'<rect x="{x}" y="670" width="9" height="560" fill="#6b4a2e"/>' for x in range(910, 1090, 34))
             + ''.join(f'<rect x="896" y="{y}" width="200" height="8" fill="#6b4a2e"/>' for y in (820, 1000))
             + '<rect x="858" y="1236" width="260" height="34" fill="#e8cf9c"/><rect x="858" y="1262" width="260" height="14" fill="#b88a52" opacity=".6"/>'
             '<rect x="896" y="670" width="200" height="560" fill="#ffd27a" opacity="0.10"/>'
             '</g>')
    # sombra de hojas sobre la pared (derecha)
    for _ in range(46):
        x, y = rnd.randint(560, 1060), rnd.randint(760, 1580)
        a = rnd.randint(-60, 60)
        b.append(f'<g transform="rotate({a} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{rnd.randint(18, 40)}" ry="{rnd.randint(7, 15)}" fill="#7a4220" opacity="{rnd.uniform(.12, .26):.2f}" filter="url(#blur6)"/></g>')
    # buganvilla arriba a la derecha
    ramas = ['<g>',
             '<path d="M1090 -20 C 980 60 900 120 800 150 C 740 168 700 180 660 220" stroke="#4d4a24" stroke-width="9" fill="none" stroke-linecap="round"/>',
             '<path d="M1090 120 C 1000 150 930 200 880 260" stroke="#4d4a24" stroke-width="6" fill="none" stroke-linecap="round"/>']
    for _ in range(46):
        x, y = rnd.randint(660, 1080), rnd.randint(-10, 300)
        ramas.append(_hoja_buganvilla(x, y, rnd.randint(20, 160), rnd.randint(34, 62), rnd.choice(['#5d6a2c', '#6f7b34', '#4a5a28', '#7e8a3a'])))
    for _ in range(40):
        x, y = rnd.randint(640, 1080), rnd.randint(0, 340)
        r = rnd.randint(7, 15)
        ramas.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rnd.choice(["#b3263e", "#9e1d36", "#c9334c", "#8e1a31"])}"/>')
        ramas.append(f'<circle cx="{x - 3}" cy="{y - 3}" r="{r * .45:.1f}" fill="#e0627a" opacity=".6"/>')
    ramas.append('</g>')
    b.append(''.join(ramas).replace('<g>', '<g filter="url(#pincel)">', 1))
    # piso empedrado
    b.append('<path d="M0 1590 C 240 1560 760 1570 1080 1546 L1080 1920 L0 1920 Z" fill="url(#piso)"/>')
    for fila, (y0, alto) in enumerate([(1590, 70), (1660, 86), (1746, 104), (1850, 120)]):
        x = -rnd.randint(0, 120)
        while x < W + 60:
            ancho = rnd.randint(120, 210) + fila * 18
            col = rnd.choice(['#b88a5c', '#a87c52', '#c09468', '#9b7048'])
            b.append(f'<rect x="{x}" y="{y0}" width="{ancho - 8}" height="{alto - 7}" rx="14" fill="{col}" opacity="0.85"/>')
            x += ancho
    b.append('<path d="M560 1560 L1080 1540 L1080 1920 L240 1920 Z" fill="#5a3418" opacity="0.18" filter="url(#blur14)"/>')
    # figuras: adulto (centro-derecha) y niña (izquierda), de espaldas y de la mano
    b.append('<g transform="translate(560 1588) scale(1.24) translate(-560 -1588)">')
    ax, ay = 650, 1588   # pies del adulto
    nx, ny = 455, 1584   # pies de la niña
    b.append(f'<ellipse cx="{(ax + nx) / 2 - 20}" cy="{ay + 16}" rx="330" ry="22" fill="#4a2810" opacity="0.38" filter="url(#blur6)"/>')
    # --- adulto
    b.append('<g filter="url(#pincel)">'
             # piernas
             f'<path d="M{ax - 52} {ay - 6} L{ax - 46} {ay - 235} L{ax + 6} {ay - 235} L{ax + 2} {ay - 6} Z" fill="url(#pantalon)"/>'
             f'<path d="M{ax + 4} {ay - 6} L{ax + 8} {ay - 235} L{ax + 66} {ay - 235} L{ax + 58} {ay - 6} Z" fill="url(#pantalon)" opacity=".92"/>'
             # sandalias
             f'<path d="M{ax - 60} {ay - 8} L{ax - 4} {ay - 8} L{ax - 6} {ay + 12} L{ax - 66} {ay + 12} Z" fill="#6b4126"/>'
             f'<path d="M{ax + 2} {ay - 8} L{ax + 64} {ay - 8} L{ax + 68} {ay + 12} L{ax} {ay + 12} Z" fill="#6b4126"/>'
             # camisa
             f'<path d="M{ax - 88} {ay - 230} C {ax - 96} {ay - 330} {ax - 84} {ay - 400} {ax - 58} {ay - 430} L{ax + 80} {ay - 430} C {ax + 108} {ay - 400} {ax + 114} {ay - 330} {ax + 104} {ay - 230} Z" fill="url(#camisa)"/>'
             f'<path d="M{ax - 70} {ay - 330} C {ax - 20} {ay - 345} {ax + 40} {ay - 345} {ax + 90} {ay - 330}" stroke="#bfae92" stroke-width="3" fill="none" opacity=".6"/>'
             # cuello y cabeza con pelo corto
             f'<rect x="{ax - 18}" y="{ay - 460}" width="42" height="40" rx="14" fill="#c98a5d"/>'
             f'<ellipse cx="{ax + 4}" cy="{ay - 495}" rx="46" ry="52" fill="#5a3825"/>'
             f'<path d="M{ax - 40} {ay - 490} C {ax - 44} {ay - 455} {ax - 28} {ay - 440} {ax + 4} {ay - 438} C {ax + 36} {ay - 440} {ax + 50} {ay - 455} {ax + 46} {ay - 490} Z" fill="#c98a5d" opacity=".0"/>'
             # brazo izquierdo (el de la niña) bajando; brazo derecho con bolso
             f'<path d="M{ax - 84} {ay - 410} C {ax - 112} {ay - 330} {ax - 126} {ay - 270} {ax - 136} {ay - 228} L{ax - 104} {ay - 222} C {ax - 96} {ay - 262} {ax - 78} {ay - 330} {ax - 52} {ay - 392} Z" fill="url(#camisa)"/>'
             f'<path d="M{ax + 98} {ay - 410} C {ax + 128} {ay - 340} {ax + 136} {ay - 290} {ax + 132} {ay - 250} L{ax + 102} {ay - 252} C {ax + 100} {ay - 296} {ax + 92} {ay - 340} {ax + 70} {ay - 394} Z" fill="url(#camisa)"/>'
             f'<rect x="{ax + 100}" y="{ay - 262}" width="34" height="30" rx="12" fill="#c98a5d"/>'
             # bolso de tela
             f'<path d="M{ax + 86} {ay - 380} C {ax + 70} {ay - 330} {ax + 66} {ay - 290} {ax + 70} {ay - 250}" stroke="#e9dcc0" stroke-width="7" fill="none"/>'
             f'<path d="M{ax + 56} {ay - 252} L{ax + 148} {ay - 252} L{ax + 140} {ay - 104} L{ax + 66} {ay - 104} Z" fill="#efe3c6"/>'
             f'<path d="M{ax + 104} {ay - 200} C {ax + 88} {ay - 186} {ax + 88} {ay - 160} {ax + 104} {ay - 148} C {ax + 120} {ay - 160} {ax + 120} {ay - 186} {ax + 104} {ay - 200} Z" fill="#a9824a" opacity=".8"/>'
             '</g>')
    # mano unida (adulto) → niña
    mx, my = ax - 136, ay - 226
    # --- niña
    b.append('<g filter="url(#pincel)">'
             f'<path d="M{nx - 22} {ny - 6} L{nx - 18} {ny - 118} L{nx + 8} {ny - 118} L{nx + 6} {ny - 6} Z" fill="#e0b08a"/>'
             f'<path d="M{nx + 12} {ny - 6} L{nx + 14} {ny - 118} L{nx + 40} {ny - 118} L{nx + 34} {ny - 6} Z" fill="#e0b08a"/>'
             f'<path d="M{nx - 28} {ny - 6} L{nx + 6} {ny - 6} L{nx + 6} {ny + 12} L{nx - 30} {ny + 12} Z" fill="#7a4a2c"/>'
             f'<path d="M{nx + 10} {ny - 6} L{nx + 44} {ny - 6} L{nx + 46} {ny + 12} L{nx + 10} {ny + 12} Z" fill="#7a4a2c"/>'
             # vestido floral
             f'<path d="M{nx - 60} {ny - 100} C {nx - 70} {ny - 170} {nx - 56} {ny - 230} {nx - 40} {ny - 252} L{nx + 66} {ny - 252} C {nx + 84} {ny - 230} {nx + 92} {ny - 170} {nx + 80} {ny - 100} Z" fill="#f4ead2"/>'
             + ''.join(f'<circle cx="{nx + rnd.randint(-48, 70)}" cy="{ny - rnd.randint(110, 240)}" r="{rnd.randint(5, 9)}" fill="{rnd.choice(["#b9824a", "#a3693a", "#cf9a5c"])}" opacity=".75"/>' for _ in range(26)) +
             # mangas
             f'<ellipse cx="{nx - 46}" cy="{ny - 244}" rx="22" ry="16" fill="#f4ead2"/><ellipse cx="{nx + 74}" cy="{ny - 244}" rx="22" ry="16" fill="#f4ead2"/>'
             # brazo hacia la mano del adulto
             f'<path d="M{nx + 84} {ny - 236} C {nx + 120} {ny - 200} {nx + 140} {ny - 176} {mx - 4} {my + 6} L{mx - 10} {my - 14} C {nx + 130} {ny - 200} {nx + 112} {ny - 226} {nx + 76} {ny - 252} Z" fill="#e0b08a"/>'
             f'<circle cx="{mx}" cy="{my - 4}" r="16" fill="#d79a6a"/>'
             f'<path d="M{nx - 62} {ny - 232} C {nx - 70} {ny - 190} {nx - 66} {ny - 160} {nx - 62} {ny - 150}" stroke="#e0b08a" stroke-width="12" fill="none" stroke-linecap="round"/>'
             # bolsita de tela
             f'<path d="M{nx - 58} {ny - 176} L{nx - 118} {ny - 176} L{nx - 112} {ny - 70} L{nx - 52} {ny - 70} Z" fill="#efe3c6"/>'
             f'<path d="M{nx - 64} {ny - 176} C {nx - 70} {ny - 220} {nx - 62} {ny - 240} {nx - 54} {ny - 244}" stroke="#e9dcc0" stroke-width="5" fill="none"/>'
             # cuello, cabeza girada hacia arriba, cola de caballo y moño
             f'<rect x="{nx - 6}" y="{ny - 282}" width="34" height="34" rx="12" fill="#e0b08a"/>'
             f'<ellipse cx="{nx + 12}" cy="{ny - 318}" rx="38" ry="42" fill="#5a3522"/>'
             f'<path d="M{nx - 14} {ny - 318} C {nx - 54} {ny - 290} {nx - 64} {ny - 240} {nx - 42} {ny - 190} C {nx - 30} {ny - 220} {nx - 28} {ny - 270} {nx - 4} {ny - 296} Z" fill="#5a3522"/>'
             f'<path d="M{nx - 12} {ny - 350} L{nx - 52} {ny - 366} L{nx - 36} {ny - 340} L{nx - 54} {ny - 322} L{nx - 12} {ny - 336} Z" fill="#fff4dc"/>'
             f'<circle cx="{nx - 14}" cy="{ny - 342}" r="7" fill="#e9d6ae"/>'
             f'<path d="M{nx + 40} {ny - 316} C {nx + 48} {ny - 296} {nx + 38} {ny - 280} {nx + 26} {ny - 272}" stroke="#e0b08a" stroke-width="8" fill="none" opacity=".9"/>'
             '</g>')
    b.append('</g>')
    return _marco(''.join(b), d, grano=0.09, semilla=12)


# ---------------------------------------------------------------- acuarela de otoño con marco dorado
def _hoja(x, y, ang, largo, ancho, col, op=.9):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    tx, ty = x + dx * largo, y + dy * largo
    c1 = (x + dx * largo * .5 + px * ancho, y + dy * largo * .5 + py * ancho)
    c2 = (x + dx * largo * .5 - px * ancho, y + dy * largo * .5 - py * ancho)
    return (f'<path d="M{x:.1f} {y:.1f} Q{c1[0]:.1f} {c1[1]:.1f} {tx:.1f} {ty:.1f} Q{c2[0]:.1f} {c2[1]:.1f} {x:.1f} {y:.1f} Z" fill="{col}" opacity="{op}"/>'
            f'<path d="M{x:.1f} {y:.1f} L{tx:.1f} {ty:.1f}" stroke="#ffffff" stroke-width="1.6" opacity=".35"/>')


def _rama(b, rnd, x0, y0, ang, n, paso, cols, tam=(46, 74)):
    x, y = x0, y0
    a = ang
    b.append(f'<path d="M{x} {y} ' + ' '.join(f'L{x + math.cos(math.radians(a)) * paso * i:.1f} {y + math.sin(math.radians(a)) * paso * i:.1f}' for i in range(1, n + 1)) + '" stroke="#6b3d2e" stroke-width="4" fill="none" opacity=".8"/>')
    for i in range(1, n + 1):
        px = x + math.cos(math.radians(a)) * paso * i
        py = y + math.sin(math.radians(a)) * paso * i
        lado = 1 if i % 2 else -1
        b.append(_hoja(px, py, a + lado * rnd.randint(32, 62), rnd.randint(*tam), rnd.randint(14, 24), rnd.choice(cols)))
    return b


def _mariposa(cx, cy, esc, rot, col1, col2):
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({esc})">'
            f'<path d="M0 0 C -30 -60 -90 -70 -100 -30 C -104 0 -60 20 0 6 Z" fill="{col1}"/>'
            f'<path d="M0 0 C 30 -60 90 -70 100 -30 C 104 0 60 20 0 6 Z" fill="{col1}"/>'
            f'<path d="M0 6 C -40 20 -70 50 -48 74 C -24 84 -6 40 0 6 Z" fill="{col2}"/>'
            f'<path d="M0 6 C 40 20 70 50 48 74 C 24 84 6 40 0 6 Z" fill="{col2}"/>'
            '<path d="M-60 -30 C -40 -40 -20 -30 -8 -10" stroke="#fff" stroke-width="2" fill="none" opacity=".5"/>'
            '<path d="M60 -30 C 40 -40 20 -30 8 -10" stroke="#fff" stroke-width="2" fill="none" opacity=".5"/>'
            '<circle cx="-62" cy="-34" r="5" fill="#fff" opacity=".55"/><circle cx="62" cy="-34" r="5" fill="#fff" opacity=".55"/>'
            '<ellipse cx="0" cy="-2" rx="5" ry="30" fill="#3a2026"/>'
            '<path d="M0 -30 C -6 -60 -22 -74 -30 -72 M0 -30 C 6 -60 22 -74 30 -72" stroke="#3a2026" stroke-width="2.4" fill="none"/>'
            '</g>')


def acuarela_marco():
    d = ('<linearGradient id="cielo2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9c6e4"/><stop offset="0.35" stop-color="#dcd0e2"/><stop offset="0.62" stop-color="#f3d5c0"/><stop offset="1" stop-color="#f7e3c8"/></linearGradient>'
         '<linearGradient id="lago" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f93c2"/><stop offset="1" stop-color="#b9bfdd"/></linearGradient>'
         '<filter id="agua" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="4" seed="21" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="34" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="1.2"/></filter>'
         '<filter id="papel2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="3" seed="3"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.36  0 0 0 0 0.28  0 0 0 0.16 0"/></filter>'
         '<radialGradient id="brillo" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fffdf5" stop-opacity="0.95"/><stop offset="1" stop-color="#fffdf5" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8cc84"/><stop offset="0.5" stop-color="#b98c35"/><stop offset="1" stop-color="#e3c473"/></linearGradient>')
    rnd = random.Random(7)
    b = [f'<rect width="{W}" height="{H}" fill="#f8efdf"/>', f'<rect width="{W}" height="{H}" fill="url(#cielo2)" filter="url(#agua)"/>']
    for (x, y, rx, ry, col, op) in [(220, 520, 340, 90, '#f6e7d6', .7), (800, 700, 320, 80, '#fbefe1', .6), (560, 960, 420, 70, '#ffffff', .35), (160, 860, 240, 60, '#e8d5e4', .5)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#agua)"/>')
    # colinas y lago
    b.append('<path d="M-40 1060 C 120 960 250 940 380 1010 C 460 1050 520 1070 560 1090 L560 1200 L-40 1200 Z" fill="#8a8fb8" opacity=".75" filter="url(#agua)"/>')
    b.append('<path d="M-40 1110 C 140 1040 300 1040 460 1100 L560 1150 L560 1240 L-40 1240 Z" fill="#a98ea6" opacity=".7" filter="url(#agua)"/>')
    b.append('<path d="M560 1010 C 700 960 860 930 1120 990 L1120 1170 L560 1170 Z" fill="#9a8fb4" opacity=".7" filter="url(#agua)"/>')
    b.append('<path d="M520 1160 L1120 1120 L1120 1330 L440 1330 Z" fill="url(#lago)" opacity=".85" filter="url(#agua)"/>')
    b.append('<path d="M600 1210 C 760 1190 900 1200 1060 1190 M560 1250 C 720 1236 860 1244 1020 1236" stroke="#fff" stroke-width="3" opacity=".4" fill="none" filter="url(#agua)"/>')
    # pastizal otoñal al frente
    for (x0, x1, col, op) in [(-40, 1120, '#c58a5b', .8), (-40, 1120, '#9e4a4d', .6)]:
        b.append(f'<path d="M{x0} 1330 C 220 1290 440 1360 640 1320 S 980 1290 {x1} 1330 L{x1} 1960 L{x0} 1960 Z" fill="{col}" opacity="{op}" filter="url(#agua)"/>')
    for _ in range(90):
        x = rnd.randint(-20, 1100)
        y = rnd.randint(1330, 1900)
        b.append(f'<path d="M{x} {y} Q{x + rnd.randint(-18, 18)} {y - rnd.randint(50, 110)} {x + rnd.randint(-30, 30)} {y - rnd.randint(90, 170)}" stroke="{rnd.choice(["#a24a45", "#c9803f", "#8d3a45", "#d9a35a"])}" stroke-width="{rnd.randint(2, 5)}" fill="none" opacity=".55"/>')
    b.append('<path d="M420 1960 C 480 1740 520 1520 560 1340 L 640 1340 C 640 1520 700 1740 800 1960 Z" fill="#f1d3ad" opacity=".75" filter="url(#agua)"/>')
    # ramas en las esquinas
    cols_r = ['#8c2f3a', '#a33a3d', '#b4552f', '#d49a4a', '#6a2c43', '#c27238']
    cols_a = ['#3f4f7a', '#5a6a97', '#2f3f68']
    cols_d = ['#d49a4a', '#e0b160', '#c98a3d', '#b4552f']
    g = []
    _rama(g, rnd, 20, 320, -62, 6, 52, cols_r)
    _rama(g, rnd, 20, 200, -50, 5, 46, cols_a, (40, 60))
    _rama(g, rnd, 1070, 260, -125, 6, 54, cols_d)
    _rama(g, rnd, 1060, 120, -118, 4, 44, cols_a, (40, 62))
    _rama(g, rnd, 10, 1700, 68, 6, 56, cols_r)
    _rama(g, rnd, 70, 1920, 64, 5, 50, cols_a, (40, 64))
    _rama(g, rnd, 1076, 1650, 112, 6, 56, cols_d)
    _rama(g, rnd, 1000, 1920, 116, 5, 50, cols_a, (40, 64))
    b.append('<g filter="url(#pincel)">' + ''.join(g) + '</g>')
    # hojas sueltas
    for _ in range(9):
        x, y = rnd.choice([(rnd.randint(40, 260), rnd.randint(380, 620)), (rnd.randint(820, 1040), rnd.randint(1500, 1700))])
        b.append(_hoja(x, y, rnd.randint(0, 359), 34, 12, rnd.choice(cols_r + cols_d), .85))
    # marco dorado geométrico y panel
    P = [(540, 360), (820, 400), (930, 560), (930, 1370), (820, 1530), (540, 1566), (260, 1530), (150, 1370), (150, 560), (260, 400)]
    pts = ' '.join(f'{x},{y}' for x, y in P)
    b.append(f'<polygon points="{pts}" fill="#fffaf0" opacity="0.66"/>')
    b.append(f'<ellipse cx="540" cy="960" rx="360" ry="520" fill="url(#brillo)" opacity=".55"/>')
    b.append(f'<polygon points="{pts}" fill="none" stroke="url(#oro)" stroke-width="5" stroke-linejoin="round"/>')
    inner = [(540, 392), (800, 428), (902, 576), (902, 1354), (800, 1500), (540, 1534), (280, 1500), (178, 1354), (178, 576), (280, 428)]
    b.append('<polygon points="' + ' '.join(f'{x},{y}' for x, y in inner) + '" fill="none" stroke="#c9a24f" stroke-width="2" opacity=".7"/>')
    for (i, j) in [(0, 3), (0, 8), (1, 5), (9, 4), (2, 6), (7, 3)]:
        pass
    b.append('<path d="M540 360 L930 560 M540 360 L150 560 M820 400 L930 1370 M260 400 L150 1370 M150 1370 L540 1566 M930 1370 L540 1566" stroke="#d6b560" stroke-width="2" opacity=".38" fill="none"/>')
    # esquinas con destellos
    for (x, y) in [(150, 560), (930, 560), (150, 1370), (930, 1370), (540, 360), (540, 1566)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="9" fill="url(#oro)"/><circle cx="{x}" cy="{y}" r="3" fill="#fff6d0"/>')
    # mariposas
    b.append(_mariposa(250, 470, .72, -18, '#a53a4a', '#7e2a3c'))
    b.append(_mariposa(172, 700, .52, 10, '#5f7bb5', '#425a96'))
    b.append(_mariposa(840, 330, .44, 20, '#b0475a', '#8a3045'))
    for _ in range(30):
        x, y = rnd.randint(30, 1050), rnd.randint(340, 1700)
        b.append(f'<circle cx="{x}" cy="{y}" r="{rnd.choice([2, 3, 4])}" fill="#d9b24a" opacity="{rnd.uniform(.4, .85):.2f}"/>')
    b.append(f'<rect width="{W}" height="{H}" filter="url(#papel2)"/>')
    return _marco(''.join(b), d, grano=0.04, semilla=6)


ESCENAS_NUEVAS = dict(pared_calida=pared_calida, acuarela_marco=acuarela_marco)
