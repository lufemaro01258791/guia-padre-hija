# -*- coding: utf-8 -*-
"""Molde «baraja de tarjetas» para Esencia de Hoy (lo usa build_referencias.py cuando plantilla == 'baraja').

Qué es: una lista corta (por ejemplo «7 cosas que...») contada en tarjetas de papel sobre tela de lino.
Cada tarjeta lleva una frase corta a mano y un dibujo sencillo; las tarjetas pasan una a una y al final queda la
tarjeta de la marca. En redes sale de dos formas: video 9:16 (TikTok, reels) y carrusel (Facebook e Instagram).
Todo es original: dibujos en SVG propio, fuentes abiertas, polvo de brillo y sonido sintetizados (sin música de terceros).

Salida por pieza, en <carpeta>:  reel.mp4, slide-1.jpg ... slide-N.jpg (1080x1350), post.jpg (= slide-1), story.jpg, cover.jpg
Campos de la pieza (en piezas.json): id, plantilla 'baraja', titulo (con \\n), tarjetas [{texto, dibujo}], cierre, audio [modo, semilla],
  segundos (por tarjeta, 2.5 por defecto) y los de texto de siempre (tema, balanza, objetivo, hipotesis, emoji, gancho, cuerpo, pregunta,
  hashtags, titulo_tiktok)."""
import os
import subprocess
import wave

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
W, H = 1080, 1920
FPS = 30
CW, CH, CX, CY = 700, 980, 190, 470          # tamaño y posición de la tarjeta en el cuadro de 1080x1920
TINTA, ROSA, ROJO, AMARILLO = '#3a3835', '#f5b3bf', '#df2b43', '#f0cf4a'
ESC = 1.12                                    # las tarjetas se ven un poco más grandes para que el texto se lea en el celular
INCLINA = [-1.4, 1.1, -0.8, 1.5, -1.2, 0.9, -1.6, 1.3, -0.7, 1.0, -1.1, 0.6]   # cada tarjeta se ve un poco torcida, como pasada a mano


# ───────────────────────── dibujos (SVG propio, caja de 700 x 600) ─────────────────────────
def corazon(x, y, s, c=ROJO):
    return (f'<path d="M{x},{y + .55 * s} C{x - s},{y - .05 * s} {x - .55 * s},{y - .85 * s} {x},{y - .35 * s} '
            f'C{x + .55 * s},{y - .85 * s} {x + s},{y - .05 * s} {x},{y + .55 * s}Z" fill="{c}"/>')


def brillo(x, y, s, c=AMARILLO):
    return (f'<path d="M{x},{y - s} Q{x},{y} {x + s},{y} Q{x},{y} {x},{y + s} Q{x},{y} {x - s},{y} Q{x},{y} {x},{y - s}Z" fill="{c}"/>')


