#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retos de respiración con contador y niveles (estilo de ESTILO-RETO-CON-NIVELES.md), hechos con código propio:
sin imágenes de IA, sin Flow y sin música de terceros. Todo se dibuja cuadro por cuadro y el sonido se sintetiza (audio_reto.py).
 - T01 «enseña» (valor): reto «Exhala largo» de Calma Mental: 3 vueltas de 10 s (inhala 4, exhala 6), olas que se aplanan, 3 niveles.
 - T02 «vende»: gancho de dolor, una vuelta de prueba y tarjeta de oferta (lo que trae la guía, precio y WhatsApp).
Cada pieza sale en <salida>/<ID>/: reel.mp4 (1080x1920 con sonido), cover.jpg y story.jpg.
Uso: python3 build_reto.py <carpeta_salida> [ID ...]      (sin ID: T01 y T02)
     python3 build_reto.py <carpeta_salida> T01 --cuadros 4.5 9 20   (guarda esos instantes en <salida>/<ID>/prueba_*.png, sin video)"""
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import audio_reto

W, H = 1080, 1920
FPS = 30
FD = '/usr/share/fonts/truetype/google-fonts'
ANTON = FD + '/ofl/anton/Anton-Regular.ttf'
POP_B = FD + '/Poppins-Bold.ttf'
POP_M = FD + '/Poppins-Medium.ttf'

# Colores: tormenta (inicio) -> calma (final).
TORM_ARR, TORM_ABA = np.array((26, 16, 51), np.float32), np.array((59, 31, 74), np.float32)
CALM_ARR, CALM_ABA = np.array((14, 42, 58), np.float32), np.array((31, 95, 107), np.float32)
CALIDO = np.array((242, 184, 128), np.float32)
BLANCO = (255, 255, 255)
NAVY = (18, 14, 48)
MENTA = (127, 227, 200)
AMBAR = (255, 210, 127)
CORAL = (255, 143, 163)
CX, CY = W // 2, 1195          # centro del círculo que respira
R_MIN, R_MAX = 125, 215
BANDA_Y = 700                  # centro de las olas

# ---------------------------------------------------------------- piezas
WA = '311 708 2179'
PIEZAS = {
    'T01': dict(tipo='ensena', dur=41.0, t0=4.0, ciclos=3, niveles=['OLEAJE', 'BRISA', 'CALMA'],
                titulo='EXHALA LARGO',
                tema='Valor · reto «Exhala largo» (Calma Mental): 3 vueltas, inhala 4 / exhala 6',
                campanas=[(4.0, 698.5, 0.14), (14.0, 880.0, 0.17), (24.0, 1046.5, 0.17), (36.3, 1318.5, 0.10)],
                acorde=34.0, cover=9.0),
    'T02': dict(tipo='vende', dur=26.0, t0=3.0, ciclos=1, niveles=None,
                tema='Venta · «¿Tu cabeza no se apaga de noche?»: prueba de 10 s y oferta de Calma Mental $9.000',
                campanas=[(3.0, 698.5, 0.14), (13.0, 1046.5, 0.16), (16.0, 784.0, 0.12), (16.8, 880.0, 0.12), (17.6, 987.8, 0.12),
                          (18.4, 1108.7, 0.12), (19.6, 1568.0, 0.14), (21.4, 1318.5, 0.10)],
                acorde=13.0, cover=1.8),
}


# ---------------------------------------------------------------- utilidades
_F = {}


def F(ruta, tam):
    if (ruta, tam) not in _F:
        _F[(ruta, tam)] = ImageFont.truetype(ruta, tam)
    return _F[(ruta, tam)]


def ss(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ap(t, t_in, t_out=None, d=0.4, dout=0.3):
    """(opacidad, desplazamiento en y) de un elemento que entra en t_in y sale en t_out."""
    a = ss((t - t_in) / d)
    if t_out is not None:
        a *= 1 - ss((t - t_out) / dout)
    return a, (1 - ss((t - t_in) / d)) * 16


def mezcla(a, b, k):
    return tuple(int(round(a[i] * (1 - k) + b[i] * k)) for i in range(3))


def texto(d, xy, s, ruta, tam, color, a=1.0, ancla='mm'):
    if a > 0.004:
        d.text(xy, s, font=F(ruta, tam), fill=(*color, int(255 * min(a, 1.0))), anchor=ancla)


def pastilla(d, caja, relleno, a, radio=44):
    if a > 0.004:
        d.rounded_rectangle(caja, radius=radio, fill=(*relleno[:3], int(relleno[3] * a)) if len(relleno) == 4 else (*relleno, int(255 * a)))


# ---------------------------------------------------------------- fondo
_YY, _XX = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
_G = np.linspace(0, 1, H // 2, dtype=np.float32)[:, None, None]
_TORM = (TORM_ARR * (1 - _G) + TORM_ABA * _G) * np.ones((1, W // 2, 1), np.float32)
_CALM = (CALM_ARR * (1 - _G) + CALM_ABA * _G) * np.ones((1, W // 2, 1), np.float32)
_D2 = (_XX - CX / 2) ** 2 + (_YY - CY / 2) ** 2
_RUIDO = [np.random.default_rng(s).integers(-2, 3, (H, W, 1), dtype=np.int8) for s in range(6)]


def fondo(k, r_brillo, fuerza):
    base = _TORM * (1 - k) + _CALM * k
    s = max(r_brillo, 40.0) * 1.1
    luz = np.exp(-_D2 / (2 * (s / 2) ** 2))[:, :, None] * CALIDO * (fuerza * (0.10 + 0.26 * k))
    a = np.clip(base + luz, 0, 255).astype(np.uint8)
    return Image.fromarray(a).resize((W, H), Image.BICUBIC)


# ---------------------------------------------------------------- olas
def olas(img, t, k, a):
    """Tres olas: la principal se agita al inicio y se aplana con la calma."""
    if a < 0.004:
        return
    y0, y1 = BANDA_Y - 270, BANDA_Y + 270
    caja = (0, y0, W, y1)
    sub = img.crop(caja).resize((W * 2, (y1 - y0) * 2), Image.BILINEAR)
    xs = np.arange(0, W + 8, 6, dtype=np.float32)
    col = mezcla(CORAL, AMBAR, k * 2) if k < 0.5 else mezcla(AMBAR, MENTA, (k - 0.5) * 2)

    def trazo(pts, ancho, alfa):
        # Máscara opaca y después se aplica la transparencia: así los tramos no se oscurecen al cruzarse.
        m = Image.new('L', sub.size, 0)
        ImageDraw.Draw(m).line(pts, fill=255, width=ancho, joint='curve')
        sub.paste(col, (0, 0), m.point(lambda v: int(v * alfa)))

    for j, (esc, fase, alfa, ancho) in enumerate(((0.55, 1.9, 0.22, 10), (0.8, 0.8, 0.35, 12), (1.0, 0.0, 1.0, 12))):
        amp = (118 * (1 - k) + 24 * k) * esc
        base = amp * np.sin(2 * np.pi * xs / 640 - 2.3 * t * (1 - 0.55 * k) + fase)
        agita = (1 - k) ** 1.4 * (46 * np.sin(2 * np.pi * xs / 190 + 5.1 * t + fase) + 30 * np.sin(2 * np.pi * xs / 97 - 7.3 * t + 1.3 + fase)
                                  + 16 * np.sin(2 * np.pi * xs / 53 + 9.7 * t)) * esc
        ys = (BANDA_Y - y0) + base + agita
        pts = [(float(x) * 2, float(y) * 2) for x, y in zip(xs, ys)]
        if j == 2:
            trazo(pts, 44, 0.22 * a)
            trazo(pts, 26, 0.43 * a)
        trazo(pts, ancho * 2, alfa * a)
    img.paste(sub.resize((W, y1 - y0), Image.LANCZOS), (0, y0))


# ---------------------------------------------------------------- círculo que respira
def radio_en(tc, inh=4.0, exh=6.0):
    if tc < inh:
        return R_MIN + (R_MAX - R_MIN) * ss(tc / inh)
    return R_MAX - (R_MAX - R_MIN) * ss((tc - inh) / exh)


def circulo(img, r, k, a, palabra, numero):
    if a < 0.004:
        return
    lado = 340
    caja = (CX - lado, CY - lado, CX + lado, CY + lado)
    sub = img.crop(caja).resize((lado * 4, lado * 4), Image.BILINEAR)
    d = ImageDraw.Draw(sub, 'RGBA')
    c = mezcla((150, 110, 225), (110, 215, 195), k)
    m = lado * 2
    for dr, al in ((58, 30), (30, 62)):
        d.ellipse((m - (r + dr) * 2, m - (r + dr) * 2, m + (r + dr) * 2, m + (r + dr) * 2), fill=(*c, int(al * a)))
    d.ellipse((m - r * 2, m - r * 2, m + r * 2, m + r * 2), fill=(*c, int(238 * a)))
    ri = r * 0.80
    d.ellipse((m - ri * 2, m - ri * 2, m + ri * 2, m + ri * 2), fill=(255, 255, 255, int(34 * a)))
    img.paste(sub.resize((lado * 2, lado * 2), Image.LANCZOS), (caja[0], caja[1]))
    d2 = ImageDraw.Draw(img, 'RGBA')
    if palabra:
        texto(d2, (CX, CY - 56), palabra, POP_B, 40, NAVY, a)
    if numero:
        texto(d2, (CX, CY + 22), str(numero), ANTON, 118, NAVY, a)


def tramo(t, t0, ciclos, inh=4.0, exh=6.0):
    """(índice de vuelta, palabra, número, radio) del reto en el instante t, o None si no está dentro."""
    dur = (inh + exh) * ciclos
    if t < t0 or t >= t0 + dur:
        return None
    tc = (t - t0) % (inh + exh)
    v = int((t - t0) // (inh + exh))
    if tc < inh:
        return v, 'INHALA', min(int(tc) + 1, int(inh)), radio_en(tc)
    return v, 'EXHALA', min(int(tc - inh) + 1, int(exh)), radio_en(tc)


# ---------------------------------------------------------------- piezas sueltas de interfaz
def reloj(d, t, p, a):
    if a < 0.004:
        return
    seg = int(min(max(t - p['t0'], 0), p['ciclos'] * 10))
    pastilla(d, (CX - 150, 340, CX + 150, 428), (255, 255, 255, 40), a, 44)
    texto(d, (CX, 385), f'{seg // 60}:{seg % 60:02d}', POP_B, 60, BLANCO, a)


def niveles(d, t, p, v, final, a):
    if a < 0.004:
        return
    ancho, sep = 300, 30
    x0 = (W - (3 * ancho + 2 * sep)) // 2
    cols = (CORAL, AMBAR, MENTA)
    for i, nom in enumerate(p['niveles']):
        x = x0 + i * (ancho + sep)
        hecho = final or (v is not None and i < v)
        activo = (not final) and v is not None and i == v
        if activo:
            pulso = 0.78 + 0.22 * (0.5 + 0.5 * math.sin(2 * math.pi * t / 2.0))
            pastilla(d, (x, 1475, x + ancho, 1565), (*cols[i], int(255 * pulso)), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 40, NAVY, a)
        elif hecho:
            pastilla(d, (x, 1475, x + ancho, 1565), (*cols[i], 190), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 40, NAVY, a)
        else:
            pastilla(d, (x, 1475, x + ancho, 1565), (255, 255, 255, 34), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 40, BLANCO, a * 0.55)


def chulo(d, x, y, color, a):
    d.line([(x, y), (x + 15, y + 17), (x + 42, y - 20)], fill=(*color, int(255 * a)), width=10, joint='curve')


# ---------------------------------------------------------------- cuadro T01 (enseña)
def cuadro_ensena(p, t):
    t0, n = p['t0'], p['ciclos']
    t1 = t0 + 10.0 * n
    k = ss((t - t0) / (10.0 * n))
    tr = tramo(t, t0, n)
    # Brillo: sigue al círculo.
    r_actual = tr[3] if tr else (R_MIN + 20 if t >= t1 else R_MIN)
    img = fondo(k, r_actual * 1.7, 1.0)
    # Olas siempre; se calman con k.
    olas(img, t, k, 1.0)
    d = ImageDraw.Draw(img, 'RGBA')

    # Título: «EXHALA LARGO» durante el reto, «¡LISTO!» al terminar.
    a_t, dy_t = ap(t, 0.1, t1, 0.5, 0.3)
    texto(d, (CX, 235 + dy_t), p['titulo'], ANTON, 136, BLANCO, a_t)
    a_l, dy_l = ap(t, t1, None, 0.45)
    texto(d, (CX, 235 + dy_l), '¡LISTO!', ANTON, 150, MENTA, a_l)
    # Reloj
    a_r = ap(t, 0.5, None, 0.5)[0]
    reloj(d, t, p, a_r)

    # Introducción (0 a 4 s): el número de tensión.
    a1, dy1 = ap(t, 0.3, 3.5, 0.5, 0.35)
    texto(d, (CX, 1060 + dy1), 'Ponle un número', POP_B, 74, BLANCO, a1)
    texto(d, (CX, 1150 + dy1), 'a tu tensión, del 1 al 10.', POP_B, 74, BLANCO, a1)
    a2, dy2 = ap(t, 1.9, 3.5, 0.5, 0.35)
    texto(d, (CX, 1290 + dy2), 'Después respira conmigo 30 segundos.', POP_M, 40, (255, 226, 190), a2)

    # Círculo que respira (3,4 s en adelante; sale al terminar)
    if tr:
        a_c = ss((t - 3.4) / 0.6)
        circulo(img, tr[3], k, a_c, tr[1], tr[2])
    elif t >= t1:
        a_c = 1 - ss((t - t1 - 0.4) / 0.8)
        circulo(img, R_MIN + 20 + 6 * math.sin(2 * math.pi * (t - t1) / 4.0), 1.0, a_c, '', '')
    elif t > 3.4:
        circulo(img, R_MIN, 0.0, ss((t - 3.4) / 0.6), '', '')
    d = ImageDraw.Draw(img, 'RGBA')

    # Niveles y aviso de seguridad (durante el reto); luego la pregunta final y la línea de WhatsApp.
    a_n = ap(t, 0.8, t1 + 1.8, 0.5, 0.35)[0]
    v = tr[0] if tr else None
    niveles(d, t, p, v, t >= t1, a_n)
    a_s = ap(t, 0.8, t1 + 1.8, 0.5, 0.35)[0]
    texto(d, (CX, 1625), 'Hazlo sentado. Si te mareas, respira normal.', POP_M, 35, BLANCO, a_s * 0.88)

    tq = t1 + 2.0
    aq, dyq = ap(t, tq, None, 0.55)
    texto(d, (CX, 1030 + dyq), '¿QUÉ NÚMERO', ANTON, 124, BLANCO, aq)
    texto(d, (CX, 1175 + dyq), 'ERES AHORA?', ANTON, 124, MENTA, aq)
    ab, dyb = ap(t, tq + 1.1, None, 0.5)
    texto(d, (CX, 1330 + dyb), 'Del 1 al 10. Compáralo con el de antes.', POP_M, 42, (255, 226, 190), ab)
    ac, dyc = ap(t, tq + 2.4, None, 0.5)
    pastilla(d, (80, 1465 + dyc, W - 80, 1630 + dyc), (255, 255, 255, 30), ac, 34)
    texto(d, (CX, 1515 + dyc), 'Si quieres las tarjetas de Calma Mental,', POP_M, 38, BLANCO, ac)
    texto(d, (CX, 1573 + dyc), f'escribe CALMA por WhatsApp · {WA}', POP_B, 40, AMBAR, ac)
    return img


# ---------------------------------------------------------------- cuadro T02 (vende)
def cuadro_vende(p, t):
    t0 = p['t0']
    t1 = t0 + 10.0
    t_of = 15.3                       # empieza la tarjeta de oferta
    k = ss((t - t0) / 10.0)
    tr = tramo(t, t0, 1)
    r_actual = tr[3] if tr else R_MIN
    brillo = 1.0 if t < t_of else 1.0
    img = fondo(k, r_actual * 1.7 if t < t_of else 380, brillo)
    a_ol = 1 - ss((t - (t_of - 0.4)) / 0.8)
    olas(img, t, k, a_ol)
    d = ImageDraw.Draw(img, 'RGBA')

    # Gancho (0 a 3 s)
    ag, dyg = ap(t, 0.1, t0 - 0.2, 0.45, 0.3)
    texto(d, (CX, 190 + dyg), '¿TU CABEZA NO SE', ANTON, 120, BLANCO, ag)
    texto(d, (CX, 330 + dyg), 'APAGA DE NOCHE?', ANTON, 120, CORAL, ag)
    ag2, dyg2 = ap(t, 1.2, t0 - 0.2, 0.5, 0.3)
    texto(d, (CX, 1500 + dyg2), 'A mucha gente le pasa.', POP_B, 58, BLANCO, ag2)
    texto(d, (CX, 1585 + dyg2), 'Prueba esto 10 segundos.', POP_M, 46, (255, 226, 190), ag2)

    # Prueba (3 a 13 s)
    ap1, dyp = ap(t, t0, t1, 0.5, 0.3)
    texto(d, (CX, 235 + dyp), 'PRUÉBALO AHORA', ANTON, 124, BLANCO, ap1)
    reloj(d, t, p, ap(t, t0, t1 + 0.4, 0.4, 0.3)[0])
    if tr:
        circulo(img, tr[3], k, ss((t - t0) / 0.5), tr[1], tr[2])
    elif t < t0:
        circulo(img, R_MIN + 5 * math.sin(2 * math.pi * t / 3.0), 0.0, 0.45 * ss(t / 0.8), '', '')
    elif t >= t1:
        circulo(img, R_MIN + 12, 1.0, 1 - ss((t - t1 - 0.2) / 0.7), '', '')
    d = ImageDraw.Draw(img, 'RGBA')
    ah = ap(t, t0 + 0.3, t1, 0.5, 0.3)[0]
    texto(d, (CX, 1520), 'Inhala por la nariz contando 4.', POP_M, 40, BLANCO, ah * 0.92)
    texto(d, (CX, 1575), 'Exhala por la boca contando 6.', POP_M, 40, BLANCO, ah * 0.92)
    texto(d, (CX, 1635), 'Hazlo sentado. Si te mareas, respira normal.', POP_M, 32, BLANCO, ah * 0.78)
    al, dyl = ap(t, t1, t_of - 0.3, 0.45, 0.3)
    texto(d, (CX, 235 + dyl), '¡LISTO!', ANTON, 150, MENTA, al)
    # Puente
    apu, dyu = ap(t, t1 + 0.9, t_of - 0.3, 0.5, 0.35)
    texto(d, (CX, 1130 + dyu), 'Eso es 1 de los 10', POP_B, 62, BLANCO, apu)
    texto(d, (CX, 1215 + dyu), 'ejercicios de Calma Mental.', POP_B, 62, MENTA, apu)

    # Oferta (desde 15,3 s)
    ao, dyo = ap(t, t_of, None, 0.5)
    texto(d, (CX, 200 + dyo), 'CALMA MENTAL', ANTON, 142, BLANCO, ao)
    texto(d, (CX, 300 + dyo), 'Guía en PDF · 25 páginas', POP_M, 42, (255, 226, 190), ap(t, t_of + 0.3, None, 0.5)[0])
    items = [(16.0, '10 ejercicios de 1 a 15 minutos', None), (16.8, 'Plan de 21 días', None),
             (17.6, '5 bonos para imprimir', '24 tarjetas de calma de 1 minuto y ritual de la noche'),
             (18.4, '7 situaciones del día a día', None)]
    y = 430
    for ti, s, sub in items:
        ai, dyi = ap(t, ti, None, 0.45)
        chulo(d, 118, y + dyi, MENTA, ai)
        texto(d, (190, y + dyi), s, POP_B, 44, BLANCO, ai, 'lm')
        if sub:
            texto(d, (190, y + 52 + dyi), sub, POP_M, 31, (255, 226, 190), ai * 0.95, 'lm')
            y += 40
        y += 106
    # Precio
    ap_, dyp2 = ap(t, 19.6, None, 0.5)
    texto(d, (CX, 960 + dyp2), '$9.000', ANTON, 230, AMBAR, ap_)
    texto(d, (CX, 1088 + dyp2), 'COP · precio de lanzamiento', POP_B, 40, BLANCO, ap_)
    aa, dya = ap(t, 20.2, None, 0.5)
    ant = 'antes $19.900'
    f = F(POP_M, 38)
    wl = d.textlength(ant, font=f)
    texto(d, (CX, 1150 + dya), ant, POP_M, 38, (255, 255, 255), aa * 0.85)
    d.line([(CX - wl / 2 - 4, 1150 + dya), (CX + wl / 2 + 4, 1150 + dya)], fill=(255, 150, 160, int(230 * aa)), width=5)
    texto(d, (CX, 1210 + dya), 'Pago único · descarga al instante · garantía de 7 días', POP_M, 31, BLANCO, aa * 0.88)
    # Botón de WhatsApp
    ab, dyb = ap(t, 21.4, None, 0.5)
    pastilla(d, (90, 1290 + dyb, W - 90, 1470 + dyb), (110, 215, 175, 255), ab, 54)
    texto(d, (CX, 1345 + dyb), 'Escribe CALMA por WhatsApp', POP_B, 50, NAVY, ab)
    texto(d, (CX, 1418 + dyb), WA, ANTON, 62, NAVY, ab)
    ad = ap(t, 21.8, None, 0.5)[0]
    texto(d, (CX, 1560), 'Material educativo: no reemplaza a un profesional de la salud.', POP_M, 29, BLANCO, ad * 0.8)
    return img


CUADROS = {'ensena': cuadro_ensena, 'vende': cuadro_vende}


# ---------------------------------------------------------------- salida
def a_bytes(img, n, dur, t):
    a = np.asarray(img, dtype=np.int16) + _RUIDO[n % len(_RUIDO)]
    f = min(1.0, t / 0.35) * min(1.0, max(0.0, (dur - t) / 0.5))
    if f < 1.0:
        a = (a * f)
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def audio_de(p, trabajo, id_):
    n = p['ciclos']
    ciclos = [(p['t0'] + 10.0 * i, 4.0, 6.0) for i in range(n)]
    return audio_reto.audio(p['dur'], ciclos, p['campanas'], os.path.join(trabajo, id_), acorde_t=p['acorde'], semilla=int(id_[1:]) + 20,
                            pulsos=p.get('pulsos'))


def render(id_, carpeta, trabajo):
    p = PIEZAS[id_]
    fn = CUADROS[p['tipo']]
    wav = audio_de(p, trabajo, id_)
    parte = os.path.join(carpeta, 'reel.mp4.parte.mp4')
    total = int(round(p['dur'] * FPS))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-17:TP=-2:LRA=7', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-t', f'{p["dur"]:.2f}', '-movflags', '+faststart', parte]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ultimo = None
    for i in range(total):
        t = i / FPS
        img = fn(p, t)
        pr.stdin.write(a_bytes(img, i, p['dur'], t))
        if i == int(round(p['cover'] * FPS)):
            img.convert('RGB').save(os.path.join(carpeta, 'cover.jpg'), quality=92)
        ultimo = img
        if i % 150 == 0:
            print(f'  {id_} {t:5.1f} s', flush=True)
    pr.stdin.close()
    if pr.wait() != 0:
        raise RuntimeError('ffmpeg falló')
    fn(p, p['dur'] - 0.6).convert('RGB').save(os.path.join(carpeta, 'story.jpg'), quality=93)
    os.replace(parte, os.path.join(carpeta, 'reel.mp4'))


def main():
    salida = os.path.abspath(sys.argv[1])
    args = sys.argv[2:]
    if '--cuadros' in args:
        k = args.index('--cuadros')
        tiempos = [float(x) for x in args[k + 1:]]
        ids = [a for a in args[:k]] or ['T01']
        for id_ in ids:
            carpeta = os.path.join(salida, id_); os.makedirs(carpeta, exist_ok=True)
            for tt in tiempos:
                PIEZAS_FN = CUADROS[PIEZAS[id_]['tipo']]
                PIEZAS_FN(PIEZAS[id_], tt).convert('RGB').save(os.path.join(carpeta, f'prueba_{tt:05.1f}.png'))
        print('cuadros guardados')
        return
    ids = args or list(PIEZAS)
    for id_ in ids:
        carpeta = os.path.join(salida, id_); os.makedirs(carpeta, exist_ok=True)
        with tempfile.TemporaryDirectory() as trabajo:
            render(id_, carpeta, trabajo)
        print('ok', id_, f'{PIEZAS[id_]["dur"]:.1f} s', PIEZAS[id_]['tipo'], flush=True)


if __name__ == '__main__':
    main()
