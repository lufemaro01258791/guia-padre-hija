# -*- coding: utf-8 -*-
"""Escenas del lote 3, etapa B (29 dic 2026), dibujadas con código (SVG 1080x1920). Todo original.
  objetos_boceto      objetos de antes a lápiz (teléfono, reloj, libro, carta) y flores de color
  jardin_tortuga      jardín en acuarela con una tortuga inventada (sombrero de paja y regadera)
  futbol_tinta        dibujo a tinta: botas viejas, balón rojo y dos piedras de arco en un potrero
  playa_silla         atardecer en la playa con una silla y una silueta
  finca               finca con casa blanca de teja, cascada, fogón con tetera y un perro dormido
  juguetes_infancia   balón, cometa, trompo, canicas y cuerda al caer la tarde
  personajes_terraza  dos personajes inventados (monstruo redondo y robot) jubilados en una terraza al atardecer
  columpio_pergamino  pergamino con un árbol y un columpio echado hacia atrás
El centro (y 285 a 1635) es lo que se ve en la publicación 4:5."""
import math
import random

from escenas import _marco, W, H


# ---------------------------------------------------------------- 1. objetos de antes a lápiz
def objetos_boceto():
    d = ('<filter id="lapiz" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="4" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="3.4"/></filter>'
         '<pattern id="sombra" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="2" x2="8" y2="2" stroke="#6d6a64" stroke-width="1.6" opacity=".55"/></pattern>'
         '<filter id="fibra5" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.04 0.8" numOctaves="3" seed="8"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.4  0 0 0 0 0.36  0 0 0 0 0.3  0 0 0 0.07 0"/></filter>')
    L = 'fill="none" stroke="#3e3b36" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
    b = [f'<rect width="{W}" height="{H}" fill="#f7f2e7"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra5)"/>']
    # teléfono antiguo
    tel = ['<g filter="url(#lapiz)" transform="translate(250 610) rotate(-8) scale(1.3)">',
           f'<path d="M-118 74 L-84 -6 Q0 -40 84 -6 L118 74 Z" {L} fill="url(#sombra)"/>',
           f'<circle cx="0" cy="22" r="42" {L} fill="#f7f2e7"/><circle cx="0" cy="22" r="11" {L}/>']
    for k in range(9):
        a = math.radians(k * 36 + 20)
        tel.append(f'<circle cx="{math.cos(a) * 28:.1f}" cy="{22 + math.sin(a) * 28:.1f}" r="5" {L} stroke-width="2.4"/>')
    tel.append(f'<path d="M-136 -44 Q-136 -76 -104 -76 L104 -76 Q136 -76 136 -44 L136 -30 L100 -30 L100 -50 L-100 -50 L-100 -30 L-136 -30 Z" {L} fill="url(#sombra)"/>')
    tel.append(f'<path d="M-100 -30 C -160 20 -120 90 -150 120 S -60 150 -84 74" {L} stroke-width="2.6"/></g>')
    b.append(''.join(tel))
    # reloj de bolsillo con cadena
    rel = ['<g filter="url(#lapiz)" transform="translate(840 600) rotate(10) scale(1.2)">',
           f'<circle cx="0" cy="0" r="84" {L} fill="url(#sombra)"/><circle cx="0" cy="0" r="68" {L} fill="#f7f2e7"/>',
           f'<rect x="-12" y="-106" width="24" height="22" rx="5" {L}/><circle cx="0" cy="-122" r="16" {L}/>']
    for k in range(12):
        a = math.radians(k * 30)
        rel.append(f'<line x1="{math.sin(a) * 56:.1f}" y1="{-math.cos(a) * 56:.1f}" x2="{math.sin(a) * 64:.1f}" y2="{-math.cos(a) * 64:.1f}" {L} stroke-width="3"/>')
    rel.append(f'<path d="M0 0 L0 -44 M0 0 L30 22" {L} stroke-width="4"/><circle cx="0" cy="0" r="5" fill="#3e3b36"/>')
    rel.append(f'<path d="M0 -138 C -60 -190 -120 -150 -150 -230 M0 -138 C 40 -190 100 -170 120 -250" {L} stroke-width="2.6"/></g>')
    b.append(''.join(rel))
    # libro abierto
    lib = ['<g filter="url(#lapiz)" transform="translate(270 1430) rotate(-5) scale(1.3)">',
           f'<path d="M-180 -64 Q-90 -98 0 -54 L0 66 Q-90 24 -180 56 Z" {L} fill="#f7f2e7"/>',
           f'<path d="M180 -64 Q90 -98 0 -54 L0 66 Q90 24 180 56 Z" {L} fill="#f7f2e7"/>',
           f'<path d="M-186 -58 L-186 64 Q-92 32 0 74 Q92 32 186 64 L186 -58" {L} stroke-width="2.6"/>']
    for k in range(6):
        y = -34 + k * 16
        lib.append(f'<path d="M-150 {y} Q-90 {y - 14} -22 {y + 6}" {L} stroke-width="1.8" opacity=".7"/><path d="M22 {y + 6} Q90 {y - 14} 150 {y}" {L} stroke-width="1.8" opacity=".7"/>')
    lib.append('</g>')
    b.append(''.join(lib))
    # carta con pluma
    car = ['<g filter="url(#lapiz)" transform="translate(820 1410) rotate(6) scale(1.25)">',
           f'<rect x="-128" y="-78" width="256" height="156" rx="4" {L} fill="#f7f2e7"/>',
           f'<path d="M-128 -78 L0 14 L128 -78 M-128 78 L-30 -4 M128 78 L30 -4" {L} stroke-width="2.6"/>',
           f'<path d="M-128 -78 L0 14 L128 -78 Z" {L} fill="url(#sombra)" opacity=".6"/>',
           f'<path d="M-96 150 L150 -96 L168 -78 L-78 168 Z" transform="translate(40 -10)" {L} fill="#f7f2e7"/>',
           f'<path d="M-60 168 L-90 190 L-72 150" transform="translate(40 -10)" {L} fill="#3e3b36"/></g>']
    b.append(''.join(car))
    # flores con acento de color
    fl = ['<g filter="url(#lapiz)" transform="translate(545 1560) scale(1.2)">']
    for (dx, alt, col) in [(-70, 150, '#f2b8c6'), (0, 200, '#f6d55c'), (74, 160, '#b9a3e3')]:
        fl.append(f'<path d="M{dx * .3:.0f} 40 C {dx * .5:.0f} -40 {dx} {-alt * .5:.0f} {dx} {-alt}" {L} stroke="#5a7a4a" stroke-width="4"/>')
        for k in range(8):
            a = k * math.pi / 4
            fl.append(f'<ellipse cx="{dx + math.cos(a) * 26:.1f}" cy="{-alt + math.sin(a) * 26:.1f}" rx="19" ry="11" transform="rotate({math.degrees(a):.0f} {dx + math.cos(a) * 26:.1f} {-alt + math.sin(a) * 26:.1f})" fill="{col}" stroke="#3e3b36" stroke-width="2.4"/>')
        fl.append(f'<circle cx="{dx}" cy="{-alt}" r="11" fill="#f6d55c" stroke="#3e3b36" stroke-width="2.4"/>')
    fl.append(f'<path d="M-40 -60 q-40 -30 -70 -6 q30 30 70 6 Z M30 -40 q40 -34 80 -10 q-34 34 -80 10 Z" {L} fill="#c9dcb4" stroke-width="2.6"/></g>')
    b.append(''.join(fl))
    return _marco(''.join(b), d, grano=0.05, semilla=41)