def estrella(x, y, r, c=AMARILLO):
    import math
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .45
        pts.append(f'{x + rr * math.cos(ang):.1f},{y + rr * math.sin(ang):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{TINTA}" stroke-width="3.5" stroke-linejoin="round"/>'


def linea(d, w=5.5):
    return f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def cabeza(cx, cy, r, cara='feliz', pelo=None):
    s = []
    if pelo == 'nina':       # dos colitas que cuelgan a los lados
        for sg in (-1, 1):
            s.append(f'<path d="M{cx + sg * r * .9},{cy - r * .35} q{sg * r * .42},{r * .1} {sg * r * .3},{r * .7} q{-sg * r * .3},{-r * .12} {-sg * r * .36},{-r * .6}z" fill="{TINTA}"/>')
    if pelo == 'adulto':     # un remolino arriba
        s.append(linea(f'M{cx - 8},{cy - r + 2} Q{cx - 4},{cy - r - 26} {cx + 16},{cy - r - 12}', 5))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{TINTA}" stroke-width="5.5"/>')
    if pelo == 'nina':       # flequillo encima de la cara
        s.append(f'<path d="M{cx - r},{cy - r * .12} A{r},{r} 0 0 1 {cx + r},{cy - r * .12} Q{cx + r * .55},{cy - r * .5} {cx + r * .1},{cy - r * .36} Q{cx - r * .35},{cy - r * .6} {cx - r},{cy - r * .12}Z" fill="{TINTA}"/>')
    ox, oy = r * .38, cy - r * .06
    if cara == 'wow':
        for sg in (-1, 1):
            s.append(f'<circle cx="{cx + sg * ox}" cy="{oy}" r="{r * .24}" fill="#fff" stroke="{TINTA}" stroke-width="4"/>'
                     f'<circle cx="{cx + sg * ox}" cy="{oy + 1}" r="{r * .13}" fill="{TINTA}"/><circle cx="{cx + sg * ox + 3}" cy="{oy - 3}" r="{r * .045}" fill="#fff"/>')
        s.append(f'<ellipse cx="{cx}" cy="{cy + r * .42}" rx="{r * .11}" ry="{r * .15}" fill="{TINTA}"/>')
    elif cara in ('cerrados', 'rie', 'llora'):
        for sg in (-1, 1):
            if cara == 'llora':
                s.append(linea(f'M{cx + sg * ox - 11},{oy} Q{cx + sg * ox},{oy + 11} {cx + sg * ox + 11},{oy}', 4.5))
            else:
                s.append(linea(f'M{cx + sg * ox - 11},{oy + 4} Q{cx + sg * ox},{oy - 11} {cx + sg * ox + 11},{oy + 4}', 4.5))
        if cara == 'rie':
            s.append(f'<path d="M{cx - r * .3},{cy + r * .28} Q{cx},{cy + r * .78} {cx + r * .3},{cy + r * .28}Z" fill="{ROJO}" stroke="{TINTA}" stroke-width="4" stroke-linejoin="round"/>')
        elif cara == 'llora':
            s.append(linea(f'M{cx - 13},{cy + r * .52} Q{cx},{cy + r * .36} {cx + 13},{cy + r * .52}', 4.5))
            s.append(f'<path d="M{cx + ox + 4},{oy + 16} q-9,16 0,24 q9,-8 0,-24z" fill="#8fc7ec" stroke="{TINTA}" stroke-width="2"/>')
        else:
            s.append(linea(f'M{cx - 14},{cy + r * .36} Q{cx},{cy + r * .6} {cx + 14},{cy + r * .36}', 4.5))
    elif cara == 'habla':
        for sg in (-1, 1):
            s.append(f'<circle cx="{cx + sg * ox}" cy="{oy}" r="5.5" fill="{TINTA}"/>')
        s.append(f'<ellipse cx="{cx}" cy="{cy + r * .44}" rx="{r * .13}" ry="{r * .17}" fill="{ROJO}" stroke="{TINTA}" stroke-width="3.5"/>')
    elif cara == 'preocupado':
        for sg in (-1, 1):
            s.append(f'<circle cx="{cx + sg * ox}" cy="{oy + 3}" r="5.5" fill="{TINTA}"/>')
            s.append(linea(f'M{cx + sg * ox - sg * 12},{oy - 22} L{cx + sg * ox + sg * 8},{oy - 13}', 4))
        s.append(linea(f'M{cx - 12},{cy + r * .5} Q{cx},{cy + r * .38} {cx + 12},{cy + r * .5}', 4.5))
    else:                    # feliz
        for sg in (-1, 1):
            s.append(f'<circle cx="{cx + sg * ox}" cy="{oy}" r="5.5" fill="{TINTA}"/>')
        s.append(linea(f'M{cx - 14},{cy + r * .34} Q{cx},{cy + r * .62} {cx + 14},{cy + r * .34}', 4.5))
    for sg in (-1, 1):
        s.append(f'<circle cx="{cx + sg * r * .66}" cy="{cy + r * .3}" r="{r * .2}" fill="{ROSA}" opacity=".85"/>')
    return ''.join(s)


def torso(cx, y0, y1, w0, w1):
    return (linea(f'M{cx - w0},{y0} Q{cx - (w0 + w1) / 2 - 6},{(y0 + y1) / 2} {cx - w1},{y1}', 5.5) +
            linea(f'M{cx + w0},{y0} Q{cx + (w0 + w1) / 2 + 6},{(y0 + y1) / 2} {cx + w1},{y1}', 5.5))


def adulto(cx, cara='feliz'):
    return torso(cx, 232, 480, 44, 98) + cabeza(cx, 170, 60, cara, 'adulto')


def nina(cx, cara='feliz', dy=0):
    return torso(cx, 316 + dy, 480, 33, 72) + cabeza(cx, 270 + dy, 46, cara, 'nina')


def d_titulo():
    return (brillo(150, 140, 26) + brillo(560, 110, 20) + brillo(110, 330, 16) + brillo(600, 330, 24, '#f7e8a0') +
            corazon(170, 250, 22) + corazon(540, 230, 26) + corazon(300, 90, 18) + corazon(430, 70, 14) +
            torso(350, 300, 480, 40, 84) + cabeza(350, 238, 56, 'wow', 'nina'))


def d_escuchar():
    return (corazon(150, 70, 20) + corazon(215, 40, 14) + brillo(110, 150, 16) +
            f'<ellipse cx="470" cy="118" rx="82" ry="46" fill="#fff" stroke="{TINTA}" stroke-width="4.5"/>'
            f'<path d="M440 158 l-10 30 l36 -22z" fill="#fff" stroke="{TINTA}" stroke-width="4.5" stroke-linejoin="round"/>'
            + linea('M418 112 q10 -16 20 0 t20 0 t20 0 t20 0', 4.5) + linea('M432 134 q9 -13 18 0 t18 0 t18 0', 4.5) +
            adulto(215, 'feliz') + nina(470, 'habla', 10) +
            linea('M258,250 Q330,236 304,170') + linea('M300,156 Q320,172 302,192') + linea('M170,250 Q150,350 176,430'))


def d_ahi():
    return (corazon(330, 70, 22) + corazon(400, 120, 14) + corazon(270, 128, 12) + brillo(120, 140, 16) + brillo(590, 150, 18) +
            adulto(240, 'cerrados') + nina(450, 'cerrados', 6) +
            linea('M284,252 Q380,226 478,336') + linea('M196,252 Q172,350 198,440') + linea('M418,336 Q404,410 424,470') + linea('M484,336 Q504,410 488,470'))


def d_promesa():
    return (estrella(350, 120, 54) + brillo(200, 80, 16) + brillo(500, 70, 14) + brillo(130, 230, 12, '#f7e8a0') + brillo(580, 220, 12, '#f7e8a0') +
            adulto(150, 'feliz') + nina(550, 'feliz', 6) +
            linea('M196,254 Q270,300 328,392') + linea('M506,334 Q440,356 372,392') + linea('M106,254 Q90,340 120,430') +
            linea('M338,402 Q334,366 356,372') + linea('M362,402 Q366,366 344,372'))


def d_rie():
    return (brillo(120, 100, 16) + brillo(580, 90, 20) +
            '<g font-family="Caveat, cursive" font-weight="700" font-size="46" fill="' + TINTA + '">'
            '<text x="282" y="86" transform="rotate(-8 282 86)">ja ja</text><text x="372" y="56" transform="rotate(6 372 56)">ja</text></g>' +
            adulto(220, 'rie') + nina(470, 'rie', 10) +
            linea('M176,252 Q140,330 214,390') + linea('M264,252 Q300,330 240,392') + linea('M440,336 Q412,400 460,430') + linea('M500,336 Q530,400 484,430'))


def d_perdon():
    return (brillo(120, 100, 16) + brillo(590, 120, 14) + corazon(350, 360, 62) + corazon(300, 250, 14) +
            adulto(190, 'preocupado') + nina(515, 'feliz', 6) +
            linea('M236,254 Q290,306 316,360') + linea('M146,254 Q160,370 290,404') +
            linea('M482,336 Q430,340 394,360') + linea('M548,336 Q580,390 556,450'))


def d_abrazo():
    return (corazon(350, 150, 34) + corazon(290, 90, 16) + corazon(412, 84, 14) + brillo(110, 190, 14) + brillo(600, 210, 14) +
            adulto(270, 'cerrados') + nina(405, 'llora', 40) +
            linea('M316,250 Q470,270 448,420') + linea('M226,250 Q170,390 340,430'))


def d_creiste():
    return (estrella(480, 90, 66) + brillo(380, 40, 14) + brillo(600, 70, 16) + brillo(350, 170, 12, '#f7e8a0') + brillo(610, 190, 12, '#f7e8a0') +
            adulto(190, 'feliz') + nina(480, 'feliz', 20) +
            linea('M234,254 Q320,220 388,138') + linea('M146,254 Q130,350 160,430') +
            linea('M448,352 Q408,300 424,246') + linea('M512,352 Q552,300 536,246'))


def d_titulo_adulto():
    return (brillo(150, 140, 26) + brillo(560, 110, 20) + brillo(110, 330, 16) + brillo(600, 330, 24, '#f7e8a0') +
            corazon(170, 250, 22) + corazon(540, 230, 26) + corazon(300, 90, 18) + corazon(430, 70, 14) +
            torso(350, 300, 480, 44, 98) + cabeza(350, 238, 60, 'wow', 'adulto'))


def d_respira():
    return (adulto(350, 'cerrados') + brillo(150, 120, 16) + brillo(560, 110, 14) +
            linea('M424,196 q18,-12 36,0 t36,0') + linea('M430,222 q16,-10 32,0 t32,0') + linea('M300,250 Q280,350 306,430') + linea('M400,250 Q420,350 394,430') +
            corazon(210, 90, 14) + corazon(500, 300, 10))


def d_agua():
    return (adulto(280, 'feliz') + brillo(140, 110, 16) + brillo(590, 130, 14) +
            linea('M324,252 Q392,282 406,330') + linea('M236,252 Q216,350 242,430') +
            f'<path d="M386,300 L430,300 L422,382 L394,382Z" fill="#e4f3fb" stroke="{TINTA}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M391,326 q8,-8 16,0 t16,0 L422,380 L394,380Z" fill="#9ed2ef" opacity=".85"/>'
            '<path d="M486,200 q-10,18 0,28 q10,-10 0,-28z" fill="#8fc7ec"/><path d="M530,250 q-8,15 0,23 q8,-8 0,-23z" fill="#8fc7ec"/><path d="M470,262 q-7,12 0,19 q7,-7 0,-19z" fill="#8fc7ec"/>')


def d_hombros():
    fl = lambda x: (linea(f'M{x},176 L{x},238', 5) + linea(f'M{x - 13},224 L{x},240 L{x + 13},224', 5))
    return (adulto(350, 'cerrados') + fl(250) + fl(450) + brillo(150, 140, 16) + brillo(560, 120, 14) +
            linea('M300,252 Q290,350 310,430') + linea('M400,252 Q410,350 390,430'))


def d_mano_pecho():
    return (adulto(350, 'cerrados') + corazon(350, 372, 30) + brillo(150, 150, 14) + brillo(560, 140, 16) +
            ''.join(linea(f'M{350 + dx},{372 + dy} l{dx * .35:.0f},{dy * .35:.0f}', 4) for dx, dy in [(-60, -20), (60, -20), (0, -62)]) +
            linea('M400,252 Q330,296 346,326') + f'<circle cx="346" cy="330" r="13" fill="#fff" stroke="{TINTA}" stroke-width="4.5"/>' +
            linea('M300,252 Q286,350 304,430'))


def d_piensa():
    nube = [(440, 112, 40), (492, 90, 42), (540, 116, 38), (496, 140, 38)]
    return (adulto(240, 'feliz') + brillo(140, 90, 14) + brillo(610, 230, 14) +
            ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{TINTA}" stroke-width="4.5"/>' for x, y, r in nube) +
            ''.join(f'<circle cx="{x}" cy="{y}" r="{r - 2}" fill="#fff"/>' for x, y, r in nube) +
            f'<circle cx="340" cy="200" r="8" fill="#fff" stroke="{TINTA}" stroke-width="4"/><circle cx="372" cy="170" r="12" fill="#fff" stroke="{TINTA}" stroke-width="4"/>' +
            corazon(490, 118, 28) + linea('M196,252 Q176,350 200,430') + linea('M284,252 Q304,350 280,430'))


def d_cierre():
    return corazon(350, 300, 70) + brillo(190, 200, 22) + brillo(520, 180, 18) + brillo(170, 420, 14, '#f7e8a0') + brillo(540, 440, 16, '#f7e8a0')


DIBUJOS = {'titulo_adulto': d_titulo_adulto, 'respira': d_respira, 'agua': d_agua, 'hombros': d_hombros, 'mano_pecho': d_mano_pecho, 'piensa': d_piensa, 'titulo': d_titulo, 'escuchar': d_escuchar, 'ahi': d_ahi, 'promesa': d_promesa, 'rie': d_rie,
           'perdon': d_perdon, 'abrazo': d_abrazo, 'creiste': d_creiste, 'cierre': d_cierre}


# ───────────────────────── escena de lino y tarjetas ─────────────────────────
def lino():
    def concha(x, y, a, t):
        rid = ''.join(f'<path d="M0,0 L{t * 1.1 * k:.1f},{-t * (1.15 - abs(k) * .35):.1f}" stroke="#c4b199" stroke-width="2.6" fill="none"/>' for k in (-.8, -.4, 0, .4, .8))
        return (f'<g transform="translate({x},{y}) rotate({a})"><path d="M0,6 L{-t * .95},{-t * .85} Q0,{-t * 1.7} {t * .95},{-t * .85}Z" fill="#f1e5d3" stroke="#b9a68c" stroke-width="3" stroke-linejoin="round"/>'
                f'{rid}<rect x="{-t * .22}" y="2" width="{t * .44}" height="{t * .22}" rx="3" fill="#e2d3bc" stroke="#b9a68c" stroke-width="2"/></g>')
    ssh = ''.join(concha(x, y, a, t) for x, y, a, t in [(1000, 860, 24, 64), (1030, 1010, -16, 52), (960, 1120, 38, 46), (1015, 700, -32, 44), (70, 1230, 20, 54), (40, 520, -20, 40)])
    lav = (linea('M940,640 Q972,500 1004,330', 4).replace(TINTA, '#7e8a62') +
           ''.join(f'<ellipse cx="{1004 - i * 6.2 + (-1) ** i * 9}" cy="{340 + i * 24}" rx="7" ry="14" transform="rotate({(-1) ** i * 22} {1004 - i * 6.2} {340 + i * 24})" fill="#8f79ad"/>' for i in range(11)))
    pw, ph = CW * ESC, CH * ESC
    px, py = CX + CW / 2 - pw / 2, CY + CH / 2 - ph / 2
    pila = ''.join(f'<rect x="{px + dx}" y="{py + dy}" width="{pw}" height="{ph}" rx="50" fill="#fdfcf8" stroke="#ddd5c6" stroke-width="2" transform="rotate({a} {CX + CW / 2} {CY + CH / 2})" filter="url(#sombra)"/>'
                   for dx, dy, a in [(-6, 18, -2.2), (9, 11, 1.8), (-3, 5, -0.8)])
    rng = np.random.default_rng(7)
    polvo = ''.join(f'<circle cx="{rng.integers(30, 1050)}" cy="{rng.integers(40, 1880)}" r="{rng.uniform(1.4, 3.2):.1f}" fill="#fff" opacity="{rng.uniform(.4, .85):.2f}"/>' for _ in range(70))
    return f"""<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">
<defs>
<filter id="sombra" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#5a4630" flood-opacity=".30"/></filter>
<filter id="tela" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.012 0.006" numOctaves="3" seed="9" result="pl"/>
 <feDiffuseLighting in="pl" lighting-color="#fff2dc" surfaceScale="9" result="luz"><feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting>
 <feTurbulence type="fractalNoise" baseFrequency="0.02 0.95" numOctaves="2" seed="3" result="h1"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.95 0.02" numOctaves="2" seed="5" result="h2"/>
 <feBlend in="h1" in2="h2" mode="multiply" result="hilo"/>
 <feColorMatrix in="hilo" type="matrix" values="0 0 0 0 .55  0 0 0 0 .47  0 0 0 0 .36  0 0 0 .5 0" result="hilo2"/>
 <feComposite in="hilo2" in2="luz" operator="over"/>
</filter></defs>
<rect width="{W}" height="{H}" fill="#d9ccb7"/>
<rect width="{W}" height="{H}" filter="url(#tela)" opacity=".92"/>
<rect width="{W}" height="{H}" fill="#e9dcc6" opacity=".30"/>
{lav}{ssh}{pila}{polvo}</svg>"""


def tarjeta_html(k, texto, dibujo, tamano, extra=''):
    ang = INCLINA[k % len(INCLINA)]
    lineas = ''.join(f'<div>{t}</div>' for t in texto.split('\n'))
    return (f'<div class="tarjeta" id="t{k}" style="transform:rotate({ang}deg) scale({ESC})">'
            f'<div class="tx" style="font-size:{tamano}px">{lineas}</div>'
            f'<svg viewBox="0 0 700 600" width="700" height="600" style="position:absolute;left:-42px;top:300px;width:784px;height:672px">{DIBUJOS[dibujo]()}</svg>{extra}</div>')


def pagina(p):
    ft = f'file://{os.path.join(RAIZ, "anuncios", "estilo-citas", "caveat-latin-700-normal.woff2")}'
    tarjs = [(p['titulo'], p.get('titulo_dibujo', 'titulo'), 72)] + [(t['texto'], t['dibujo'], 66) for t in p['tarjetas']]
    cuerpo = ''.join(tarjeta_html(k, tx, di, tam) for k, (tx, di, tam) in enumerate(tarjs))
    k = len(tarjs)
    cierre = (f'<div class="tarjeta" id="t{k}" style="transform:rotate({INCLINA[k % len(INCLINA)]}deg) scale({ESC})">'
              f'<div class="tx" style="font-size:74px"><div>{p.get("cierre", "Esencia de Hoy")}</div></div>'
              f'<svg viewBox="0 0 700 600" width="700" height="600" style="position:absolute;left:-42px;top:300px;width:784px;height:672px">{d_cierre()}</svg>'
              f'<div class="pie">{p.get("pie", "Guárdalo y compártelo")}</div></div>')
    css = (f"@font-face{{font-family:Caveat;font-weight:700;src:url({ft})}}"
           f"html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#d9ccb7}}"
           f".tarjeta{{position:absolute;left:{CX}px;top:{CY}px;width:{CW}px;height:{CH}px;border-radius:46px;background:#fdfcf8;"
           f"border:2px solid #e4dccd;box-sizing:border-box;box-shadow:0 22px 34px rgba(80,58,34,.30);overflow:hidden}}"
           f".tx{{position:absolute;left:40px;right:40px;top:92px;text-align:center;font-family:Caveat,cursive;font-weight:700;color:{TINTA};line-height:1.12}}"
           f".pie{{position:absolute;left:0;right:0;top:700px;text-align:center;font-family:Caveat,cursive;font-weight:700;font-size:44px;color:#8a857d}}")
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{lino()}{cuerpo}{cierre}</body></html>', k + 1


# ───────────────────────── polvo de brillo y sonido ─────────────────────────
def brillos_video(ruta, seg=6.0):
    """Video en blanco y negro (se mezcla con «screen»): puntos que titilan y suben muy despacio. Se repite sin saltos."""
    w, h = 540, 960
    n = int(seg * FPS)
    rng = np.random.default_rng(11)
    m = 90
    x = rng.uniform(0, w, m); y0 = rng.uniform(0, h, m)
    ciclos = rng.integers(1, 4, m); fase = rng.uniform(0, 1, m); tam = rng.choice([1, 1, 2, 2, 3], m)
    vel = rng.uniform(4, 14, m)
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', ruta], stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        a = np.zeros((h, w), np.uint8)
        br = np.clip(np.sin(2 * np.pi * (ciclos * t / seg + fase)), 0, 1) ** 3
        yy = (y0 - vel * t) % h
        for i in range(m):
            v = int(255 * br[i])
            if v < 20:
                continue
            xi, yi, r = int(x[i]), int(yy[i]), int(tam[i])
            a[max(yi - r, 0):yi + r + 1, max(xi - r, 0):xi + r + 1] = v
            if r >= 2:
                a[max(yi - 3 * r, 0):yi + 3 * r + 1, xi] = v // 2
                a[yi, max(xi - 3 * r, 0):xi + 3 * r + 1] = v // 2
        pr.stdin.write(a.tobytes())
    pr.stdin.close(); pr.wait()


def papel_suena(wav_in, tiempos, wav_out, semilla=3):
    """Suma a la música un «shhh» de papel en cada cambio de tarjeta."""
    with wave.open(wav_in, 'rb') as w:
        sr, nc, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float64).reshape(-1, nc) / 32768
    rng = np.random.default_rng(semilla)
    for t0 in tiempos:
        L = int(.42 * sr)
        r = rng.standard_normal(L)
        f = np.fft.rfftfreq(L, 1 / sr)
        banda = np.exp(-((np.log(f + 1) - np.log(3200)) ** 2) / (2 * .55 ** 2))
        r = np.fft.irfft(np.fft.rfft(r) * banda, L)
        tt = np.arange(L) / sr
        r *= (1 - np.exp(-tt / .02)) * np.exp(-tt / .12)
        r = r / (np.abs(r).max() + 1e-9) * 0.30
        i = int(t0 * sr)
        if i + L < len(x):
            x[i:i + L, :] += r[:, None]
    x = np.clip(x, -1, 1)
    with wave.open(wav_out, 'wb') as w:
        w.setnchannels(nc); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    return wav_out


