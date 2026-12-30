# -*- coding: utf-8 -*-
"""Escenas del lote 4 (30 dic 2026), dibujadas con código (SVG 1080x1920). Todo original.
  perritos_pirotecnia   dos cachorros dorados (inventados) en su cama bajo una ventana; afuera, luces de pólvora en la noche
El centro (y 285 a 1635) es lo que se ve en la publicación 4:5."""
import math
import random

from escenas import _marco, W, H

OUT = '#5a3416'          # contorno marrón cálido
PELO = 'url(#pelo4)'
PELO2 = '#c98a45'        # orejas y cejas
CREMA = '#fff0d2'


def _perrito(cx, cy, s, modo):
    """Cachorro de frente. modo 'miedo': mira hacia arriba, orejas caídas y una lágrima.
    'tapado': ojos cerrados y las patas sobre las orejas."""
    g = [f'<g transform="translate({cx} {cy}) scale({s})" filter="url(#suave4)">']
    g.append('<ellipse cx="0" cy="418" rx="230" ry="30" fill="#2a1a10" opacity=".35"/>')
    # patas traseras y cuerpo
    g.append(f'<ellipse cx="-128" cy="330" rx="82" ry="94" fill="{PELO}" stroke="{OUT}" stroke-width="6"/>'
             f'<ellipse cx="128" cy="330" rx="82" ry="94" fill="{PELO}" stroke="{OUT}" stroke-width="6"/>'
             f'<ellipse cx="-142" cy="412" rx="60" ry="28" fill="{CREMA}" stroke="{OUT}" stroke-width="6"/>'
             f'<ellipse cx="142" cy="412" rx="60" ry="28" fill="{CREMA}" stroke="{OUT}" stroke-width="6"/>')
    g.append(f'<path d="M-112 80 C-168 200 -150 340 -74 388 L74 388 C150 340 168 200 112 80 Z" fill="{PELO}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>')
    g.append(f'<ellipse cx="0" cy="262" rx="70" ry="116" fill="{CREMA}" opacity=".9"/>')
    if modo == 'miedo':
        for sx in (-1, 1):
            g.append(f'<path d="M{sx * 62} 236 L{sx * 62} 378 Q{sx * 62} 394 {sx * 44} 394 L{sx * 22} 394 Q{sx * 10} 394 {sx * 10} 378 L{sx * 10} 236 Z" fill="url(#pata4)"/>'
                     f'<path d="M{sx * 62} 262 L{sx * 62} 378 Q{sx * 62} 394 {sx * 44} 394 M{sx * 10} 262 L{sx * 10} 378 Q{sx * 10} 394 {sx * 22} 394" fill="none" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/>'
                     f'<ellipse cx="{sx * 38}" cy="404" rx="44" ry="28" fill="{CREMA}" stroke="{OUT}" stroke-width="6"/>'
                     f'<path d="M{sx * 38 - 14} 394 q0 14 0 26 M{sx * 38 + 14} 394 q0 14 0 26" stroke="{OUT}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    # orejas (atrás de la cabeza)
    for sx in (-1, 1):
        if modo == 'miedo':
            g.append(f'<path d="M{sx * 96} -86 C{sx * 190} -92 {sx * 226} 24 {sx * 196} 150 C{sx * 170} 188 {sx * 120} 150 {sx * 104} 60 Z" fill="{PELO2}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
                     f'<path d="M{sx * 150} -20 C{sx * 188} 30 {sx * 184} 96 {sx * 168} 132" stroke="#a96d33" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>')
        else:
            g.append(f'<path d="M{sx * 96} -90 C{sx * 196} -80 {sx * 216} 20 {sx * 186} 120 C{sx * 160} 150 {sx * 116} 120 {sx * 104} 40 Z" fill="{PELO2}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>')
    # cabeza
    g.append(f'<ellipse cx="0" cy="0" rx="152" ry="132" fill="{PELO}" stroke="{OUT}" stroke-width="6.5"/>')
    g.append('<path d="M-30 -126 C-8 -96 8 -96 30 -126" fill="none" stroke="#d99a52" stroke-width="9" stroke-linecap="round" opacity=".8"/>')
    # hocico y nariz
    g.append(f'<ellipse cx="0" cy="58" rx="78" ry="58" fill="{CREMA}" stroke="{OUT}" stroke-width="5"/>')
    g.append('<path d="M-26 18 Q0 8 26 18 Q24 44 0 50 Q-24 44 -26 18 Z" fill="#2a1a14" stroke="#1a0f0b" stroke-width="3" stroke-linejoin="round"/>'
             '<ellipse cx="-8" cy="24" rx="9" ry="4.5" fill="#fff" opacity=".55"/>')
    g.append(f'<path d="M0 50 L0 74" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>'
             f'<path d="M-38 92 Q-16 72 0 76 Q16 72 38 92" fill="none" stroke="{OUT}" stroke-width="5.5" stroke-linecap="round"/>')
    for k, (x, y) in enumerate([(-34, 52), (-44, 62), (-30, 66), (34, 52), (44, 62), (30, 66)]):
        g.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{OUT}" opacity=".45"/>')
    # ojos
    if modo == 'miedo':
        for sx in (-1, 1):
            ex = sx * 64
            g.append(f'<ellipse cx="{ex}" cy="-16" rx="40" ry="44" fill="#2a170f" stroke="#1a0f0b" stroke-width="3"/>'
                     f'<ellipse cx="{ex + sx * 2}" cy="-10" rx="30" ry="33" fill="#4a2a18"/>'
                     f'<circle cx="{ex - 9}" cy="-30" r="14" fill="#fff"/><circle cx="{ex + 13}" cy="2" r="6.5" fill="#fff" opacity=".95"/>'
                     f'<path d="M{ex - 30} 12 Q{ex} 30 {ex + 30} 12" fill="none" stroke="#fff" stroke-width="3" opacity=".35" stroke-linecap="round"/>')
        # cejas preocupadas: la punta de adentro sube
        g.append(f'<ellipse cx="-66" cy="-72" rx="22" ry="11" fill="{PELO2}" transform="rotate(-24 -66 -72)"/>'
                 f'<ellipse cx="66" cy="-72" rx="22" ry="11" fill="{PELO2}" transform="rotate(24 66 -72)"/>')
        # lágrima
        g.append('<path d="M-94 22 C-106 44 -104 62 -90 64 C-76 62 -76 44 -94 22 Z" fill="#cfe6ff" stroke="#8fb7e6" stroke-width="3" opacity=".95"/>'
                 '<ellipse cx="-92" cy="52" rx="3" ry="5" fill="#fff" opacity=".9"/>')
    else:
        for sx in (-1, 1):
            ex = sx * 64
            g.append(f'<path d="M{ex - 30} -14 Q{ex} 16 {ex + 30} -14" fill="none" stroke="#2a170f" stroke-width="8" stroke-linecap="round"/>'
                     f'<path d="M{ex - 24} -8 l-6 8 M{ex} 6 l0 11 M{ex + 24} -8 l6 8" stroke="#2a170f" stroke-width="4" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="-66" cy="-56" rx="22" ry="11" fill="{PELO2}" transform="rotate(-24 -66 -56)"/>'
                 f'<ellipse cx="66" cy="-56" rx="22" ry="11" fill="{PELO2}" transform="rotate(24 66 -56)"/>')
    # patas sobre las orejas (solo en 'tapado')
    if modo == 'tapado':
        for sx in (-1, 1):
            g.append(f'<path d="M{sx * 58} 250 Q{sx * 160} 170 {sx * 138} -6" stroke="{OUT}" stroke-width="64" stroke-linecap="round" fill="none"/>'
                     f'<path d="M{sx * 58} 250 Q{sx * 160} 170 {sx * 138} -6" stroke="{PELO}" stroke-width="52" stroke-linecap="round" fill="none"/>'
                     f'<ellipse cx="{sx * 140}" cy="-14" rx="46" ry="40" fill="{CREMA}" stroke="{OUT}" stroke-width="6"/>'
                     f'<path d="M{sx * 140 - 16} -28 q0 12 0 22 M{sx * 140 + 2} -34 q0 12 0 24 M{sx * 140 + 20} -28 q0 12 0 22" stroke="{OUT}" stroke-width="3.5" fill="none" stroke-linecap="round" transform="rotate({sx * 8} {sx * 140} -14)"/>')
    # rayitas de temblor
    for sx in (-1, 1):
        for k in range(3):
            y = 150 + k * 54
            g.append(f'<path d="M{sx * (236 + k * 6)} {y} q{sx * 16} 14 0 28 q{-sx * 16} 14 0 28" fill="none" stroke="#fff4d8" stroke-width="5" stroke-linecap="round" opacity=".5"/>')
    g.append('</g>')
    return ''.join(g)


def _cohete(cx, cy, r, col, op=0.9, n=18, rot=0, seed=1):
    """Destello de pólvora lejano: rayos que se apagan y puntos."""
    rnd = random.Random(seed)
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r * 1.5:.0f}" fill="{col}" opacity="{op * 0.18:.2f}" filter="url(#bl4)"/>']
    for k in range(n):
        a = math.radians(rot + k * 360 / n)
        r1, r2 = r * rnd.uniform(0.18, 0.3), r * rnd.uniform(0.78, 1.0)
        x1, y1, x2, y2 = cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="4.5" stroke-linecap="round" opacity="{op}"/>'
                 f'<circle cx="{cx + math.cos(a) * (r2 + 14):.1f}" cy="{cy + math.sin(a) * (r2 + 14):.1f}" r="4" fill="#fff6d8" opacity="{op}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.1:.0f}" fill="#fff6d8" opacity="{op}"/>')
    return ''.join(s)