# ---------------------------------------------------------------- 2. jardín con tortuga
def _tortuga(x, y, esc=1.0):
    g = [f'<g transform="translate({x} {y}) scale({esc})">',
         '<ellipse cx="20" cy="108" rx="230" ry="20" fill="#1f3a1c" opacity=".22"/>']
    # patas
    for (px, c) in [(-100, '#6aa45d'), (60, '#6aa45d')]:
        g.append(f'<rect x="{px}" y="44" width="62" height="64" rx="26" fill="{c}" stroke="#2c5a2f" stroke-width="4"/>')
    g.append('<path d="M-168 30 L-214 14 L-170 -6 Z" fill="#78b06a" stroke="#2c5a2f" stroke-width="4"/>')
    # caparazón
    g.append('<path d="M-170 70 C -176 -90 -80 -160 10 -160 C 110 -160 190 -80 178 70 Z" fill="#5f9f58" stroke="#2c5a2f" stroke-width="5"/>')
    g.append('<path d="M-170 70 L178 70 L170 96 L-162 96 Z" fill="#ecdca4" stroke="#2c5a2f" stroke-width="4"/>')
    for (hx, hy, r) in [(0, -80, 46), (-84, -50, 40), (84, -50, 40), (-52, 6, 40), (52, 6, 40), (-122, 20, 30), (122, 20, 30)]:
        pts = ' '.join(f'{hx + r * math.cos(math.radians(60 * k + 30)):.1f},{hy + r * math.sin(math.radians(60 * k + 30)):.1f}' for k in range(6))
        g.append(f'<polygon points="{pts}" fill="#79b66a" stroke="#2c5a2f" stroke-width="3.5"/>')
    # cabeza y sombrero de paja
    g.append('<path d="M150 20 C 180 -20 230 -34 262 -8 C 286 14 268 60 222 62 C 190 64 164 52 150 20 Z" fill="#8cc46c" stroke="#2c5a2f" stroke-width="4"/>')
    g.append('<circle cx="236" cy="10" r="15" fill="#fff"/><circle cx="241" cy="11" r="7" fill="#25331f"/><circle cx="243" cy="8" r="2.4" fill="#fff"/>')
    g.append('<path d="M222 40 Q244 52 262 38" fill="none" stroke="#2c5a2f" stroke-width="4" stroke-linecap="round"/><circle cx="256" cy="26" r="3" fill="#2c5a2f"/>')
    g.append('<ellipse cx="222" cy="-30" rx="86" ry="17" fill="#e7c36a" stroke="#8a6a24" stroke-width="4"/>')
    g.append('<path d="M168 -34 C 170 -92 276 -92 278 -34 Z" fill="#f0d27e" stroke="#8a6a24" stroke-width="4"/><rect x="170" y="-52" width="106" height="14" fill="#d6573c"/>')
    # regadera
    g.append('<g transform="translate(300 40)"><rect x="0" y="0" width="64" height="58" rx="8" fill="#6e94b8" stroke="#2f4f6e" stroke-width="4"/>'
             '<path d="M64 14 L116 -16 L124 -4 L64 36 Z" fill="#6e94b8" stroke="#2f4f6e" stroke-width="4"/>'
             '<path d="M-2 10 C -34 -4 -34 50 -2 42" fill="none" stroke="#2f4f6e" stroke-width="7"/>'
             '<path d="M126 6 l12 10 M128 -2 l16 4 M124 14 l8 14" stroke="#9fd0f0" stroke-width="4" stroke-linecap="round"/></g>')
    g.append('</g>')
    return ''.join(g)