# ───────────────────────── armado ─────────────────────────
def render(p, carpeta, trabajo, audio_citas):
    html, n = pagina(p)
    ruta = os.path.join(trabajo, p['id'] + '_baraja.html')
    open(ruta, 'w', encoding='utf-8').write(html)
    seg = float(p.get('segundos', 2.5))
    inicio = float(p.get('inicio', 2.8))
    salen = [inicio + seg * i for i in range(n - 1)]          # momento en que cada tarjeta (menos la última) empieza a irse
    dur = salen[-1] + float(p.get('final', 4.4))
    base = os.path.join(trabajo, 'base.png')
    capas = []
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pag = nav.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        pag.goto('file://' + ruta)
        pag.evaluate('document.fonts.ready')
        pag.wait_for_timeout(600)
        pag.add_style_tag(content='.tarjeta{visibility:hidden}')
        pag.screenshot(path=base)
        for k in range(n):
            pag.evaluate(f"document.querySelectorAll('.tarjeta').forEach(e=>e.style.setProperty('visibility', e.id==='t{k}'?'visible':'hidden','important'))")
            # lámina para Facebook e Instagram: fondo + tarjeta, recorte 4:5
            comp = os.path.join(trabajo, f'comp{k}.png')
            pag.screenshot(path=comp)
            Image.open(comp).convert('RGB').crop((0, 285, W, 285 + 1350)).save(os.path.join(carpeta, f'slide-{k + 1}.jpg'), quality=92)
            if k == 0:
                Image.open(comp).convert('RGB').save(os.path.join(carpeta, 'story.jpg'), quality=93)
            # capa transparente de la tarjeta sola (para el video)
            pag.evaluate("document.body.style.background='transparent';document.documentElement.style.background='transparent'")
            pag.evaluate("document.querySelector('svg[width=\"1080\"]').style.visibility='hidden'")
            png = os.path.join(trabajo, f'carta{k}.png')
            pag.screenshot(path=png, omit_background=True)
            pag.evaluate("document.querySelector('svg[width=\"1080\"]').style.visibility='visible'")
            pag.evaluate("document.body.style.background='#d9ccb7';document.documentElement.style.background='#d9ccb7'")
            capas.append(png)
        nav.close()
    Image.open(os.path.join(carpeta, 'slide-1.jpg')).save(os.path.join(carpeta, 'post.jpg'), quality=92)
    Image.open(os.path.join(carpeta, 'story.jpg')).save(os.path.join(carpeta, 'cover.jpg'), quality=90)

    if os.environ.get('SOLO_LAMINAS'):          # para revisar los dibujos sin esperar el video
        return dur
    # base del video = fondo + pila (sin tarjeta superior): ya está en base.png (las tarjetas estaban ocultas)
    sp = os.path.join(trabajo, 'brillos.mp4')
    brillos_video(sp)
    modo, semilla = p.get('audio', ['calido', 51])
    entradas = [0.0] + salen
    wav = audio_citas.audio(dur, entradas[1:], os.path.join(trabajo, p['id']), modo, semilla)
    wav = papel_suena(wav, salen, os.path.join(trabajo, p['id'] + '_papel.wav'))

    ent = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', base]
    for png in capas:
        ent += ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', png]
    ent += ['-stream_loop', '-1', '-t', f'{dur:.2f}', '-i', sp, '-i', wav]
    filtros = ['[0:v]format=rgba[b0]']
    ultimo = 'b0'
    orden = list(range(n - 1, -1, -1))                          # de abajo hacia arriba: cierre, ..., título
    for j, k in enumerate(orden):
        if k < n - 1:
            L = salen[k]
            filtros.append(f'[{k + 1}:v]format=rgba,fade=t=out:st={L:.2f}:d=0.45:alpha=1[c{k}]')
            mov = (f"overlay=x='if(lt(t,{L:.2f}),0,1250*pow(min((t-{L:.2f})/0.5,1),2))':"
                   f"y='if(lt(t,{L:.2f}),0,-90*min((t-{L:.2f})/0.5,1))':format=auto:eval=frame")
        else:
            filtros.append(f'[{k + 1}:v]format=rgba[c{k}]')
            mov = 'overlay=0:0:format=auto'
        filtros.append(f'[{ultimo}][c{k}]{mov}[b{j + 1}]')
        ultimo = f'b{j + 1}'
    filtros.append(f'[{ultimo}]format=yuv420p[vv]')
    filtros.append(f'[{n + 1}:v]scale={W}:{H},format=yuv420p[sp]')
    filtros.append('[vv][sp]blend=c0_mode=screen:c0_opacity=0.8:c1_mode=normal:c1_opacity=1:c2_mode=normal:c2_opacity=1[mz]')
    filtros.append(f"[mz]scale=w='trunc({W}*(1+0.0022*t)/2)*2':h=-2:eval=frame:flags=bicubic,crop={W}:{H},"
                   f"fade=t=in:st=0:d=0.5,fade=t=out:st={dur - 0.6:.2f}:d=0.6,format=yuv420p[v]")
    destino = os.path.join(carpeta, 'reel.mp4.parte.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ent, '-filter_complex', ';'.join(filtros), '-map', '[v]', '-map', f'{n + 2}:a',
                    '-af', 'loudnorm=I=-17:TP=-2:LRA=7', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
                    '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-t', f'{dur:.2f}', '-movflags', '+faststart', destino], check=True)
    os.replace(destino, os.path.join(carpeta, 'reel.mp4'))
    return dur
