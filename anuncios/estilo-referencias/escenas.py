# -*- coding: utf-8 -*-
"""Escenas dibujadas con código (SVG, 1080x1920) para las piezas de referencias.
Todo es original: formas propias, degradados y grano; no hay imágenes de terceros ni generadas por servicios externos.
El centro (y 285 a 1635) es lo que se ve en la publicación 4:5; el resto sirve para historia y TikTok.
Cada función devuelve el texto de un <svg>. 'tono' cambia la paleta cuando la escena lo permite."""
import math
import random

W, H = 1080, 1920


def _grano(op=0.10, freq=0.85, semilla=3):
    return (f'<filter id="grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{semilla}"/>'
            f'<feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {op} 0"/></filter>'
            f'<filter id="pincel" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="{semilla + 4}" result="t"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="t" scale="10" xChannelSelector="R" yChannelSelector="G"/></filter>')


def _marco(cuerpo, defs='', grano=0.10, semilla=3):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{_grano(grano, 0.85, semilla)}{defs}</defs>'
            f'{cuerpo}<rect width="{W}" height="{H}" filter="url(#grano)"/></svg>')


# ---------------------------------------------------------------- 1. camino al atardecer (adulto y niño de la mano)
def camino(tono='calido'):
    c = dict(calido=('#f9e7b0', '#f3c56e', '#e9a043', '#b9741f', '#7a4a12', '#4a2b10', '#e8cf95'),
             rosa=('#fbe3d0', '#f5b98f', '#e98a5b', '#b25a3a', '#6e3326', '#3d1d1a', '#eab98f'))[tono if tono in ('calido', 'rosa') else 'calido']
    cielo1, cielo2, hor, col1, col2, sil, sendero = c
    s = []
    s.append(f'<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{cielo1}"/><stop offset="0.45" stop-color="{cielo2}"/><stop offset="0.62" stop-color="{hor}"/></linearGradient>'
             '<radialGradient id="sol" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff6d6" stop-opacity="0.95"/><stop offset="0.35" stop-color="#ffe2a0" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>')
    d = ''.join(s)
    b = [f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>',
         '<circle cx="540" cy="1020" r="520" fill="url(#sol)"/>',
         '<circle cx="540" cy="1030" r="95" fill="#fff4cc" opacity="0.9"/>']
    # nubes alargadas
    for (x, y, w, o) in [(150, 560, 420, .35), (700, 700, 360, .28), (330, 880, 520, .22)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="26" fill="#fff3d6" opacity="{o}" filter="url(#pincel)"/>')
    # colinas lejanas
    b.append(f'<path d="M0 1080 C 180 1010 330 1040 520 1070 S 860 1000 1080 1060 L1080 1300 L0 1300 Z" fill="{col1}" opacity="0.55" filter="url(#pincel)"/>')
    b.append(f'<path d="M0 1130 C 200 1085 380 1110 560 1125 S 900 1090 1080 1120 L1080 1400 L0 1400 Z" fill="{col1}" opacity="0.8" filter="url(#pincel)"/>')
    # campo: franjas que convergen en el punto de fuga (540, 1115)
    b.append(f'<g filter="url(#pincel)"><path d="M0 1120 L1080 1120 L1080 {H} L0 {H} Z" fill="{col2}" opacity="0.65"/>')
    rnd = random.Random(11)
    for i in range(-14, 15):
        xb = 540 + i * 190
        col = rnd.choice(['#d9a43c', '#c98a2e', '#e2b350', '#b97a26', '#8f8a2b'])
        b.append(f'<path d="M540 1118 L{xb - 60} {H} L{xb + 60} {H} Z" fill="{col}" opacity="{rnd.uniform(.35, .7):.2f}"/>')
    b.append('</g>')
    # sendero
    b.append(f'<path d="M520 1118 C 520 1250 470 1450 330 {H + 40} L 780 {H + 40} C 640 1450 560 1250 560 1118 Z" fill="{sendero}" opacity="0.95" filter="url(#pincel)"/>')
    b.append(f'<path d="M530 1130 C 520 1300 470 1500 420 {H} L 470 {H} C 510 1500 545 1300 545 1130 Z" fill="#fff0c4" opacity="0.25"/>')
    # siluetas de espaldas (adulto con sombrero y niño), de la mano
    ax, ay = 505, 1500   # pies del adulto
    b.append(f'<g filter="url(#pincel)" fill="{sil}">'
             # sombra larga
             f'<ellipse cx="{ax + 40}" cy="{ay + 8}" rx="170" ry="16" opacity="0.28"/>'
             # adulto: piernas, torso (abrigo), cabeza y sombrero
             f'<path d="M{ax - 34} {ay} L{ax - 30} {ay - 150} L{ax + 6} {ay - 150} L{ax + 6} {ay} Z"/>'
             f'<path d="M{ax + 8} {ay} L{ax + 8} {ay - 150} L{ax + 44} {ay - 150} L{ax + 40} {ay} Z"/>'
             f'<path d="M{ax - 52} {ay - 140} C {ax - 56} {ay - 250} {ax - 44} {ay - 330} {ax - 20} {ay - 340} L{ax + 36} {ay - 340} C {ax + 62} {ay - 330} {ax + 70} {ay - 250} {ax + 62} {ay - 140} Z"/>'
             f'<circle cx="{ax + 8}" cy="{ay - 366}" r="30"/>'
             f'<ellipse cx="{ax + 8}" cy="{ay - 386}" rx="62" ry="11"/>'
             f'<path d="M{ax - 24} {ay - 386} C {ax - 22} {ay - 428} {ax + 38} {ay - 428} {ax + 40} {ay - 386} Z"/>'
             # brazo que baja hacia el niño
             f'<path d="M{ax + 56} {ay - 300} C {ax + 90} {ay - 240} {ax + 100} {ay - 200} {ax + 104} {ay - 168} L{ax + 90} {ay - 166} C {ax + 84} {ay - 205} {ax + 70} {ay - 240} {ax + 42} {ay - 290} Z"/>'
             # bastón
             f'<path d="M{ax - 70} {ay - 40} L{ax - 62} {ay - 40} L{ax - 56} {ay - 270} L{ax - 66} {ay - 270} Z" opacity="0.9"/>'
             '</g>')
    nx, ny = ax + 150, ay + 6
    b.append(f'<g filter="url(#pincel)" fill="#3c2a3a">'
             f'<ellipse cx="{nx + 12}" cy="{ny + 6}" rx="90" ry="10" fill="{sil}" opacity="0.28"/>'
             f'<path d="M{nx - 18} {ny} L{nx - 16} {ny - 90} L{nx + 2} {ny - 90} L{nx + 2} {ny} Z"/>'
             f'<path d="M{nx + 6} {ny} L{nx + 6} {ny - 90} L{nx + 24} {ny - 90} L{nx + 24} {ny} Z"/>'
             f'<path d="M{nx - 28} {ny - 86} C {nx - 30} {ny - 140} {nx - 22} {ny - 176} {nx - 6} {ny - 182} L{nx + 22} {ny - 182} C {nx + 38} {ny - 176} {nx + 40} {ny - 140} {nx + 34} {ny - 86} Z" fill="#5b6f86"/>'
             f'<circle cx="{nx + 8}" cy="{ny - 206}" r="25" fill="{sil}"/>'
             f'<path d="M{nx - 28} {ny - 158} C {nx - 50} {ny - 190} {nx - 52} {ny - 230} {nx - 54} {ny - 238}" stroke="#5b6f86" stroke-width="13" fill="none" stroke-linecap="round" transform="translate(0 0)" opacity="0"/>'
             f'<path d="M{nx - 26} {ny - 150} C {nx - 40} {ny - 160} {nx - 52} {ny - 168} {ax + 100} {ay - 168}" stroke="#5b6f86" stroke-width="12" fill="none" stroke-linecap="round"/>'
             '</g>')
    return _marco(''.join(b), d, grano=0.11, semilla=5)


# ---------------------------------------------------------------- 2. casa de noche con luz en la puerta
def casa_noche():
    d = ('<linearGradient id="noche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b14"/><stop offset="0.6" stop-color="#16233a"/><stop offset="1" stop-color="#1c2c40"/></linearGradient>'
         '<radialGradient id="luna" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8f0ff" stop-opacity="0.55"/><stop offset="1" stop-color="#9fb6e8" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="luzp" cx="0.5" cy="0.35" r="0.65"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.85"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="haz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.75"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></linearGradient>'
         '<filter id="suave"><feGaussianBlur stdDeviation="22"/></filter><filter id="suave2"><feGaussianBlur stdDeviation="8"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#noche)"/>',
         '<circle cx="880" cy="900" r="260" fill="url(#luna)"/><circle cx="880" cy="900" r="46" fill="#eef3ff" opacity="0.85"/>']
    rnd = random.Random(2)
    for _ in range(70):
        b.append(f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(60, 900)}" r="{rnd.choice([1.2, 1.6, 2.2])}" fill="#dfe8ff" opacity="{rnd.uniform(.25, .8):.2f}"/>')
    # árboles detrás
    for (x, y, r) in [(130, 1230, 190), (260, 1290, 150), (960, 1220, 200), (840, 1300, 140)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#0a1017" filter="url(#pincel)"/>')
    # suelo
    b.append(f'<path d="M0 1380 C 250 1350 800 1350 1080 1385 L1080 {H} L0 {H} Z" fill="#0a0f14"/>')
    # haz de luz de la puerta sobre el suelo
    b.append('<path d="M510 1420 L570 1420 L760 1760 L330 1760 Z" fill="url(#haz)" opacity="0.8"/>')
    # casa
    b.append('<g filter="url(#pincel)">'
             '<rect x="330" y="1150" width="420" height="270" fill="#202733"/>'
             '<path d="M300 1160 L540 1010 L780 1160 Z" fill="#4a2f2a"/>'
             '<rect x="660" y="1030" width="40" height="90" fill="#2a2a33"/>'
             '</g>')
    # ventanas y puerta con luz
    b.append('<ellipse cx="540" cy="1330" rx="300" ry="190" fill="url(#luzp)" filter="url(#suave)" opacity="0.7"/>')
    b.append('<rect x="505" y="1255" width="70" height="165" fill="#ffd27a"/><rect x="505" y="1255" width="70" height="165" fill="none" stroke="#3a2a22" stroke-width="6"/>')
    for x in (372, 628):
        b.append(f'<rect x="{x}" y="1220" width="80" height="80" fill="#ffd98a"/><path d="M{x + 40} 1220 V1300 M{x} 1260 H{x + 80}" stroke="#3a2a22" stroke-width="6"/>')
    # silueta pequeña en la puerta (alguien espera con la luz encendida)
    b.append('<g fill="#2a1d18"><circle cx="540" cy="1296" r="14"/><path d="M522 1420 L526 1312 L554 1312 L558 1420 Z"/></g>')
    # niebla baja
    for (x, y, w, o) in [(250, 1450, 420, .10), (800, 1500, 420, .10), (540, 1380, 700, .06)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="44" fill="#cfd9ee" opacity="{o}" filter="url(#suave2)"/>')
    return _marco(''.join(b), d, grano=0.12, semilla=9)


# ---------------------------------------------------------------- 3. árbol solo en la niebla, con luna
def _arbol(rnd, x, y, ang, largo, ancho, prof, acc):
    if prof == 0 or largo < 8:
        return
    x2, y2 = x + math.cos(ang) * largo, y - math.sin(ang) * largo
    acc.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{ancho:.1f}"/>')
    n = 2 if prof > 3 else rnd.choice([2, 3])
    for k in range(n):
        da = rnd.uniform(0.28, 0.62) * (1 if k % 2 == 0 else -1)
        _arbol(rnd, x2, y2, ang + da + rnd.uniform(-.08, .08), largo * rnd.uniform(.70, .82), max(ancho * 0.68, 1.2), prof - 1, acc)


def arbol_niebla():
    d = ('<linearGradient id="cn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1016"/><stop offset="0.55" stop-color="#1f2b34"/><stop offset="1" stop-color="#2d3b44"/></linearGradient>'
         '<radialGradient id="lunag" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#f3f6ff" stop-opacity="0.65"/><stop offset="1" stop-color="#a8bde0" stop-opacity="0"/></radialGradient>'
         '<filter id="niebla"><feGaussianBlur stdDeviation="26"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#cn)"/>',
         '<circle cx="740" cy="900" r="330" fill="url(#lunag)"/><circle cx="740" cy="900" r="78" fill="#f1f4ff" opacity="0.92"/>']
    rnd = random.Random(21)
    ramas = []
    _arbol(rnd, 470, 1500, math.pi / 2 + 0.05, 178, 24, 9, ramas)
    b.append('<g stroke="#05080b" stroke-linecap="round" filter="url(#pincel)">' + ''.join(ramas) + '</g>')
    # colina
    b.append(f'<path d="M0 1490 C 220 1445 420 1465 600 1472 S 930 1445 1080 1470 L1080 {H + 60} L0 {H + 60} Z" fill="#05080b"/>')
    # niebla en capas
    for (x, y, w, h, o) in [(300, 1330, 560, 48, .20), (820, 1400, 520, 44, .18), (540, 1180, 760, 60, .12), (200, 1560, 520, 70, .16), (860, 1620, 520, 60, .14)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#cfd9e6" opacity="{o}" filter="url(#niebla)"/>')
    return _marco(''.join(b), d, grano=0.13, semilla=13)


# ---------------------------------------------------------------- 4. jaula con la puerta abierta y un pájaro adentro
def jaula():
    d = ('<radialGradient id="foco" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#ffcf8a" stop-opacity="0.55"/><stop offset="0.6" stop-color="#b8743a" stop-opacity="0.15"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="fj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0a08"/><stop offset="1" stop-color="#1f1710"/></linearGradient>'
         '<filter id="brillo"><feGaussianBlur stdDeviation="3"/></filter>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#fj)"/>', f'<rect width="{W}" height="{H}" fill="url(#foco)"/>']
    cx, top, base = 540, 500, 1070
    # cadena y aro
    b.append(f'<path d="M{cx} 0 L{cx} {top - 70}" stroke="#7a6038" stroke-width="7" stroke-dasharray="26 8"/>')
    b.append(f'<circle cx="{cx}" cy="{top - 52}" r="24" fill="none" stroke="#c9a35b" stroke-width="7"/>')
    # barras: arcos desde la cúpula hasta la base
    barras = []
    n = 17
    for i in range(n):
        t = i / (n - 1)
        xb = cx - 250 + t * 500
        ctrl = cx + (xb - cx) * 1.45
        barras.append((i, f'M{cx} {top} C {ctrl:.1f} {top + 170} {ctrl:.1f} {base - 220} {xb:.1f} {base}'))
    puerta = {6, 7, 8, 9, 10}
    g = ['<g fill="none" stroke="#c9a35b" stroke-width="6" stroke-linecap="round" filter="url(#pincel)">']
    for i, p in barras:
        if i in puerta:
            continue
        g.append(f'<path d="{p}"/>')
    g.append('</g>')
    b.append(''.join(g))
    # aros horizontales
    for y, rx in [(top + 190, 170), (top + 330, 232), (base - 120, 250)]:
        b.append(f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="26" fill="none" stroke="#b8924c" stroke-width="5" opacity="0.9"/>')
    # puerta abierta: un panel con tres barras, girado hacia afuera (a la derecha)
    hx, y0, y1 = cx + 62, top + 250, base - 30
    fx, fy0, fy1 = cx + 250, top + 205, base + 10
    pg = ['<g fill="none" stroke="#ffd98a" stroke-width="7" stroke-linecap="round" filter="url(#pincel)">',
          f'<path d="M{hx} {y0} L{fx} {fy0} L{fx} {fy1} L{hx} {y1} Z"/>']
    for k in (1, 2, 3):
        t = k / 4
        pg.append(f'<path d="M{hx + (fx - hx) * t:.1f} {y0 + (fy0 - y0) * t:.1f} L{hx + (fx - hx) * t:.1f} {y1 + (fy1 - y1) * t:.1f}" stroke-width="4"/>')
    pg.append('</g>')
    b.append(''.join(pg))
    # base
    b.append(f'<ellipse cx="{cx}" cy="{base + 6}" rx="262" ry="34" fill="#8a6a35"/><ellipse cx="{cx}" cy="{base - 4}" rx="262" ry="30" fill="#b8924c"/>')
    # percha y pájaro
    b.append(f'<path d="M{cx - 170} {base - 330} L{cx + 170} {base - 330}" stroke="#6e4d28" stroke-width="12" stroke-linecap="round"/>')
    px, py = cx - 20, base - 330
    b.append(f'<g fill="#15110d" filter="url(#pincel)"><ellipse cx="{px}" cy="{py - 52}" rx="62" ry="50"/>'
             f'<circle cx="{px + 52}" cy="{py - 88}" r="30"/><path d="M{px + 78} {py - 94} L{px + 112} {py - 84} L{px + 78} {py - 78} Z" fill="#d9822b"/>'
             f'<path d="M{px - 50} {py - 40} L{px - 128} {py - 4} L{px - 44} {py - 22} Z"/><path d="M{px - 12} {py - 4} L{px - 12} {py + 4} M{px + 14} {py - 4} L{px + 14} {py + 4}" stroke="#d9822b" stroke-width="4"/></g>')
    b.append(f'<circle cx="{px + 60}" cy="{py - 94}" r="5" fill="#fff2d0"/>')
    # luz que entra por la puerta abierta
    b.append(f'<path d="M{cx + 180} {top + 340} L1080 {top + 120} L1080 {top + 620} Z" fill="#ffcf8a" opacity="0.10"/>')
    return _marco(''.join(b), d, grano=0.12, semilla=17)


# ---------------------------------------------------------------- 5. piedra con tiza y una llave vieja
def piedra_tiza():
    rnd = random.Random(5)
    d = ('<filter id="piedra" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="5" seed="8" result="n"/>'
         '<feDiffuseLighting in="n" lighting-color="#a39c8e" surfaceScale="3.2" diffuseConstant="1.05"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting></filter>'
         '<filter id="manchas"><feGaussianBlur stdDeviation="34"/></filter>'
         '<radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.62"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#4f4a43"/>', f'<rect width="{W}" height="{H}" filter="url(#piedra)" opacity="0.55" style="mix-blend-mode:multiply"/>']
    # juntas de las losas
    juntas = []
    ys = [0, 410, 860, 1290, 1760, 1920]
    for k in range(len(ys) - 1):
        y0, y1 = ys[k], ys[k + 1]
        xs = [0]
        x = rnd.randint(260, 420)
        while x < W - 150:
            xs.append(x); x += rnd.randint(330, 520)
        xs.append(W)
        for x in xs[1:-1]:
            juntas.append(f'<path d="M{x + rnd.randint(-8, 8)} {y0} L{x + rnd.randint(-8, 8)} {y1}" />')
        juntas.append(f'<path d="M0 {y0 + rnd.randint(-6, 6)} L{W} {y0 + rnd.randint(-6, 6)}" />')
    b.append('<g stroke="#1d1a16" stroke-width="9" stroke-linecap="round" opacity="0.8" filter="url(#pincel)">' + ''.join(juntas) + '</g>')
    b.append('<g stroke="#a39b8a" stroke-width="3" opacity="0.35" filter="url(#pincel)" transform="translate(4 4)">' + ''.join(juntas) + '</g>')
    # manchas de óxido
    for (x, y, rx, ry, o) in [(180, 520, 150, 260, .36), (900, 1380, 190, 120, .30), (240, 1560, 220, 120, .26), (820, 360, 120, 90, .22)]:
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8a4b2a" opacity="{o}" filter="url(#manchas)"/>')
    # llave vieja abajo a la izquierda
    b.append('<g transform="translate(150 1470) rotate(-24)" filter="url(#pincel)"><g fill="#6a3b22">'
             '<circle cx="0" cy="0" r="52"/></g><circle cx="0" cy="0" r="26" fill="#4f4a43"/>'
             '<rect x="40" y="-10" width="260" height="20" fill="#6a3b22"/><rect x="250" y="-10" width="18" height="52" fill="#6a3b22"/><rect x="214" y="-10" width="18" height="40" fill="#6a3b22"/>'
             '<circle cx="0" cy="0" r="52" fill="none" stroke="#a5683a" stroke-width="5" opacity="0.6"/></g>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    return _marco(''.join(b), d, grano=0.14, semilla=7)


# ---------------------------------------------------------------- 6. colina al atardecer, dos siluetas sentadas
def colina_dos():
    d = ('<linearGradient id="at" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150f33"/><stop offset="0.35" stop-color="#3b1f55"/><stop offset="0.58" stop-color="#b24a55"/><stop offset="0.72" stop-color="#f09a52"/><stop offset="1" stop-color="#f6c36e"/></linearGradient>'
         '<radialGradient id="res" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd9a0" stop-opacity="0.75"/><stop offset="1" stop-color="#ff9d57" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="url(#at)"/>', '<ellipse cx="540" cy="1230" rx="620" ry="320" fill="url(#res)"/>']
    rnd = random.Random(31)
    for _ in range(90):
        y = rnd.randint(30, 900)
        b.append(f'<circle cx="{rnd.randint(0, W)}" cy="{y}" r="{rnd.choice([1.3, 1.8, 2.4])}" fill="#fff6e0" opacity="{max(.15, 0.9 - y / 1000):.2f}"/>')
    b.append(f'<path d="M0 1330 C 200 1290 360 1300 540 1330 S 900 1290 1080 1320 L1080 {H + 60} L0 {H + 60} Z" fill="#2a1424" opacity="0.55" filter="url(#pincel)"/>')
    b.append(f'<path d="M0 1420 C 250 1370 450 1390 620 1420 S 950 1380 1080 1400 L1080 {H + 60} L0 {H + 60} Z" fill="#160b17" filter="url(#pincel)"/>')
    # siluetas sentadas, la cabeza de la niña apoyada en el hombro del adulto
    b.append('<g fill="#0d060e" filter="url(#pincel)">'
             '<path d="M430 1560 C 420 1470 430 1400 470 1370 L 560 1370 C 610 1400 626 1470 620 1560 Z"/>'
             '<circle cx="512" cy="1322" r="40"/>'
             '<path d="M610 1560 C 604 1500 612 1462 640 1444 L 700 1444 C 724 1462 730 1500 726 1560 Z"/>'
             '<circle cx="660" cy="1414" r="30"/>'
             '<path d="M520 1370 C 580 1385 610 1420 628 1448 L 604 1458 C 592 1430 560 1412 512 1404 Z"/>'
             '</g>')
    b.append('<ellipse cx="580" cy="1566" rx="300" ry="20" fill="#0d060e" opacity="0.45"/>')
    return _marco(''.join(b), d, grano=0.12, semilla=23)


# ---------------------------------------------------------------- 7. papel beige (para citas con resaltador)
def papel():
    d = ('<filter id="fibra" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.04 0.9" numOctaves="3" seed="4"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.28  0 0 0 0 0.2  0 0 0 0.07 0"/></filter>'
         '<radialGradient id="luzp2" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stop-color="#fff" stop-opacity="0.35"/><stop offset="1" stop-color="#8c7a63" stop-opacity="0.22"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" fill="#e8dfd2"/>', f'<rect width="{W}" height="{H}" fill="url(#luzp2)"/>', f'<rect width="{W}" height="{H}" filter="url(#fibra)"/>']
    return _marco(''.join(b), d, grano=0.07, semilla=2)


ESCENAS = dict(camino=camino, camino_rosa=lambda: camino('rosa'), casa_noche=casa_noche, arbol_niebla=arbol_niebla, jaula=jaula,
               piedra_tiza=piedra_tiza, colina_dos=colina_dos, papel=papel)