def jardin_tortuga():
    d = ('<filter id="acua6" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="6" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="20" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="1.8"/></filter>'
         '<linearGradient id="cielo6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dff0f6"/><stop offset="1" stop-color="#f6f4e4"/></linearGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo6)"/>']
    rnd = random.Random(14)
    for (x, y, rx, ry) in [(220, 300, 180, 40), (840, 420, 220, 44)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ffffff" opacity=".8" filter="url(#acua6)"/>')
    # seto lejano y árboles
    b.append('<path d="M0 1000 C 160 940 340 990 540 960 S 880 930 1080 990 L1080 1200 L0 1200 Z" fill="#6fa55a" opacity=".9" filter="url(#acua6)"/>')
    for (x, y, r, c) in [(150, 930, 130, '#4f8f4a'), (360, 900, 100, '#5ea055'), (860, 920, 140, '#4f8f4a'), (990, 960, 100, '#5ea055')]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .9}" fill="{c}" opacity=".9" filter="url(#acua6)"/>')
    b.append('<path d="M0 1120 C 240 1070 460 1110 640 1090 S 920 1080 1080 1110 L1080 1920 L0 1920 Z" fill="#8cc467" filter="url(#acua6)"/>')
    # camino de piedra
    b.append('<path d="M470 1130 C 500 1300 440 1500 250 1920 L 880 1920 C 700 1500 640 1300 640 1130 Z" fill="#ead9b0" opacity=".95" filter="url(#acua6)"/>')
    for k in range(14):
        y = 1180 + k * 56
        x = 540 + rnd.randint(-40, 40) + (k * 8 if k > 4 else 0) * (1 if k % 2 else -1)
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{34 + k * 3}" ry="{12 + k}" fill="none" stroke="#b9a37a" stroke-width="3" opacity=".7"/>')
    # flores a los lados
    cols = ['#f08aa8', '#f7d44c', '#b58be0', '#ffffff', '#f49b5a']
    for _ in range(120):
        x, y = rnd.randint(-20, 1100), rnd.randint(1130, 1900)
        if 400 - (y - 1130) * -0.2 < x < 700 + (y - 1130) * 0.2 and y < 1500:
            pass
        elif 330 < x < 760 and 1130 < y < 1900 and abs(x - 540) < 120 + (y - 1130) * 0.28:
            continue
        r = 8 + (y - 1130) / 40
        c = rnd.choice(cols)
        b.append(f'<path d="M{x} {y} L{x} {y + r * 3}" stroke="#4f8f4a" stroke-width="3.5"/>')
        for k in range(5):
            a = k * 2 * math.pi / 5
            b.append(f'<circle cx="{x + math.cos(a) * r * .8:.1f}" cy="{y + math.sin(a) * r * .8:.1f}" r="{r * .6:.1f}" fill="{c}" opacity=".92"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="{r * .38:.1f}" fill="#f2b632"/>')
    b.append(_tortuga(390, 1440, 1.15))
    return _marco(''.join(b), d, grano=0.05, semilla=23)


# ---------------------------------------------------------------- 3. potrero a tinta con balón rojo
def futbol_tinta():
    d = ('<filter id="tinta2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="9" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="3.2"/></filter>'
         '<filter id="fibra6" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.05 0.9" numOctaves="3" seed="2"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.4  0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0.07 0"/></filter>')
    I = 'stroke="#1c1a18" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"'
    b = [f'<rect width="{W}" height="{H}" fill="#f6f1e4"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra6)"/>']
    rnd = random.Random(12)
    # horizonte con casas y árboles a línea
    b.append(f'<g filter="url(#tinta2)" fill="none" {I}>'
             '<path d="M0 1180 C 200 1170 420 1186 620 1176 S 900 1170 1080 1182"/>'
             '<path d="M80 1176 L80 1090 L160 1040 L240 1090 L240 1176 M120 1176 L120 1130 L170 1130 L170 1176" stroke-width="3.6"/>'
             '<path d="M880 1176 C 870 1100 900 1050 940 1046 C 990 1050 1010 1110 990 1176" stroke-width="3.6"/><path d="M936 1176 L936 1110" stroke-width="3.6"/>'
             '<path d="M330 1176 C 320 1130 350 1100 380 1110 C 410 1100 430 1140 420 1176" stroke-width="3.2"/></g>')
    # hierba a rayas en el suelo
    for _ in range(190):
        x, y = rnd.randint(0, W), rnd.randint(1200, 1900)
        h = rnd.randint(14, 34) + (y - 1200) / 28
        b.append(f'<path d="M{x} {y} q{rnd.randint(-5, 5)} -{h * .6:.0f} {rnd.randint(-8, 8)} -{h:.0f}" stroke="#1c1a18" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".7"/>')
    # arco de dos piedras
    for (cx, w, h) in [(330, 80, 64), (690, 86, 70)]:
        b.append(f'<g filter="url(#tinta2)"><path d="M{cx - w} 1260 C {cx - w} 1190 {cx + w} 1190 {cx + w} 1260 Z" fill="#fbf8ee" {I}/>'
                 f'<path d="M{cx - w + 20} 1240 q22 -20 50 -14" fill="none" {I} stroke-width="2.6"/></g>')
    b.append('<path d="M386 1248 C 480 1262 560 1262 640 1250" stroke="#1c1a18" stroke-width="2.4" fill="none" stroke-dasharray="4 14" stroke-linecap="round"/>')
    # botas viejas
    def bota(x, y, sx, esc=1.0):
        return (f'<g transform="translate({x} {y}) scale({sx * esc} {esc})" filter="url(#tinta2)">'
                f'<path d="M-124 -22 L-128 -124 Q-130 -176 -92 -180 L-30 -184 Q-16 -184 -12 -166 Q-4 -120 40 -100 Q96 -84 138 -60 Q158 -48 158 -22 Z" fill="#fbf8ee" {I}/>'
                f'<path d="M-30 -184 Q-6 -218 20 -198 L-2 -150 Z" fill="#fbf8ee" {I} stroke-width="3.6"/>'
                f'<path d="M-4 -150 L38 -122 M6 -128 L56 -106 M20 -110 L74 -92" fill="none" {I} stroke-width="3.4"/>'
                f'<path d="M-126 -22 L162 -22 L164 6 L-126 6 Z" fill="#1c1a18"/>'
                f'<path d="M-100 -96 Q-70 -110 -44 -96 M-124 -60 L-90 -60" fill="none" {I} stroke-width="3"/>'
                '<path d="M-106 6 l0 15 M-62 6 l0 15 M-18 6 l0 15 M30 6 l0 15 M76 6 l0 15 M122 6 l0 15" fill="none" stroke="#1c1a18" stroke-width="10" stroke-linecap="round"/></g>')
    b.append(bota(250, 1545, 1, 1.1))
    b.append(bota(840, 1590, -1, 1.0))
    # balón rojo
    cx, cy, r = 560, 1430, 112
    b.append(f'<g filter="url(#tinta2)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#d4262c" {I}/>'
             f'<polygon points="{cx},{cy - 40} {cx + 38},{cy - 12} {cx + 24},{cy + 32} {cx - 24},{cy + 32} {cx - 38},{cy - 12}" fill="#fbf8ee" {I} stroke-width="4"/>'
             f'<path d="M{cx},{cy - 40} L{cx},{cy - r + 6} M{cx + 38},{cy - 12} L{cx + r - 10},{cy - 30} M{cx + 24},{cy + 32} L{cx + 52},{cy + r - 22} M{cx - 24},{cy + 32} L{cx - 52},{cy + r - 22} M{cx - 38},{cy - 12} L{cx - r + 10},{cy - 30}" fill="none" {I} stroke-width="3.6"/>'
             f'<path d="M{cx - 70} {cy - 70} q30 -30 70 -34" fill="none" stroke="#fbf8ee" stroke-width="7" stroke-linecap="round" opacity=".8"/></g>')
    b.append(f'<ellipse cx="{cx}" cy="{cy + r + 12}" rx="{r * .9}" ry="14" fill="#1c1a18" opacity=".18"/>')
    return _marco(''.join(b), d, grano=0.06, semilla=27)


# ---------------------------------------------------------------- 4. playa al atardecer con silla y silueta
def playa_silla():
    d = ('<linearGradient id="cielo8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d2557"/><stop offset="0.25" stop-color="#7a3a7e"/><stop offset="0.45" stop-color="#d9566b"/>'
         '<stop offset="0.58" stop-color="#f58f46"/><stop offset="0.66" stop-color="#ffd36a"/></linearGradient>'
         '<linearGradient id="mar8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f5a04c"/><stop offset="0.35" stop-color="#b85a63"/><stop offset="1" stop-color="#2d2a52"/></linearGradient>'
         '<linearGradient id="arena8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4332"/><stop offset="1" stop-color="#241713"/></linearGradient>'
         '<radialGradient id="sol8" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff3b0"/><stop offset="0.3" stop-color="#ffd36a" stop-opacity=".85"/><stop offset="1" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>'
         '<filter id="bl8"><feGaussianBlur stdDeviation="6"/></filter>')
    hz = 1210
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo8)"/>', f'<circle cx="560" cy="{hz}" r="380" fill="url(#sol8)"/>',
         f'<path d="M450 {hz} A110 110 0 0 1 670 {hz} Z" fill="#fff1b0"/>']
    for (x, y, w, o) in [(160, 760, 340, .35), (860, 640, 300, .3), (330, 960, 260, .3), (820, 1000, 240, .3)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="20" fill="#ffd9a0" opacity="{o}" filter="url(#bl8)"/>')
    b.append(f'<path d="M0 {hz} L0 {hz - 40} Q140 {hz - 90} 260 {hz - 30} Q340 {hz - 10} 400 {hz} Z" fill="#3a2640" opacity=".9"/>')
    b.append(f'<rect x="0" y="{hz}" width="{W}" height="300" fill="url(#mar8)"/>')
    rnd = random.Random(3)
    for k in range(34):
        y = hz + 6 + k * 8.5
        w = 30 + k * 6
        b.append(f'<rect x="{560 - w / 2 + rnd.randint(-18, 18)}" y="{y}" width="{w}" height="3.6" rx="2" fill="#ffe7a0" opacity="{max(.12, .8 - k * .02):.2f}"/>')
    for k in range(10):
        y = hz + 20 + k * 30
        b.append(f'<path d="M0 {y} Q270 {y - 6} 540 {y} T1080 {y}" stroke="#fff" stroke-width="2" fill="none" opacity=".12"/>')
    b.append(f'<path d="M0 1500 C 220 1470 420 1500 640 1486 S 920 1470 1080 1490 L1080 {H} L0 {H} Z" fill="url(#arena8)"/>')
    b.append('<path d="M0 1500 C 220 1470 420 1500 640 1486 S 920 1470 1080 1490" stroke="#f1c690" stroke-width="5" fill="none" opacity=".5"/>')
    # silla de playa con una persona sentada (silueta)
    s = '#140c12'
    b.append(f'<g fill="{s}" stroke="{s}" stroke-linejoin="round" stroke-linecap="round" transform="translate(360 1560)">'
             '<path d="M-150 0 L-170 -140 L-130 -150 L-100 -40 Z M-100 -40 L60 -44 L80 6 L-96 6 Z" stroke-width="6"/>'
             '<path d="M-150 -146 L-186 -20 M-90 -44 L-120 90 M50 -44 L86 90" fill="none" stroke-width="10"/>'
             '<circle cx="-92" cy="-250" r="34"/><path d="M-120 -214 C -150 -190 -150 -120 -130 -62 L-80 -62 L-60 -150 C -60 -190 -80 -216 -92 -216 Z"/>'
             '<path d="M-110 -60 L30 -60 L96 -32 L100 -6 L26 -26 L-100 -26 Z" stroke-width="12"/>'
             '<path d="M-80 -170 L-18 -130 L12 -142" fill="none" stroke-width="22"/></g>')
    for (x, y, e) in [(300, 640, 1.0), (390, 590, .8), (210, 700, .7)]:
        b.append(f'<path d="M{x - 26 * e} {y} q{26 * e} {-18 * e} {26 * e} 0 q{26 * e} {-18 * e} {26 * e} 0" stroke="#140c12" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>')
    return _marco(''.join(b), d, grano=0.11, semilla=37)


# ---------------------------------------------------------------- 5. finca
def finca():
    d = ('<linearGradient id="cielo9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a86bb"/><stop offset="0.35" stop-color="#8ec8e6"/><stop offset="0.6" stop-color="#dff0f2"/></linearGradient>'
         '<linearGradient id="agua9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe9f2"/></linearGradient>'
         '<filter id="bl9"><feGaussianBlur stdDeviation="9"/></filter><filter id="bl2"><feGaussianBlur stdDeviation="2"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo9)"/>']
    for (x, y, rx) in [(200, 480, 230), (800, 620, 260), (520, 820, 200)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#fff" opacity=".7" filter="url(#bl9)"/>')
    # montañas
    b.append('<path d="M0 1000 C 140 900 260 920 380 880 S 600 860 700 900 S 900 940 1080 880 L1080 1300 L0 1300 Z" fill="#5f8fa5" opacity=".85"/>')
    b.append('<path d="M0 1060 C 180 990 320 1010 460 980 S 760 990 1080 960 L1080 1300 L0 1300 Z" fill="#4c7f6a"/>')
    # cascada sobre un peñasco
    b.append('<path d="M700 920 C 730 880 840 870 900 900 C 980 930 1010 990 1020 1100 L1020 1300 L690 1300 Z" fill="#6b6a5a"/>')
    b.append('<path d="M780 930 L830 930 L850 1230 L760 1230 Z" fill="url(#agua9)" opacity=".95"/>')
    for k in range(7):
        x = 786 + k * 8
        b.append(f'<line x1="{x}" y1="940" x2="{x + (k - 3) * 3}" y2="1220" stroke="#b9dbe8" stroke-width="2.4" opacity=".7"/>')
    b.append('<ellipse cx="806" cy="1240" rx="96" ry="26" fill="#ffffff" opacity=".8" filter="url(#bl2)"/>')
    b.append('<path d="M760 1250 C 640 1290 520 1260 380 1330 L 380 1360 C 560 1310 700 1330 860 1290 Z" fill="#9fd0e0" opacity=".9"/>')
    # lomas
    b.append('<path d="M0 1180 C 200 1120 380 1150 560 1130 S 900 1110 1080 1150 L1080 1500 L0 1500 Z" fill="#6aa857"/>')
    b.append('<path d="M0 1300 C 240 1250 460 1280 700 1260 S 960 1250 1080 1280 L1080 1920 L0 1920 Z" fill="#82bc5e"/>')
    # árboles / platanales a la izquierda
    for (x, y, e) in [(120, 1380, 1.2), (260, 1330, 1.0), (60, 1480, 1.0)]:
        b.append(f'<g transform="translate({x} {y}) scale({e})"><rect x="-8" y="-20" width="16" height="170" fill="#7a5a3a"/>')
        for a in (-70, -35, 0, 35, 70):
            b.append(f'<path d="M0 -20 C {a * 1.4:.0f} {-60 - abs(a) * .2:.0f} {a * 2.6:.0f} {-40 + abs(a) * .5:.0f} {a * 3:.0f} {10 + abs(a) * .8:.0f} C {a * 2:.0f} {-10 + abs(a) * .3:.0f} {a * 1:.0f} -20 0 -20 Z" fill="#3f8f3f" stroke="#2a6a2c" stroke-width="3"/>')
        b.append('</g>')
    # casa blanca con teja
    hx, hy = 520, 1500
    b.append(f'<g transform="translate({hx} {hy})">'
             '<rect x="0" y="-190" width="420" height="190" fill="#fbf7ee" stroke="#b9ad98" stroke-width="3"/>'
             '<path d="M-36 -186 L60 -290 L360 -290 L456 -186 Z" fill="#c55a37" stroke="#8a3a22" stroke-width="4"/>'
             + ''.join(f'<path d="M{-30 + k * 10} {-190 - k * 0:.0f} L{58 + k * 3} -288" stroke="#a34527" stroke-width="2.4" opacity=".6"/>' for k in range(0, 40, 4)) +
             '<rect x="170" y="-136" width="76" height="136" rx="4" fill="#7a4a2a" stroke="#4e2e18" stroke-width="3"/><circle cx="234" cy="-70" r="5" fill="#f1cf7a"/>'
             '<rect x="46" y="-138" width="82" height="74" fill="#cfe6ee" stroke="#4e8f4a" stroke-width="8"/><path d="M87 -138 L87 -64 M46 -101 L128 -101" stroke="#4e8f4a" stroke-width="4"/>'
             '<rect x="292" y="-138" width="82" height="74" fill="#cfe6ee" stroke="#4e8f4a" stroke-width="8"/><path d="M333 -138 L333 -64 M292 -101 L374 -101" stroke="#4e8f4a" stroke-width="4"/>'
             '<rect x="-30" y="-12" width="480" height="14" fill="#a88a64"/>'
             '<path d="M-10 -190 L-10 0 M440 -190 L440 0" stroke="#8a6a44" stroke-width="12"/></g>')
    # fogón con tetera
    fx, fy = 150, 1590
    b.append(f'<g transform="translate({fx} {fy})">'
             '<path d="M-120 0 L-100 -110 L100 -110 L120 0 Z" fill="#b76a45" stroke="#6a3a22" stroke-width="5"/>'
             '<path d="M-100 -110 L-100 -126 L100 -126 L100 -110 Z" fill="#8a4a2e"/>'
             '<path d="M-60 0 L-50 -64 L50 -64 L60 0 Z" fill="#1a0f0a"/><path d="M-30 -8 C -30 -40 -4 -40 0 -62 C 6 -38 30 -40 30 -8 Z" fill="#f58a2c"/><path d="M-14 -8 C -14 -26 0 -26 0 -40 C 6 -24 16 -26 14 -8 Z" fill="#ffd36a"/>'
             '<path d="M-52 -126 C -52 -190 52 -190 52 -126 Z" fill="#3f6f9f" stroke="#1f3f66" stroke-width="5"/>'
             '<path d="M52 -150 L96 -186 L104 -172 L56 -130 Z" fill="#3f6f9f" stroke="#1f3f66" stroke-width="5"/><path d="M-52 -150 C -100 -170 -100 -126 -52 -136" fill="none" stroke="#1f3f66" stroke-width="8"/>'
             '<rect x="-16" y="-198" width="32" height="14" rx="6" fill="#1f3f66"/>'
             '<path d="M-10 -210 C -40 -250 10 -270 -14 -320 M14 -214 C 44 -254 0 -280 24 -330" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".6" filter="url(#bl2)"/>'
             '<path d="M-150 0 L-60 -16 M-146 -16 L-62 4" stroke="#6b4a2a" stroke-width="12" stroke-linecap="round"/></g>')
    # perro dormido
    b.append('<g transform="translate(760 1560) scale(.9)"><ellipse cx="10" cy="40" rx="150" ry="20" fill="#2f4a1f" opacity=".25"/>'
             '<ellipse cx="0" cy="0" rx="120" ry="52" fill="#c89a62" stroke="#6a4a26" stroke-width="4"/>'
             '<ellipse cx="-86" cy="6" rx="50" ry="40" fill="#d9ae78" stroke="#6a4a26" stroke-width="4"/>'
             '<path d="M-110 -26 C -140 -46 -150 -6 -126 10 Z" fill="#6a4a26"/><path d="M-96 8 q12 8 24 0" fill="none" stroke="#3a2412" stroke-width="3.4" stroke-linecap="round"/>'
             '<ellipse cx="-124" cy="12" rx="8" ry="6" fill="#2a1a0e"/>'
             '<path d="M104 -10 C 150 -50 190 -20 160 20" fill="none" stroke="#c89a62" stroke-width="22" stroke-linecap="round"/>'
             '<text x="-20" y="-70" font-size="40" fill="#fff" font-family="Poppins" opacity=".9">z</text><text x="12" y="-98" font-size="30" fill="#fff" font-family="Poppins" opacity=".7">z</text></g>')
    return _marco(''.join(b), d, grano=0.05, semilla=44)


# ---------------------------------------------------------------- 6. objetos de la infancia al caer la tarde
def juguetes_infancia():
    d = ('<linearGradient id="cielo10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7b266"/><stop offset="0.5" stop-color="#f89a5a"/><stop offset="0.72" stop-color="#e3694a"/></linearGradient>'
         '<linearGradient id="suelo10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a52"/><stop offset="1" stop-color="#6a4129"/></linearGradient>'
         '<radialGradient id="sol10" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff2b0"/><stop offset="0.35" stop-color="#ffd36a" stop-opacity=".8"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
         '<filter id="bl10"><feGaussianBlur stdDeviation="5"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo10)"/>', '<circle cx="300" cy="1200" r="360" fill="url(#sol10)"/>',
         '<path d="M0 1280 C 200 1250 420 1270 620 1255 S 900 1250 1080 1270 L1080 1920 L0 1920 Z" fill="url(#suelo10)"/>']
    b.append('<g fill="#6a3a2a" opacity=".7"><path d="M740 1262 C 740 1190 780 1150 820 1150 C 870 1150 900 1200 900 1262 Z"/><rect x="814" y="1250" width="10" height="20"/>'
             '<path d="M900 1262 C 900 1210 940 1180 975 1182 C 1020 1186 1040 1230 1040 1262 Z"/></g>')
    # cometa
    b.append('<g transform="translate(800 780) rotate(18)"><path d="M0 -150 L90 0 L0 190 L-90 0 Z" fill="#e8483a" stroke="#7a1f18" stroke-width="5"/>'
             '<path d="M0 -150 L0 190 M-90 0 L90 0" stroke="#7a1f18" stroke-width="4"/><path d="M0 -150 L90 0 L0 0 Z" fill="#f7d24a"/><path d="M0 190 L-90 0 L0 0 Z" fill="#2f7ab8"/>'
             '<path d="M0 190 C 40 250 -40 290 10 340 C 40 380 -20 410 20 450" fill="none" stroke="#7a1f18" stroke-width="5"/>'
             '<path d="M-14 250 l28 0 -14 -18 Z M-4 330 l28 0 -14 -18 Z" fill="#f7d24a" stroke="#7a1f18" stroke-width="3"/></g>')
    b.append('<path d="M840 1020 C 800 1140 640 1180 520 1330" fill="none" stroke="#fbe3b0" stroke-width="3" opacity=".8"/>')
    # balón de goma a rayas
    b.append('<g transform="translate(270 1430)"><ellipse cx="10" cy="118" rx="120" ry="18" fill="#2a160e" opacity=".35"/>'
             '<circle r="112" fill="#e8483a" stroke="#7a1f18" stroke-width="5"/><path d="M-112 0 A112 112 0 0 1 112 0" fill="none"/>'
             '<path d="M-100 -50 Q0 -20 100 -50 L110 -10 Q0 20 -110 -10 Z" fill="#fbe9b8"/><path d="M-108 24 Q0 54 108 24 L98 64 Q0 92 -98 64 Z" fill="#2f7ab8"/>'
             '<circle r="112" fill="none" stroke="#7a1f18" stroke-width="5"/><path d="M-70 -78 q30 -30 70 -34" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/></g>')
    # trompo
    b.append('<g transform="translate(590 1450)"><ellipse cx="0" cy="104" rx="70" ry="12" fill="#2a160e" opacity=".35"/>'
             '<path d="M-84 -90 C -86 -20 -40 52 0 104 C 40 52 86 -20 84 -90 Z" fill="#f7d24a" stroke="#7a4a10" stroke-width="5"/>'
             '<path d="M-84 -90 Q0 -130 84 -90 Q0 -60 -84 -90 Z" fill="#e8483a" stroke="#7a1f18" stroke-width="5"/>'
             '<path d="M-72 -40 Q0 -10 72 -40 M-56 4 Q0 32 56 4 M-34 46 Q0 64 34 46" fill="none" stroke="#2f7ab8" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M0 -118 L0 -150" stroke="#7a4a10" stroke-width="14" stroke-linecap="round"/><path d="M0 104 L0 118" stroke="#333" stroke-width="8" stroke-linecap="round"/>'
             '<path d="M70 -60 C 150 -40 160 20 120 70 S 60 120 150 140" fill="none" stroke="#fbe3b0" stroke-width="4"/></g>')
    # canicas
    mar = [(0, 0, '#2f7ab8'), (60, -10, '#e8483a'), (30, 52, '#4fa85a'), (100, 40, '#f7d24a'), (-40, 56, '#a05ac8'), (-18, -50, '#f58a3c')]
    c = ['<g transform="translate(850 1510)"><ellipse cx="30" cy="80" rx="140" ry="16" fill="#2a160e" opacity=".3"/>']
    for (x, y, col) in mar:
        c.append(f'<circle cx="{x}" cy="{y}" r="32" fill="{col}" stroke="#33200f" stroke-width="3"/><path d="M{x - 18} {y} q18 -22 36 0 q-18 22 -36 0" fill="#fff" opacity=".55"/><circle cx="{x - 10}" cy="{y - 12}" r="6" fill="#fff" opacity=".85"/>')
    c.append('</g>')
    b.append(''.join(c))
    # cuerda de saltar
    b.append('<path d="M180 1680 C 300 1790 520 1790 700 1690" fill="none" stroke="#fbe3b0" stroke-width="10" stroke-linecap="round"/>'
             '<rect x="150" y="1640" width="46" height="90" rx="12" fill="#a05a2a" stroke="#4e2a12" stroke-width="4" transform="rotate(-14 173 1685)"/>'
             '<rect x="690" y="1620" width="46" height="90" rx="12" fill="#a05a2a" stroke="#4e2a12" stroke-width="4" transform="rotate(16 713 1665)"/>')
    return _marco(''.join(b), d, grano=0.1, semilla=48)


# ---------------------------------------------------------------- 7. dos personajes inventados en una terraza
def personajes_terraza():
    d = ('<linearGradient id="cielo11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2a5e"/><stop offset="0.3" stop-color="#6b3f86"/><stop offset="0.5" stop-color="#d8647a"/><stop offset="0.65" stop-color="#ffb35a"/></linearGradient>'
         '<radialGradient id="sol11" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff0b0"/><stop offset="0.4" stop-color="#ffc765" stop-opacity=".7"/><stop offset="1" stop-color="#ff9a5a" stop-opacity="0"/></radialGradient>'
         '<filter id="bl11"><feGaussianBlur stdDeviation="14"/></filter><filter id="bl3"><feGaussianBlur stdDeviation="3"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo11)"/>', '<circle cx="540" cy="1130" r="420" fill="url(#sol11)"/>']
    rnd = random.Random(4)
    # ciudad a lo lejos
    x = 0
    sil = ['<path d="M0 1260 ']
    while x < W:
        w = rnd.randint(50, 120)
        h = rnd.randint(60, 230)
        sil.append(f'L{x} {1260 - h} L{x + w} {1260 - h} ')
        x += w
    sil.append('L1080 1260 Z" fill="#32244f" opacity=".9"/>')
    b.append(''.join(sil))
    for _ in range(40):
        b.append(f'<rect x="{rnd.randint(10, 1060)}" y="{rnd.randint(1060, 1240)}" width="6" height="8" fill="#ffd36a" opacity=".7"/>')
    # piso y baranda
    b.append(f'<rect x="0" y="1260" width="{W}" height="{H - 1260}" fill="#3b2a3a"/>')
    b.append('<rect x="0" y="1240" width="1080" height="26" fill="#241626"/>')
    for k in range(18):
        b.append(f'<rect x="{k * 64 + 10}" y="1160" width="12" height="96" fill="#241626"/>')
    b.append('<rect x="0" y="1150" width="1080" height="18" fill="#241626"/>')
    # luces colgantes
    b.append('<path d="M0 380 C 270 470 540 470 1080 360" fill="none" stroke="#150c18" stroke-width="3"/>')
    for k in range(16):
        t = k / 15
        px = t * 1080
        py = 380 + math.sin(t * math.pi) * 90 - t * 20
        b.append(f'<circle cx="{px:.0f}" cy="{py + 10:.0f}" r="26" fill="#ffd36a" opacity=".35" filter="url(#bl3)"/><circle cx="{px:.0f}" cy="{py + 10:.0f}" r="9" fill="#fff0b0"/>')
    # mesa
    b.append('<g transform="translate(540 1440)"><ellipse cx="0" cy="150" rx="200" ry="22" fill="#000" opacity=".3"/>'
             '<rect x="-150" y="0" width="300" height="20" rx="8" fill="#8a5a3a"/><rect x="-14" y="20" width="28" height="130" fill="#6a4228"/>'
             '<path d="M-92 0 L-84 -52 L-36 -52 L-28 0 Z" fill="#f2e6cf" stroke="#6a4228" stroke-width="3"/><path d="M28 0 L36 -52 L84 -52 L92 0 Z" fill="#f2e6cf" stroke="#6a4228" stroke-width="3"/>'
             '<path d="M-64 -60 q-10 -24 4 -44 M60 -60 q-10 -24 4 -44" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".5"/></g>')
    # monstruo redondo, morado, jubilado: lentes, moño y bastón
    b.append('<g transform="translate(290 1390)"><ellipse cx="0" cy="190" rx="180" ry="24" fill="#000" opacity=".3"/>'
             '<path d="M-150 130 C -190 -40 -120 -170 0 -170 C 120 -170 190 -40 150 130 Z" fill="#8a5cc8" stroke="#3f2478" stroke-width="6"/>'
             '<path d="M-60 -168 L-74 -226 L-30 -176 Z M60 -168 L74 -226 L30 -176 Z" fill="#f2e6cf" stroke="#3f2478" stroke-width="5"/>'
             '<circle cx="-48" cy="-58" r="42" fill="#fff" stroke="#3f2478" stroke-width="5"/><circle cx="52" cy="-58" r="42" fill="#fff" stroke="#3f2478" stroke-width="5"/>'
             '<circle cx="-40" cy="-54" r="16" fill="#2a1a4a"/><circle cx="58" cy="-54" r="16" fill="#2a1a4a"/>'
             '<circle cx="-48" cy="-58" r="52" fill="none" stroke="#2a1a4a" stroke-width="6"/><circle cx="52" cy="-58" r="52" fill="none" stroke="#2a1a4a" stroke-width="6"/><path d="M4 -58 L-0 -58" stroke="#2a1a4a" stroke-width="6"/>'
             '<path d="M-86 -112 q36 -22 70 -4 M16 -116 q34 -18 70 4" fill="none" stroke="#f2e6cf" stroke-width="8" stroke-linecap="round"/>'
             '<path d="M-44 28 Q0 64 46 28" fill="none" stroke="#2a1a4a" stroke-width="7" stroke-linecap="round"/>'
             '<path d="M-36 96 L36 96 L22 128 L-22 128 Z" fill="#e8483a" stroke="#7a1f18" stroke-width="4"/><circle cx="0" cy="112" r="10" fill="#7a1f18"/>'
             '<path d="M150 30 L150 190" stroke="#6a4228" stroke-width="12" stroke-linecap="round"/><path d="M150 30 C 150 0 196 0 196 30" fill="none" stroke="#6a4228" stroke-width="12" stroke-linecap="round"/></g>')
    # robot jubilado: gorra, bufanda
    b.append('<g transform="translate(800 1390)"><ellipse cx="0" cy="190" rx="170" ry="24" fill="#000" opacity=".3"/>'
             '<rect x="-96" y="-30" width="192" height="170" rx="26" fill="#8fb4cf" stroke="#2f4f6e" stroke-width="6"/>'
             '<rect x="-80" y="-170" width="160" height="124" rx="26" fill="#a9c8dd" stroke="#2f4f6e" stroke-width="6"/>'
             '<circle cx="-38" cy="-112" r="26" fill="#fff3b0" stroke="#2f4f6e" stroke-width="5"/><circle cx="38" cy="-112" r="26" fill="#fff3b0" stroke="#2f4f6e" stroke-width="5"/>'
             '<circle cx="-34" cy="-110" r="10" fill="#2f4f6e"/><circle cx="42" cy="-110" r="10" fill="#2f4f6e"/>'
             '<path d="M-34 -70 Q0 -50 34 -70" fill="none" stroke="#2f4f6e" stroke-width="6" stroke-linecap="round"/>'
             '<path d="M0 -170 L0 -214" stroke="#2f4f6e" stroke-width="7"/><circle cx="0" cy="-222" r="14" fill="#e8483a" stroke="#2f4f6e" stroke-width="4"/>'
             '<path d="M-92 -160 C -80 -208 80 -208 92 -160 Z" fill="#6a4228" stroke="#3a2412" stroke-width="5"/><path d="M60 -164 L130 -154 L120 -140 L56 -146 Z" fill="#3a2412"/>'
             '<path d="M-84 -26 Q0 4 84 -26 L84 4 Q0 34 -84 4 Z" fill="#e8483a" stroke="#7a1f18" stroke-width="4"/><path d="M40 4 L52 64 L82 56 L66 4 Z" fill="#e8483a" stroke="#7a1f18" stroke-width="4"/>'
             '<rect x="-34" y="50" width="68" height="54" rx="10" fill="#7fa2bf" stroke="#2f4f6e" stroke-width="4"/><circle cx="0" cy="77" r="10" fill="#fff3b0"/>'
             '<rect x="-130" y="-10" width="38" height="110" rx="18" fill="#8fb4cf" stroke="#2f4f6e" stroke-width="5" transform="rotate(8 -110 40)"/>'
             '<rect x="92" y="-10" width="38" height="110" rx="18" fill="#8fb4cf" stroke="#2f4f6e" stroke-width="5" transform="rotate(-18 110 40)"/></g>')
    return _marco(''.join(b), d, grano=0.1, semilla=52)


# ---------------------------------------------------------------- 8. pergamino con un columpio echado hacia atrás
def columpio_pergamino():
    d = ('<filter id="perg" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="7" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="40" xChannelSelector="R" yChannelSelector="G"/></filter>'
         '<filter id="acua12" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="15" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="20" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="1.8"/></filter>'
         '<filter id="tinta3" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="3" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="3"/></filter>'
         '<radialGradient id="borde" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stop-color="#e9d6a8" stop-opacity="0"/><stop offset="1" stop-color="#a8864e" stop-opacity=".55"/></radialGradient>')
    I = 'stroke="#3a2a1a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    b = [f'<rect width="{W}" height="{H}" fill="#ecdcb4"/>', '<g filter="url(#perg)" opacity=".5"><ellipse cx="200" cy="300" rx="300" ry="200" fill="#d9bf86"/><ellipse cx="900" cy="1700" rx="360" ry="260" fill="#cfae6c"/></g>',
         f'<rect width="{W}" height="{H}" fill="url(#borde)"/>']
    # tronco y rama (tinta) con follaje acuarela
    b.append('<g filter="url(#acua12)" transform="translate(0 110)"><ellipse cx="170" cy="980" rx="250" ry="190" fill="#7fae5e" opacity=".8"/><ellipse cx="420" cy="900" rx="220" ry="140" fill="#6a9e50" opacity=".75"/>'
             '<ellipse cx="700" cy="1000" rx="230" ry="100" fill="#8dbb6a" opacity=".7"/><ellipse cx="900" cy="1010" rx="170" ry="90" fill="#7fae5e" opacity=".75"/></g>')
    b.append(f'<g filter="url(#tinta3)"><path d="M70 1920 C 90 1700 70 1500 90 1260 C 100 1160 120 1080 150 1020 L 200 1030 C 200 1140 190 1240 210 1340 C 220 1500 240 1700 260 1920 Z" fill="#b08a56" {I}/>'
             f'<path d="M150 1040 C 300 1060 520 1040 720 1050 C 860 1054 960 1060 1060 1046 L 1060 1076 C 960 1090 860 1084 720 1082 C 520 1076 300 1094 190 1086 Z" fill="#b08a56" {I}/></g>')
    # columpio echado hacia atrás (a la izquierda)
    a1, a2 = (640, 1080), (820, 1080)
    L = 430
    th = math.radians(34)
    s1 = (a1[0] - L * math.sin(th), a1[1] + L * math.cos(th))
    s2 = (a2[0] - L * math.sin(th), a2[1] + L * math.cos(th))
    b.append(f'<g filter="url(#tinta3)"><path d="M{a1[0]} {a1[1]} L{s1[0]:.0f} {s1[1]:.0f} M{a2[0]} {a2[1]} L{s2[0]:.0f} {s2[1]:.0f}" fill="none" {I}/>'
             f'<path d="M{s1[0] - 14:.0f} {s1[1] - 4:.0f} L{s2[0] + 14:.0f} {s2[1] - 4:.0f} L{s2[0] + 16:.0f} {s2[1] + 22:.0f} L{s1[0] - 12:.0f} {s1[1] + 22:.0f} Z" fill="#c9a064" {I}/></g>')
    # trayecto hacia adelante con flecha
    b.append(f'<path d="M{s1[0]:.0f} {s1[1] + 60:.0f} C 480 1640 960 1640 1010 1400" fill="none" stroke="#3a2a1a" stroke-width="5" stroke-dasharray="4 20" stroke-linecap="round"/>'
             '<path d="M1010 1400 l-26 34 M1010 1400 l30 28" stroke="#3a2a1a" stroke-width="6" stroke-linecap="round"/>')
    # hojas cayendo
    for (x, y, r) in [(520, 1250, 20), (980, 1260, 16), (300, 1620, 18), (760, 1640, 14)]:
        b.append(f'<path d="M{x} {y} q{r} {-r} {r * 2} 0 q{-r} {r} {-r * 2} 0 Z" fill="#7fae5e" stroke="#3a2a1a" stroke-width="2.4" transform="rotate(-24 {x} {y})"/>')
    return _marco(''.join(b), d, grano=0.07, semilla=57)


ESCENAS_NUEVAS3B = dict(objetos_boceto=objetos_boceto, jardin_tortuga=jardin_tortuga, futbol_tinta=futbol_tinta, playa_silla=playa_silla,
                        finca=finca, juguetes_infancia=juguetes_infancia, personajes_terraza=personajes_terraza, columpio_pergamino=columpio_pergamino)