def perritos_pirotecnia():
    d = ('<linearGradient id="cielo4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1331"/><stop offset=".55" stop-color="#25285a"/><stop offset="1" stop-color="#5a3b72"/></linearGradient>'
         '<linearGradient id="pared4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a3a"/><stop offset=".6" stop-color="#262d52"/><stop offset="1" stop-color="#3a3250"/></linearGradient>'
         '<linearGradient id="pelo4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d08c"/><stop offset=".55" stop-color="#e7aa5b"/><stop offset="1" stop-color="#d28f43"/></linearGradient>'
         '<linearGradient id="pata4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe8c1" stop-opacity="0"/><stop offset=".25" stop-color="#fbe8c1"/><stop offset="1" stop-color="#f6dba8"/></linearGradient>'
         '<radialGradient id="lampara4" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffc47a" stop-opacity=".55"/><stop offset=".6" stop-color="#ff9f5a" stop-opacity=".16"/><stop offset="1" stop-color="#ff9f5a" stop-opacity="0"/></radialGradient>'
         '<filter id="bl4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>'
         '<filter id="suave4" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="9" result="t"/>'
         '<feDisplacementMap in="SourceGraphic" in2="t" scale="3.2"/></filter>'
         '<clipPath id="vidrio4"><rect x="92" y="338" width="896" height="560"/></clipPath>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#pared4)"/>']
    # cielo en el vidrio
    b.append('<g clip-path="url(#vidrio4)"><rect x="92" y="338" width="896" height="560" fill="url(#cielo4)"/>')
    rnd = random.Random(7)
    for _ in range(46):
        b.append(f'<circle cx="{rnd.randint(100, 980)}" cy="{rnd.randint(344, 700)}" r="{rnd.choice([1.4, 1.8, 2.4])}" fill="#fff" opacity="{rnd.uniform(.25, .7):.2f}"/>')
    b.append(_cohete(168, 470, 120, '#ffd27a', .75, 16, 8, 1))
    b.append(_cohete(930, 438, 135, '#ff8fb1', .75, 18, 0, 2))
    b.append(_cohete(905, 770, 96, '#7fe3d0', .7, 14, 12, 3))
    b.append(_cohete(150, 790, 84, '#b69cff', .7, 14, 5, 4))
    b.append(_cohete(560, 372, 64, '#ffd27a', .5, 12, 0, 5))
    # ciudad lejana
    x, sil = 92, ['<path d="M92 898 ']
    while x < 988:
        w = rnd.randint(46, 110)
        h = rnd.randint(22, 70)
        sil.append(f'L{x} {880 - h} L{min(x + w, 988)} {880 - h} ')
        x += w
    sil.append('L988 898 Z" fill="#0b0e22"/>')
    b.append(''.join(sil))
    for _ in range(30):
        b.append(f'<rect x="{rnd.randint(98, 980)}" y="{rnd.randint(846, 888)}" width="6" height="8" fill="#ffd36a" opacity="{rnd.uniform(.35, .85):.2f}"/>')
    b.append('<path d="M92 338 L560 338 L420 898 L92 898 Z" fill="#fff" opacity=".035"/></g>')
    # marco de la ventana y repisa
    madera = '#4a3022'
    b.append(f'<rect x="64" y="310" width="952" height="30" rx="6" fill="{madera}"/><rect x="64" y="896" width="952" height="26" rx="6" fill="{madera}"/>'
             f'<rect x="64" y="310" width="30" height="612" rx="6" fill="{madera}"/><rect x="986" y="310" width="30" height="612" rx="6" fill="{madera}"/>'
             '<rect x="64" y="310" width="952" height="6" fill="#7a5238" opacity=".7"/>')
    b.append('<rect x="30" y="920" width="1020" height="44" rx="10" fill="#5e3f2c"/><rect x="30" y="920" width="1020" height="8" rx="4" fill="#8a6044" opacity=".8"/>'
             '<rect x="30" y="964" width="1020" height="26" fill="#000" opacity=".28" filter="url(#bl4)"/>')
    # luz cálida de la lámpara sobre la parte baja
    b.append('<ellipse cx="470" cy="1330" rx="820" ry="640" fill="url(#lampara4)"/>')
    # piso y zócalo
    b.append(f'<rect x="0" y="1500" width="{W}" height="{H - 1500}" fill="#2a1f2e"/><rect x="0" y="1480" width="{W}" height="26" fill="#1c1420"/>')
    for k in range(0, 1080, 135):
        b.append(f'<line x1="{k}" y1="1506" x2="{k - 40}" y2="{H}" stroke="#1a1220" stroke-width="3" opacity=".7"/>')
    b.append('<ellipse cx="540" cy="1590" rx="560" ry="120" fill="#ffc47a" opacity=".1" filter="url(#bl4)"/>')
    # cama del perrito (parte de atrás)
    b.append('<ellipse cx="560" cy="1520" rx="450" ry="104" fill="#80604e" stroke="#4a3022" stroke-width="5"/>'
             '<ellipse cx="560" cy="1528" rx="398" ry="80" fill="#a98266"/>')
    # cachorros
    b.append(_perrito(430, 1118, 1.0, 'miedo'))
    b.append(_perrito(760, 1236, 0.82, 'tapado'))
    # borde delantero de la cama
    b.append('<path d="M118 1536 A 442 100 0 0 0 1002 1536" fill="none" stroke="#4a3022" stroke-width="64" stroke-linecap="round"/>'
             '<path d="M118 1536 A 442 100 0 0 0 1002 1536" fill="none" stroke="#a07a62" stroke-width="54" stroke-linecap="round"/>'
             '<path d="M150 1556 A 410 88 0 0 0 970 1556" fill="none" stroke="#c4a088" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    # peluche olvidado
    b.append('<g transform="translate(950 1450) rotate(14)"><circle cx="0" cy="0" r="42" fill="#d9a66c" stroke="#5a3416" stroke-width="5"/>'
             '<circle cx="-30" cy="-34" r="16" fill="#d9a66c" stroke="#5a3416" stroke-width="5"/><circle cx="30" cy="-34" r="16" fill="#d9a66c" stroke="#5a3416" stroke-width="5"/>'
             '<circle cx="-14" cy="-6" r="5" fill="#2a1a14"/><circle cx="14" cy="-6" r="5" fill="#2a1a14"/><ellipse cx="0" cy="10" rx="9" ry="6" fill="#2a1a14"/></g>')
    return _marco(''.join(b), d, grano=0.11, semilla=61)


ESCENAS_NUEVAS4 = dict(perritos_pirotecnia=perritos_pirotecnia)
