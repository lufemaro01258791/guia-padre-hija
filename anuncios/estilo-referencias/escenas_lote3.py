# -*- coding: utf-8 -*-
"""Escenas del lote 3 (29 dic 2026, noche), dibujadas con código (SVG 1080x1920). Todo es original: formas propias, degradados y grano.
El centro (y 285 a 1635) es lo que se ve en la publicación 4:5.
  paseo_acuarela   acuarela clara: un papá y su hija caminando de espaldas por un sendero con flores (deseo de año nuevo)
  papel_gris       papel kraft gris con motas (para letra a mano en dos colores)
  panel_acuarela   panel blanco con manchas de acuarela coral y azul en las esquinas y líneas onduladas
  banca_pareja     acuarela sepia: dos ancianos en una banca, palomas, árbol
  cocina_noche     cocina oscura con luz de ventana, un banquito de madera y el escurridor con un plato
  ajedrez_grabado  arriba bloque negro (texto), abajo grabado sepia de piezas de ajedrez
  cafe_atardecer   vaso de vidrio con café frente a un atardecer entre montañas, con grano de película
"""
import math
import random

from escenas import _marco, W, H


def _hex(c):
    return c


# ---------------------------------------------------------------- 1. paseo en acuarela (papá e hija de espaldas)
def _papa(cx, fy, esc=1.0, camisa='#5b8fc6', pant='#3d6697', pelo='#3b2a22'):
    s = esc
    g = [f'<g transform="translate({cx} {fy}) scale({s})">']
    g.append('<ellipse cx="0" cy="6" rx="120" ry="12" fill="#2e4a3a" opacity="0.18"/>')
    # piernas
    g.append(f'<path d="M-40 0 L-34 -170 L-2 -170 L-2 0 Z" fill="{pant}"/>')
    g.append(f'<path d="M2 0 L2 -170 L36 -170 L42 0 Z" fill="{pant}" opacity="0.92"/>')
    g.append('<path d="M-44 4 Q-28 -14 -2 4 L-2 12 L-46 12 Z" fill="#3a2d28"/><path d="M2 4 Q28 -14 46 4 L46 12 L2 12 Z" fill="#3a2d28"/>')
    # torso (camisa de jean) y hombros
    g.append(f'<path d="M-52 -172 Q-60 -250 -42 -300 Q0 -318 44 -300 Q62 -250 52 -172 Z" fill="{camisa}"/>')
    g.append('<path d="M-2 -300 L-2 -172" stroke="#3d6697" stroke-width="3" opacity="0.5"/>')
    g.append(f'<path d="M-52 -172 Q0 -158 52 -172 L52 -190 Q0 -176 -52 -190 Z" fill="{pant}" opacity="0.35"/>')
    # brazo izquierdo (hacia la niña a la derecha) y mano
    g.append(f'<path d="M46 -290 Q76 -240 84 -190" stroke="{camisa}" stroke-width="30" stroke-linecap="round" fill="none"/>')
    g.append('<circle cx="86" cy="-176" r="13" fill="#e2b08a"/>')
    # brazo derecho
    g.append(f'<path d="M-46 -290 Q-72 -240 -66 -190" stroke="{camisa}" stroke-width="30" stroke-linecap="round" fill="none"/>')
    g.append('<circle cx="-66" cy="-176" r="13" fill="#e2b08a"/>')
    # cuello y cabeza (de espaldas: casi todo pelo)
    g.append('<rect x="-12" y="-322" width="26" height="30" rx="10" fill="#e2b08a"/>')
    g.append(f'<ellipse cx="1" cy="-346" rx="35" ry="40" fill="{pelo}"/>')
    g.append('<ellipse cx="36" cy="-345" rx="6" ry="11" fill="#e2b08a"/>')
    g.append('</g>')
    return ''.join(g)


def _nina(cx, fy, esc=1.0, vestido='#ec8a73', pelo='#6a4426'):
    s = esc
    g = [f'<g transform="translate({cx} {fy}) scale({s})">']
    g.append('<ellipse cx="0" cy="6" rx="70" ry="9" fill="#2e4a3a" opacity="0.16"/>')
    g.append('<rect x="-19" y="-82" width="12" height="80" rx="5" fill="#e6b794"/><rect x="7" y="-82" width="12" height="80" rx="5" fill="#e6b794"/>')
    g.append('<path d="M-24 -26 L-5 -26 L-5 0 L-27 0 Z" fill="#fff"/><path d="M5 -26 L24 -26 L27 0 L5 0 Z" fill="#fff"/>')
    g.append('<path d="M-27 -2 L-5 -2 L-5 8 L-30 8 Z" fill="#8c4a3a"/><path d="M5 -2 L27 -2 L30 8 L5 8 Z" fill="#8c4a3a"/>')
    g.append(f'<path d="M-34 -78 Q-14 -64 0 -66 Q16 -64 34 -78 L24 -150 L-24 -150 Z" fill="{vestido}"/>')
    g.append(f'<path d="M-24 -150 Q-30 -170 -20 -184 L20 -184 Q30 -170 24 -150 Z" fill="{vestido}"/>')
    # brazo hacia el papá (izquierda)
    g.append(f'<path d="M-22 -176 Q-52 -170 -62 -158" stroke="#e6b794" stroke-width="14" stroke-linecap="round" fill="none"/>')
    g.append('<circle cx="-64" cy="-157" r="8" fill="#e6b794"/>')
    g.append(f'<path d="M22 -176 Q40 -150 36 -122" stroke="#e6b794" stroke-width="14" stroke-linecap="round" fill="none"/>')
    g.append('<rect x="-7" y="-204" width="14" height="24" rx="6" fill="#e6b794"/>')
    # pelo largo ondulado
    g.append(f'<path d="M-28 -214 Q-36 -250 0 -252 Q36 -250 28 -214 Q40 -180 30 -140 Q20 -126 10 -146 Q4 -170 0 -176 Q-4 -170 -10 -146 Q-22 -126 -30 -140 Q-40 -180 -28 -214 Z" fill="{pelo}"/>')
    g.append('</g>')
    return ''.join(g)


def _flor(x, y, r, col='#fff', cen='#f4c542', n=7):
    p = []
    for k in range(n):
        a = k * 2 * math.pi / n
        p.append(f'<ellipse cx="{x + math.cos(a) * r * 0.9:.1f}" cy="{y + math.sin(a) * r * 0.9:.1f}" rx="{r * .5:.1f}" ry="{r * .26:.1f}" '
                 f'transform="rotate({math.degrees(a):.0f} {x + math.cos(a) * r * 0.9:.1f} {y + math.sin(a) * r * 0.9:.1f})" fill="{col}"/>')
    p.append(f'<circle cx="{x}" cy="{y}" r="{r * .3:.1f}" fill="{cen}"/>')
    return ''.join(p)


def _corazon(x, y, t, col, rot=0):
    return (f'<path transform="translate({x} {y}) rotate({rot}) scale({t})" d="M0 8 C -14 -4 -16 -16 -8 -18 C -3 -19 0 -15 0 -12 C 0 -15 3 -19 8 -18 C 16 -16 14 -4 0 8 Z" fill="{col}"/>')


def paseo_acuarela():
    d = ('<filter id="acua" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="12" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="22" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="2.2"/></filter>'
         '<filter id="suave"><feGaussianBlur stdDeviation="16"/></filter>'
         '<radialGradient id="sol3" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".95"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="cielo3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.55" stop-color="#f4f9fb"/><stop offset="1" stop-color="#eaf3ea"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo3)"/>']
    rnd = random.Random(31)
    # nubes muy suaves (azul claro)
    for (x, y, rx, ry) in [(260, 1020, 150, 30), (760, 960, 190, 36), (880, 1120, 130, 26)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#cfe4f2" opacity=".6" filter="url(#acua)"/>')
    # sol
    b.append('<circle cx="860" cy="1180" r="210" fill="url(#sol3)"/><circle cx="860" cy="1180" r="64" fill="#ffe08a" opacity=".92" filter="url(#acua)"/>')
    # árboles lejanos (manchas)
    for (x, y, r, col) in [(230, 1250, 130, '#9fcb86'), (320, 1210, 110, '#b6d99b'), (170, 1290, 100, '#86bb72'),
                           (850, 1270, 140, '#9fcb86'), (770, 1240, 100, '#b6d99b'), (940, 1300, 110, '#86bb72')]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .92}" fill="{col}" opacity=".82" filter="url(#acua)"/>')
    for (x, y) in [(235, 1400), (860, 1410)]:
        b.append(f'<rect x="{x - 9}" y="{y - 120}" width="18" height="130" fill="#8a6a4a" opacity=".75" filter="url(#acua)"/>')
    # pradera y sendero
    b.append(f'<path d="M0 1380 C 200 1340 420 1360 540 1352 S 880 1330 1080 1370 L1080 {H} L0 {H} Z" fill="#b9d98e" opacity=".85" filter="url(#acua)"/>')
    b.append(f'<path d="M0 1470 C 220 1440 420 1450 560 1446 S 860 1430 1080 1470 L1080 {H} L0 {H} Z" fill="#9ccb7a" opacity=".8" filter="url(#acua)"/>')
    b.append(f'<path d="M470 1360 C 500 1450 430 1560 300 {H} L 860 {H} C 700 1560 600 1450 600 1360 Z" fill="#f0dcae" opacity=".95" filter="url(#acua)"/>')
    # hierba y flores
    for _ in range(70):
        x, y = rnd.randint(0, 1080), rnd.randint(1400, 1700)
        if 330 < x < 800 and y < 1700:
            continue
        b.append(f'<path d="M{x} {y} q{rnd.randint(-8, 8)} -22 {rnd.randint(-5, 5)} -{rnd.randint(30, 56)}" stroke="#6fa95a" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>')
    for (x, y, r) in [(120, 1560, 24), (210, 1620, 20), (80, 1650, 18), (960, 1570, 24), (880, 1640, 20), (1010, 1650, 18), (300, 1680, 16), (790, 1690, 16)]:
        b.append(_flor(x, y, r))
    for (x, y, r) in [(160, 1500, 14), (930, 1510, 14)]:
        b.append(_flor(x, y, r, '#ffffff', '#f4c542', 6))
    # figuras
    b.append(_papa(470, 1590, 1.05))
    b.append(_nina(678, 1588, 1.0))
    # corazones azules flotando (en los bordes, lejos del texto)
    for (x, y, t, rot) in [(110, 900, 1.5, -15), (985, 1010, 1.2, 12), (170, 1090, 1.3, 10), (940, 880, 1.5, -10), (70, 1000, 0.9, 5)]:
        b.append(_corazon(x, y, t, '#2f78b3', rot))
    return _marco(''.join(b), d, grano=0.05, semilla=5)


# ---------------------------------------------------------------- 2. papel kraft gris con motas
def papel_gris():
    d = ('<filter id="fibra2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="3" seed="9"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.3  0 0 0 0 0.3  0 0 0 0 0.3  0 0 0 0.16 0"/></filter>'
         '<radialGradient id="luzg" cx="0.5" cy="0.45" r="0.85"><stop offset="0" stop-color="#ffffff" stop-opacity="0.35"/><stop offset="1" stop-color="#7a7a76" stop-opacity="0.22"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#d6d6d2"/>', f'<rect width="{W}" height="{H}" fill="url(#luzg)"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra2)"/>']
    rnd = random.Random(5)
    for _ in range(170):
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        a = rnd.uniform(0, 180)
        l = rnd.uniform(4, 22)
        b.append(f'<line x1="{x}" y1="{y}" x2="{x + l * math.cos(math.radians(a)):.1f}" y2="{y + l * math.sin(math.radians(a)):.1f}" stroke="#4a4a46" stroke-width="{rnd.uniform(.8, 2.2):.1f}" opacity="{rnd.uniform(.12, .4):.2f}" stroke-linecap="round"/>')
    return _marco(''.join(b), d, grano=0.05, semilla=14)


# ---------------------------------------------------------------- 3. panel blanco con acuarela en las esquinas
def panel_acuarela():
    d = ('<filter id="mancha" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="4" seed="21" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="70" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="3"/></filter>'
         '<filter id="fibra3" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.05 0.8" numOctaves="3" seed="3"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.4  0 0 0 0 0.36  0 0 0 0 0.32  0 0 0 0.08 0"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="#f3f1ee"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra3)"/>']
    # arriba izquierda
    b.append('<ellipse cx="60" cy="150" rx="260" ry="190" fill="#ec9a84" opacity=".85" filter="url(#mancha)"/>')
    b.append('<ellipse cx="170" cy="330" rx="190" ry="120" fill="#a9bdd4" opacity=".75" filter="url(#mancha)"/>')
    b.append('<ellipse cx="20" cy="470" rx="140" ry="130" fill="#d9a98c" opacity=".6" filter="url(#mancha)"/>')
    # abajo derecha
    b.append('<ellipse cx="1030" cy="1800" rx="320" ry="230" fill="#ec9a84" opacity=".88" filter="url(#mancha)"/>')
    b.append('<ellipse cx="900" cy="1600" rx="240" ry="150" fill="#a9bdd4" opacity=".8" filter="url(#mancha)"/>')
    b.append('<ellipse cx="1060" cy="1500" rx="150" ry="170" fill="#e8c2a6" opacity=".65" filter="url(#mancha)"/>')
    # líneas onduladas (arriba izquierda y abajo izquierda)
    def ondas(x0, y0, n, paso, amp, largo, fase):
        s = []
        for i in range(n):
            yy = y0 + i * paso
            pts = f'M{x0} {yy}'
            for k in range(1, 7):
                x = x0 + largo * k / 6
                y = yy + amp * math.sin(k * 0.9 + fase) * (1 + i * 0.05)
                pts += f' L{x:.1f} {y:.1f}'
            s.append(f'<path d="{pts}" stroke="#3a3a3a" stroke-width="1.4" fill="none" opacity=".75" stroke-linejoin="round"/>')
        return ''.join(s)
    b.append(ondas(-20, 90, 12, 9, 26, 640, .2))
    b.append(ondas(-20, 1730, 12, 9, 22, 720, 1.4))
    # panel blanco
    b.append('<rect x="140" y="250" width="800" height="1430" fill="#fdfdfc" opacity=".95"/>')
    return _marco(''.join(b), d, grano=0.05, semilla=7)


# ---------------------------------------------------------------- 4. banca con una pareja de ancianos (sepia)
def _paloma(x, y, esc=1.0, vuelo=False, flip=1, tono='#6d5744'):
    g = [f'<g transform="translate({x} {y}) scale({esc * flip} {esc})">']
    if vuelo:
        g.append(f'<path d="M-6 0 C -30 -36 -66 -30 -84 -6 C -62 -8 -40 -2 -20 10 Z" fill="#9b8368" stroke="#3f2f22" stroke-width="2"/>')
        g.append(f'<path d="M6 0 C 30 -44 66 -44 90 -20 C 64 -18 40 -4 18 10 Z" fill="#b19a7c" stroke="#3f2f22" stroke-width="2"/>')
    g.append(f'<ellipse cx="0" cy="8" rx="30" ry="17" fill="{tono}" stroke="#3f2f22" stroke-width="2"/>')
    g.append('<path d="M24 6 L56 14 L26 22 Z" fill="#8a7358" stroke="#3f2f22" stroke-width="2"/>')
    g.append('<circle cx="-26" cy="-4" r="11" fill="#8a7358" stroke="#3f2f22" stroke-width="2"/>')
    g.append('<path d="M-36 -3 L-46 0 L-36 3 Z" fill="#3f2f22"/><circle cx="-29" cy="-6" r="1.8" fill="#201810"/>')
    g.append('<path d="M-14 2 C -4 -4 10 -2 20 8" stroke="#3f2f22" stroke-width="2" fill="none"/>')
    if not vuelo:
        g.append('<path d="M-6 24 L-8 36 M6 24 L8 36" stroke="#3f2f22" stroke-width="2.5"/>')
    g.append('</g>')
    return ''.join(g)


def banca_pareja():
    d = ('<filter id="sepia" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="4" seed="17" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="26" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="1.6"/></filter>'
         '<filter id="tinta" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="6" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>'
         '<filter id="fibra4" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.04 0.9" numOctaves="3" seed="4"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.4  0 0 0 0 0.32  0 0 0 0 0.2  0 0 0 0.07 0"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="#f7f0df"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra4)"/>']
    rnd = random.Random(8)
    # fondo: arbustos y manchas sepia
    for (x, y, rx, ry, col, o) in [(520, 1200, 230, 120, '#c4a47c', .55), (700, 1160, 160, 90, '#b8946a', .5), (330, 1230, 180, 80, '#d1b48d', .5),
                                   (860, 1260, 120, 80, '#b8946a', .45), (150, 1300, 160, 70, '#d1b48d', .5), (990, 1210, 120, 100, '#c4a47c', .4)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{o}" filter="url(#sepia)"/>')
    for _ in range(26):
        x, y = rnd.randint(380, 900), rnd.randint(1110, 1290)
        b.append(f'<path d="M{x} {y} q{rnd.randint(-18, 18)} -{rnd.randint(30, 60)} {rnd.randint(-12, 12)} -{rnd.randint(50, 90)}" stroke="#7a5f43" stroke-width="2.4" fill="none" opacity=".6" filter="url(#tinta)"/>')
    # árbol (tronco) a la izquierda
    b.append('<path d="M170 1470 C 190 1330 180 1180 200 1020 L 248 1010 C 262 1160 270 1330 300 1470 Z" fill="#b99a74" opacity=".85" filter="url(#sepia)"/>')
    b.append('<path d="M200 1020 C 188 1180 196 1330 176 1470 M 232 1014 C 240 1160 246 1320 266 1466" stroke="#4f3a28" stroke-width="3" fill="none" filter="url(#tinta)"/>')
    b.append('<ellipse cx="238" cy="1475" rx="105" ry="14" fill="#7a6048" opacity=".35"/>')
    # ramas y copa de hojas (manchas sepia) que se asoman por la izquierda
    b.append('<path d="M214 1030 C 160 960 110 930 40 910 M 220 1060 C 300 980 360 950 430 940 M 226 1010 C 240 930 230 880 250 820" stroke="#5a4430" stroke-width="9" fill="none" stroke-linecap="round" filter="url(#tinta)"/>')
    for (x, y, rx, ry, col, o) in [(110, 900, 150, 90, '#a9855a', .6), (330, 920, 170, 90, '#b89466', .55), (240, 820, 150, 100, '#9d7a50', .6), (60, 1010, 100, 70, '#c4a47c', .5), (420, 1000, 120, 60, '#c4a47c', .45)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{o}" filter="url(#sepia)"/>')
    for k in range(18):
        x, y = rnd.randint(30, 460), rnd.randint(850, 1060)
        b.append(f'<path d="M{x} {y} q14 -10 26 0 q-12 12 -26 0 Z" fill="#7a5f43" opacity=".55"/>')
    # suelo: adoquines
    b.append(f'<path d="M0 1490 C 260 1470 560 1500 1080 1480 L1080 {H} L0 {H} Z" fill="#e8d7b6" opacity=".85" filter="url(#sepia)"/>')
    for k in range(5):
        y = 1580 + k * 56
        b.append(f'<path d="M0 {y} C 300 {y - 12} 700 {y + 10} 1080 {y - 4}" stroke="#a78a66" stroke-width="2" fill="none" opacity=".6"/>')
        for j in range(9):
            x = j * 130 + (k % 2) * 60
            b.append(f'<path d="M{x} {y} l16 {44}" stroke="#a78a66" stroke-width="2" opacity=".5"/>')
    # banca (de perfil, mirando a la izquierda)
    bx, by = 660, 1500
    b.append(f'<g filter="url(#tinta)">'
             f'<path d="M{bx + 20} {by - 150} L{bx + 340} {by - 320} L{bx + 350} {by - 296} L{bx + 30} {by - 126} Z" fill="#c9a27a" stroke="#3a2a1c" stroke-width="3"/>'
             f'<path d="M{bx + 30} {by - 112} L{bx + 350} {by - 282} L{bx + 358} {by - 258} L{bx + 38} {by - 88} Z" fill="#c9a27a" stroke="#3a2a1c" stroke-width="3"/>'
             f'<path d="M{bx + 40} {by - 74} L{bx + 358} {by - 244} L{bx + 364} {by - 222} L{bx + 46} {by - 50} Z" fill="#c9a27a" stroke="#3a2a1c" stroke-width="3"/>'
             f'<path d="M{bx - 160} {by - 138} L{bx + 150} {by - 138} L{bx + 150} {by - 116} L{bx - 160} {by - 116} Z" fill="#d6b38c" stroke="#3a2a1c" stroke-width="3"/>'
             f'<path d="M{bx - 150} {by - 110} L{bx + 150} {by - 110} L{bx + 150} {by - 90} L{bx - 150} {by - 90} Z" fill="#c4a07a" stroke="#3a2a1c" stroke-width="3"/>'
             f'<path d="M{bx - 130} {by - 90} C {bx - 130} {by - 40} {bx - 110} {by - 10} {bx - 96} {by} M{bx + 120} {by - 90} C {bx + 130} {by - 40} {bx + 140} {by - 10} {bx + 150} {by}" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>'
             f'<path d="M{bx + 120} {by - 250} L{bx + 150} {by - 90}" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>'
             '</g>')
    # él (gorra, abrigo) y ella (moño, bufanda), de perfil mirando a la izquierda
    def persona(px, tono, abrigo, cabeza, extra):
        return (f'<g filter="url(#tinta)" stroke="#3a2a1c" stroke-width="3" stroke-linejoin="round">'
                # pierna (muslo hacia la izquierda y pantorrilla hacia abajo)
                f'<path d="M{px + 30} {by - 150} L{px - 130} {by - 150} L{px - 130} {by - 100} L{px - 96} {by - 100} L{px - 96} {by - 118} L{px + 30} {by - 118} Z" fill="{tono}"/>'
                f'<path d="M{px - 134} {by - 124} L{px - 96} {by - 124} L{px - 92} {by - 12} L{px - 138} {by - 12} Z" fill="{tono}"/>'
                f'<path d="M{px - 146} {by - 14} Q{px - 100} {by - 26} {px - 88} {by - 10} L{px - 88} {by} L{px - 150} {by} Z" fill="#3b2a20"/>'
                # torso
                f'<path d="M{px - 24} {by - 150} C {px - 34} {by - 240} {px - 24} {by - 300} {px + 30} {by - 322} C {px + 70} {by - 322} {px + 90} {by - 260} {px + 74} {by - 150} Z" fill="{abrigo}"/>'
                # cuello y cabeza
                f'<rect x="{px + 6}" y="{by - 350}" width="30" height="40" rx="10" fill="#e3bd9a"/>'
                f'{cabeza}{extra}'
                '</g>')
    hx, hy = 520, 1500
    b.append(persona(hx, '#8a7a66', '#a68f73',
                     f'<ellipse cx="{hx + 18}" cy="{by - 376}" rx="30" ry="34" fill="#e3bd9a"/>'
                     f'<path d="M{hx - 14} {by - 380} Q{hx + 16} {by - 430} {hx + 54} {by - 392} L{hx + 52} {by - 380} Q{hx + 14} {by - 396} {hx - 14} {by - 380} Z" fill="#6b5844"/>'
                     f'<path d="M{hx - 40} {by - 382} L{hx - 8} {by - 386} L{hx - 8} {by - 376} L{hx - 40} {by - 374} Z" fill="#5a4838"/>',
                     # brazo con bolsita de semillas
                     f'<path d="M{hx + 30} {by - 300} Q{hx - 24} {by - 262} {hx - 58} {by - 204}" stroke="#a68f73" stroke-width="30" stroke-linecap="round" fill="none"/>'
                     f'<path d="M{hx - 96} {by - 204} L{hx - 54} {by - 204} L{hx - 60} {by - 150} L{hx - 92} {by - 150} Z" fill="#e6d3ae"/>'
                     f'<circle cx="{hx - 58}" cy="{by - 206}" r="11" fill="#e3bd9a"/>'))
    mx = 700
    b.append(persona(mx, '#7e6e5c', '#b79c80',
                     f'<ellipse cx="{mx + 22}" cy="{by - 374}" rx="29" ry="33" fill="#e3bd9a"/>'
                     f'<path d="M{mx - 6} {by - 386} Q{mx + 22} {by - 424} {mx + 56} {by - 392} Q{mx + 64} {by - 372} {mx + 52} {by - 350} Q{mx + 40} {by - 372} {mx + 12} {by - 380} Z" fill="#cfc4b4"/>'
                     f'<circle cx="{mx + 58}" cy="{by - 402}" r="18" fill="#cfc4b4" stroke="#3a2a1c" stroke-width="3"/>',
                     f'<path d="M{mx + 4} {by - 328} Q{mx + 38} {by - 314} {mx + 70} {by - 326} L{mx + 68} {by - 300} Q{mx + 38} {by - 290} {mx + 6} {by - 306} Z" fill="#8c6f58"/>'))
    # palomas
    for (x, y, e, v, f) in [(250, 1640, 1.2, False, 1), (380, 1700, 1.15, False, 1), (160, 1720, 1.05, False, -1), (470, 1650, 1.1, False, 1),
                            (300, 1580, 1.0, False, -1), (420, 1560, 1.05, True, 1), (120, 1580, 0.9, True, -1)]:
        b.append(f'<g filter="url(#tinta)">{_paloma(x, y, e, v, f)}</g>')
    # semillas
    for _ in range(24):
        b.append(f'<circle cx="{rnd.randint(300, 520)}" cy="{rnd.randint(1520, 1720)}" r="{rnd.uniform(1.8, 3.4):.1f}" fill="#5a4430" opacity=".6"/>')
    # salpicaduras sepia
    for (x, y, r) in [(120, 1130, 16), (180, 1090, 8), (900, 1000, 14), (950, 1090, 7), (820, 960, 6), (70, 1260, 7)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a6a48" opacity=".45" filter="url(#sepia)"/>')
    return _marco(''.join(b), d, grano=0.07, semilla=12)


# ---------------------------------------------------------------- 5. cocina de noche con banquito de madera
def cocina_noche():
    d = ('<linearGradient id="pared5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#202325"/><stop offset="1" stop-color="#2b2e30"/></linearGradient>'
         '<radialGradient id="luzv" cx="0.2" cy="0.18" r="0.9"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".42"/><stop offset="0.5" stop-color="#ffbf70" stop-opacity=".12"/><stop offset="1" stop-color="#ffbf70" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="mesa5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3a2e"/><stop offset="1" stop-color="#2c211a"/></linearGradient>'
         '<linearGradient id="madera5" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c58d55"/><stop offset="1" stop-color="#9a6a3a"/></linearGradient>'
         '<filter id="s8"><feGaussianBlur stdDeviation="10"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#pared5)"/>', f'<rect width="{W}" height="{H}" fill="url(#luzv)"/>']
    # luz de ventana sobre el piso/mesón (trapecio suave)
    b.append('<path d="M-40 1020 L560 1020 L820 1920 L120 1920 Z" fill="#ffd9a0" opacity=".08" filter="url(#s8)"/>')
    # mesón con lavaplatos
    b.append(f'<rect x="0" y="1210" width="{W}" height="26" fill="#5a4636"/><rect x="0" y="1236" width="{W}" height="{H - 1236}" fill="url(#mesa5)"/>')
    for x in (0, 360, 720):
        b.append(f'<rect x="{x}" y="1250" width="340" height="560" rx="8" fill="#241b15" stroke="#3a2c22" stroke-width="3"/><rect x="{x + 150}" y="1300" width="40" height="8" rx="4" fill="#8a7a66"/>')
    # grifo
    b.append('<g fill="none" stroke="#a8aeb2" stroke-width="22" stroke-linecap="round"><path d="M200 1210 L200 1010 Q200 940 270 940 L330 940"/></g>')
    b.append('<path d="M326 936 L350 936 L350 970 L326 970 Z" fill="#a8aeb2"/><path d="M180 1010 L190 1010" stroke="#fff" stroke-width="5" opacity=".5"/>')
    b.append('<rect x="120" y="1196" width="160" height="20" rx="8" fill="#8f9498"/>')
    # escurridor con platos
    b.append('<g transform="translate(560 1210)"><rect x="0" y="-18" width="330" height="18" rx="6" fill="#7c848a"/>')
    for i in range(5):
        x = 30 + i * 62
        b.append(f'<ellipse cx="{x + 20}" cy="-104" rx="22" ry="86" fill="#ece8df" stroke="#cfc8ba" stroke-width="3" transform="rotate({-6 + i * 3} {x + 20} -104)" opacity=".96"/>')
        b.append(f'<rect x="{x - 2}" y="-70" width="6" height="52" fill="#7c848a"/><rect x="{x + 36}" y="-70" width="6" height="52" fill="#7c848a"/>')
    b.append('<rect x="-4" y="-18" width="338" height="5" fill="#9ea6ab"/></g>')
    # esponja
    b.append('<rect x="425" y="1186" width="80" height="26" rx="8" fill="#e4c14a"/><rect x="425" y="1203" width="80" height="9" rx="4" fill="#4f8f5a"/>')
    # banquito de madera en primer plano (para que el niño alcance el lavaplatos)
    b.append('<g transform="translate(250 1410)">'
             '<path d="M0 60 L-50 380 L-20 380 L30 80 Z" fill="#7a5530"/><path d="M360 60 L410 380 L380 380 L330 80 Z" fill="#8a6038"/>'
             '<path d="M70 70 L40 380 L70 380 L100 90 Z" fill="#6c4a2a"/><path d="M290 70 L320 380 L290 380 L260 90 Z" fill="#6c4a2a"/>'
             '<rect x="-30" y="150" width="440" height="22" rx="6" fill="#8a6038"/>'
             '<path d="M-40 54 L400 54 L430 18 L-10 18 Z" fill="#d9a56a"/><rect x="-40" y="54" width="440" height="40" rx="8" fill="url(#madera5)"/>'
             '<path d="M10 36 C 120 28 240 40 380 32" stroke="#a97a48" stroke-width="3" fill="none" opacity=".7"/>'
             '<path d="M-30 18 L-40 54" stroke="#f4cf98" stroke-width="3" opacity=".6"/></g>')
    b.append('<ellipse cx="450" cy="1800" rx="330" ry="26" fill="#000" opacity=".4"/>')
    return _marco(''.join(b), d, grano=0.09, semilla=19)


# ---------------------------------------------------------------- 6. bloque negro arriba + grabado sepia de ajedrez
def _pieza_peon(x, y, esc, col):
    return (f'<g transform="translate({x} {y}) scale({esc})" fill="url(#hacha)" stroke="{col}" stroke-width="3" stroke-linejoin="round">'
            '<circle cx="0" cy="-196" r="34"/><path d="M-22 -166 Q0 -150 22 -166 L16 -140 Q50 -130 52 -90 Q40 -40 62 0 L-62 0 Q-40 -40 -52 -90 Q-50 -130 -16 -140 Z"/>'
            '<rect x="-78" y="0" width="156" height="30" rx="8"/><rect x="-62" y="-6" width="124" height="14" rx="6"/></g>')


def _pieza_alfil(x, y, esc, col):
    return (f'<g transform="translate({x} {y}) scale({esc})" fill="url(#hacha)" stroke="{col}" stroke-width="3" stroke-linejoin="round">'
            '<circle cx="0" cy="-330" r="18"/><path d="M0 -312 C 56 -270 70 -210 40 -164 L 56 -140 L-56 -140 L-40 -164 C-70 -210 -56 -270 0 -312 Z"/>'
            '<path d="M-14 -290 L26 -230" stroke="' + col + '" stroke-width="7" fill="none"/>'
            '<path d="M-44 -140 Q-30 -120 -62 -40 L-96 0 L96 0 L62 -40 Q30 -120 44 -140 Z"/>'
            '<rect x="-110" y="0" width="220" height="34" rx="8"/><rect x="-92" y="-8" width="184" height="16" rx="6"/></g>')


def _pieza_rey(x, y, esc, col):
    return (f'<g transform="translate({x} {y}) scale({esc})" fill="url(#hacha)" stroke="{col}" stroke-width="3" stroke-linejoin="round">'
            '<rect x="-9" y="-470" width="18" height="60"/><rect x="-28" y="-452" width="56" height="18"/>'
            '<path d="M-60 -400 Q-70 -340 -34 -330 L34 -330 Q70 -340 60 -400 Q30 -420 0 -400 Q-30 -420 -60 -400 Z"/>'
            '<path d="M-36 -330 L-52 -300 L52 -300 L36 -330 Z"/>'
            '<path d="M-48 -300 Q-30 -230 -66 -80 L-110 0 L110 0 L66 -80 Q30 -230 48 -300 Z"/>'
            '<rect x="-132" y="0" width="264" height="38" rx="9"/><rect x="-112" y="-8" width="224" height="18" rx="7"/></g>')


def ajedrez_grabado():
    d = ('<pattern id="hacha" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="9" height="9" fill="#d9b684"/>'
         '<line x1="0" y1="2" x2="9" y2="2" stroke="#3a2a18" stroke-width="2.6"/></pattern>'
         '<pattern id="hachb" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)"><rect width="7" height="7" fill="#8f6f45"/>'
         '<line x1="0" y1="2" x2="7" y2="2" stroke="#1d140b" stroke-width="2.4"/></pattern>'
         '<filter id="graba" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="2" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="2.5" xChannelSelector="R" yChannelSelector="G"/></filter>'
         '<radialGradient id="lamp" cx="0.5" cy="0.45" r="0.7"><stop offset="0" stop-color="#e8c58a" stop-opacity=".30"/><stop offset="1" stop-color="#e8c58a" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#241b12"/>', f'<rect y="0" width="{W}" height="860" fill="#000"/>']
    rnd = random.Random(3)
    # fondo grabado: líneas horizontales finas
    for y in range(870, H, 10):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y + rnd.randint(-2, 2)}" stroke="#3b2c1c" stroke-width="2" opacity=".55"/>')
    b.append(f'<rect y="860" width="{W}" height="{H - 860}" fill="url(#lamp)"/>')
    # tablero en perspectiva
    filas = 6
    for r in range(filas):
        y0 = 1480 + r * 60
        y1 = y0 + 60
        for c in range(-3, 9):
            # trapecio por fila: más ancho abajo
            s0 = 0.78 + r * 0.07
            s1 = 0.78 + (r + 1) * 0.07
            cx = 540
            x00, x01 = cx + (c * 150 - 600) * s0 + 0, cx + ((c + 1) * 150 - 600) * s0
            x10, x11 = cx + (c * 150 - 600) * s1, cx + ((c + 1) * 150 - 600) * s1
            fill = 'url(#hachb)' if (r + c) % 2 == 0 else '#c9a572'
            b.append(f'<path d="M{x00:.0f} {y0} L{x01:.0f} {y0} L{x11:.0f} {y1} L{x10:.0f} {y1} Z" fill="{fill}" stroke="#241b12" stroke-width="2"/>')
    # piezas (alfil al fondo, rey grande al centro-izquierda, peón delante)
    b.append('<ellipse cx="700" cy="1500" rx="150" ry="16" fill="#000" opacity=".5"/><ellipse cx="400" cy="1560" rx="190" ry="20" fill="#000" opacity=".5"/><ellipse cx="760" cy="1640" rx="110" ry="14" fill="#000" opacity=".5"/>')
    b.append(f'<g filter="url(#graba)">{_pieza_alfil(720, 1498, 1.0, "#1d140b")}{_pieza_rey(380, 1558, 1.12, "#1d140b")}{_pieza_peon(770, 1640, 0.95, "#1d140b")}</g>')
    return _marco(''.join(b), d, grano=0.10, semilla=29)


# ---------------------------------------------------------------- 7. vaso de vidrio con café frente a un atardecer
def cafe_atardecer():
    d = ('<linearGradient id="cielo7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a8a96"/><stop offset="0.22" stop-color="#8fcfd2"/><stop offset="0.38" stop-color="#e7f0d8"/>'
         '<stop offset="0.5" stop-color="#f8e27a"/><stop offset="0.62" stop-color="#e7a830"/><stop offset="0.75" stop-color="#6d7a2a"/></linearGradient>'
         '<radialGradient id="sol7" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fffbe6"/><stop offset="0.25" stop-color="#fff0a6" stop-opacity=".9"/><stop offset="1" stop-color="#ffd54a" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="vidrio" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".75"/><stop offset="0.5" stop-color="#fff6d8" stop-opacity=".25"/><stop offset="1" stop-color="#ffd27a" stop-opacity=".7"/></linearGradient>'
         '<linearGradient id="cafe7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3512"/><stop offset="1" stop-color="#1c0f06"/></linearGradient>'
         '<linearGradient id="plato7" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9b9d6"/><stop offset="1" stop-color="#7d6f93"/></linearGradient>'
         '<filter id="blur9"><feGaussianBlur stdDeviation="9"/></filter><filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo7)"/>',
         '<circle cx="540" cy="900" r="360" fill="url(#sol7)"/>', '<circle cx="540" cy="900" r="46" fill="#fffdf0"/>']
    for (x, y, w, o) in [(160, 640, 360, .35), (820, 760, 300, .3), (300, 980, 420, .3)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="22" fill="#fff6d0" opacity="{o}" filter="url(#blur9)"/>')
    # montañas lejanas y cuerno de montaña a la izquierda
    b.append('<path d="M0 1020 C 160 960 330 1010 520 990 S 860 940 1080 1000 L1080 1240 L0 1240 Z" fill="#3e5a2e" opacity=".6" filter="url(#blur3)"/>')
    b.append('<path d="M0 1100 C 200 1050 420 1090 640 1070 S 900 1050 1080 1090 L1080 1300 L0 1300 Z" fill="#24391d" opacity=".85" filter="url(#blur3)"/>')
    # baranda de madera
    b.append(f'<path d="M0 1260 L{W} 1180 L{W} 1226 L0 1316 Z" fill="#2a1d12" opacity=".92"/>')
    for x in (60, 430, 800):
        b.append(f'<path d="M{x} 1300 L{x + 26} 1300 L{x + 26} 1510 L{x} 1510 Z" fill="#2a1d12" opacity=".9"/>')
    b.append(f'<rect x="0" y="1480" width="{W}" height="{H - 1480}" fill="#20150c"/>')
    # plato grande con una galleta
    b.append('<ellipse cx="360" cy="1640" rx="520" ry="230" fill="url(#plato7)"/><ellipse cx="360" cy="1640" rx="520" ry="230" fill="none" stroke="#2c2410" stroke-width="14" opacity=".8"/>')
    b.append('<ellipse cx="360" cy="1634" rx="470" ry="200" fill="#d6c9e0" opacity=".35"/>')
    rnd = random.Random(7)
    for _ in range(60):
        b.append(f'<circle cx="{rnd.randint(-90, 790)}" cy="{rnd.randint(1500, 1800)}" r="{rnd.uniform(1.4, 3.2):.1f}" fill="#2b2336" opacity=".55"/>')
    b.append('<ellipse cx="330" cy="1760" rx="62" ry="38" fill="#5b3a1a"/><ellipse cx="330" cy="1750" rx="62" ry="36" fill="#7a4e22"/><circle cx="310" cy="1744" r="5" fill="#2a170a"/><circle cx="346" cy="1752" r="5" fill="#2a170a"/>')
    # vaso de vidrio doble pared con café
    b.append('<ellipse cx="570" cy="1562" rx="210" ry="38" fill="#000" opacity=".35" filter="url(#blur3)"/>')
    b.append('<path d="M400 1138 C 392 1260 410 1420 480 1500 C 520 1540 620 1540 660 1500 C 730 1420 748 1260 740 1138 Z" fill="url(#vidrio)" stroke="#ffe7a8" stroke-width="5"/>')
    b.append('<ellipse cx="570" cy="1138" rx="170" ry="40" fill="#fff0c0" opacity=".45" stroke="#ffe7a8" stroke-width="5"/>')
    b.append('<path d="M430 1190 C 430 1290 440 1400 500 1466 C 530 1494 612 1494 640 1466 C 700 1400 710 1290 710 1190 Z" fill="url(#cafe7)"/>')
    b.append('<ellipse cx="570" cy="1190" rx="140" ry="30" fill="#8a5a28"/><ellipse cx="570" cy="1190" rx="120" ry="22" fill="#a8742f" opacity=".6"/>')
    b.append('<path d="M440 1280 L700 1280 M446 1340 L694 1340" stroke="#000" stroke-width="22" opacity=".28"/>')
    b.append('<path d="M520 1180 C 500 1300 510 1400 540 1480" stroke="#fff6d0" stroke-width="10" opacity=".55" fill="none" stroke-linecap="round"/>')
    b.append('<path d="M742 1230 C 840 1220 876 1300 826 1380 C 800 1424 756 1430 716 1420" stroke="#ffe7a8" stroke-width="22" fill="none" stroke-linecap="round" opacity=".9"/>')
    b.append('<path d="M742 1230 C 840 1220 876 1300 826 1380 C 800 1424 756 1430 716 1420" stroke="#6b4a1a" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>')
    b.append('<ellipse cx="570" cy="1530" rx="100" ry="22" fill="#fff0c0" opacity=".5" filter="url(#blur3)"/>')
    # segundo plato (borde derecho) con un pedazo de pastel
    b.append('<ellipse cx="1010" cy="1480" rx="320" ry="120" fill="#a89cc0"/><ellipse cx="1010" cy="1480" rx="320" ry="120" fill="none" stroke="#1c1608" stroke-width="10"/>')
    b.append('<path d="M900 1440 L1010 1330 L1080 1330 L1080 1480 L960 1500 Z" fill="#6b3d1a"/><path d="M900 1440 L1010 1330 L1080 1330 L1080 1360 L930 1456 Z" fill="#e8bd6a"/>')
    return _marco(''.join(b), d, grano=0.22, semilla=33)


ESCENAS_NUEVAS = dict(paseo_acuarela=paseo_acuarela, papel_gris=papel_gris, panel_acuarela=panel_acuarela, banca_pareja=banca_pareja,
                      cocina_noche=cocina_noche, ajedrez_grabado=ajedrez_grabado, cafe_atardecer=cafe_atardecer)
