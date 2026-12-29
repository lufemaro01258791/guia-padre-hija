#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reto de crianza con contador y niveles, hecho con código propio (sin IA de imágenes, sin Flow, sin música de terceros).
Usa el mismo motor de build_reto.py (render, sonido, ruido y desvanecidos) y le suma su propia escena.
 - T03 «enseña» (valor): «Reto de escucha de 30 segundos» con los 4 gestos del capítulo 3 de «Criar a mi hija siendo padre soltero»:
   suelta lo que tienes en la mano / ponte a su altura / repite lo que entendiste / haz una sola pregunta curiosa.
Uso: python3 build_reto_crianza.py <carpeta_salida> [T03]
     python3 build_reto_crianza.py <carpeta_salida> T03 --cuadros 2.4 9 16 24 31 37 41   (guarda esos instantes, sin video)"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

import build_reto as br
from build_reto import (W, H, CX, ANTON, POP_B, POP_M, BLANCO, NAVY, MENTA, AMBAR, CORAL, F, ss, ap, mezcla, texto, pastilla, WA)

LILA = (190, 170, 255)
CREMA = (255, 226, 190)
COL = [CORAL, AMBAR, MENTA, LILA]
T0, PASO = 5.5, 7.5              # el reto empieza en 5,5 s y cada gesto dura 7,5 s (4 gestos = 30 s)
T1 = T0 + 4 * PASO               # 35,5 s: ¡LISTO!
NOMBRES = ['SUELTA', 'ALTURA', 'REPITE', 'PREGUNTA']
TITULOS = ['1 · SUELTA', '2 · PONTE A SU ALTURA', '3 · REPITE', '4 · UNA SOLA PREGUNTA']
SUBS = ['lo que tienes en la mano', 'agáchate o siéntate junto a ella', 'lo que entendiste, con tus palabras', 'curiosa, sin dar consejo']
SX0, SY0, SX1, SY1 = 60, 500, 1020, 1060      # escenario de las ilustraciones
S = 3                                          # sobremuestreo de las ilustraciones

PIEZA = dict(tipo='escucha', dur=45.0, t0=T0, ciclos=0, niveles=NOMBRES,
             tema='Valor · reto de escucha de 30 s (cap. 3 de la guía): suelta, ponte a su altura, repite, una pregunta curiosa',
             campanas=[(T0, 523.25, 0.14), (T0 + PASO, 659.25, 0.16), (T0 + 2 * PASO, 783.99, 0.16), (T0 + 3 * PASO, 1046.5, 0.17), (T1 + 0.7, 1318.5, 0.09)],
             acorde=T1 - 0.2, cover=3.5, pulsos=[T0 + i for i in range(30) if i % 1 == 0])

# ---------------------------------------------------------------- fondo cálido: del malva oscuro a un atardecer cálido
_YY, _XX = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
_G = np.linspace(0, 1, H // 2, dtype=np.float32)[:, None, None]
_A0, _A1 = np.array((38, 16, 52), np.float32), np.array((86, 38, 66), np.float32)     # inicio (arriba / abajo)
_B0, _B1 = np.array((52, 24, 62), np.float32), np.array((150, 80, 78), np.float32)    # final, más cálido
_BASE0 = (_A0 * (1 - _G) + _A1 * _G) * np.ones((1, W // 2, 1), np.float32)
_BASE1 = (_B0 * (1 - _G) + _B1 * _G) * np.ones((1, W // 2, 1), np.float32)
_D2 = (_XX - W / 4) ** 2 + (_YY - 800 / 2) ** 2


def fondo(k, fuerza):
    base = _BASE0 * (1 - k) + _BASE1 * k
    luz = np.exp(-_D2 / (2 * 330.0 ** 2))[:, :, None] * np.array((255, 190, 130), np.float32) * (fuerza * (0.10 + 0.20 * k))
    a = np.clip(base + luz, 0, 255).astype(np.uint8)
    return Image.fromarray(a).resize((W, H), Image.BICUBIC)


# ---------------------------------------------------------------- dibujo de las ilustraciones (sobremuestreado)
def capa():
    ln = Image.new('RGBA', ((SX1 - SX0) * S, (SY1 - SY0) * S), (0, 0, 0, 0))
    return ln, ImageDraw.Draw(ln)


def P(x, y):
    return ((x - SX0) * S, (y - SY0) * S)


def circ(d, x, y, r, fill):
    cx, cy = P(x, y)
    d.ellipse((cx - r * S, cy - r * S, cx + r * S, cy + r * S), fill=fill)


def cap(d, x0, y0, x1, y1, w, fill):
    """Cápsula (línea gruesa con puntas redondas)."""
    a, b = P(x0, y0), P(x1, y1)
    d.line([a, b], fill=fill, width=int(w * S))
    for (px, py) in (a, b):
        d.ellipse((px - w * S / 2, py - w * S / 2, px + w * S / 2, py + w * S / 2), fill=fill)


def rr(d, x0, y0, x1, y1, rad, fill, outline=None, ancho=0):
    a, b = P(x0, y0), P(x1, y1)
    d.rounded_rectangle((a[0], a[1], b[0], b[1]), radius=rad * S, fill=fill, outline=outline, width=int(ancho * S))


def tx(d, x, y, s, ruta, tam, color, ancla='mm'):
    px, py = P(x, y)
    d.text((px, py), s, font=F(ruta, tam * S), fill=color, anchor=ancla)


def burbuja(d, x0, y0, x1, y1, color, cola_x, arriba=False):
    rr(d, x0, y0, x1, y1, 42, color)
    # cola
    if arriba:
        pts = [P(cola_x - 24, y0 + 2), P(cola_x + 24, y0 + 2), P(cola_x + (14 if cola_x < (x0 + x1) / 2 else -14), y0 - 38)]
    else:
        pts = [P(cola_x - 24, y1 - 2), P(cola_x + 24, y1 - 2), P(cola_x + (14 if cola_x < (x0 + x1) / 2 else -14), y1 + 38)]
    d.polygon(pts, fill=color)


PIEL = (255, 214, 176, 255)
BLANCOA = (255, 255, 255, 255)
NAVYA = (*NAVY, 255)


def sprite(w, h, rad, cuerpo, angulo, cx, cy, ln, extra=None):
    """Rectángulo redondeado girado (el celular) pegado en la capa."""
    sp = Image.new('RGBA', (int((w + 40) * S), int((h + 40) * S)), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sp)
    ds.rounded_rectangle((20 * S, 20 * S, (20 + w) * S, (20 + h) * S), radius=rad * S, fill=cuerpo)
    ds.rounded_rectangle((34 * S, 44 * S, (6 + w) * S, (h - 4) * S), radius=(rad - 10) * S, fill=(70, 60, 120, 255))
    ds.ellipse((((20 + w) * S - 56 * S), 56 * S, ((20 + w) * S - 24 * S), 88 * S), fill=(255, 143, 163, 255))  # aviso rojo
    sp = sp.rotate(angulo, resample=Image.BICUBIC, expand=True)
    px, py = P(cx, cy)
    ln.alpha_composite(sp, (int(px - sp.width / 2), int(py - sp.height / 2)))


def escena_suelta(u):
    ln, d = capa()
    # mano abierta (palma + cuatro dedos + pulgar)
    cx, cy = 540, 880
    cap(d, cx - 60, cy + 10, cx + 60, cy + 10, 150, PIEL)               # palma
    for i, (dx, alt) in enumerate(((-78, 150), (-26, 185), (26, 190), (78, 160))):
        cap(d, cx + dx, cy - 20, cx + dx, cy - 20 - alt, 44, PIEL)
    cap(d, cx - 118, cy + 30, cx - 188, cy - 70, 44, PIEL)               # pulgar
    # celular que se va
    g = ss(u / 2.3)
    af = 1 - ss((u - 1.5) / 1.0)
    if af > 0.01:
        ph = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        sprite(150, 270, 30, (30, 26, 70, 255), 24 * g, 540 + 230 * g, 680 + 200 * g, ph)
        ph.putalpha(ph.split()[3].point(lambda v: int(v * af)))
        ln.alpha_composite(ph)
    # chulo al terminar
    c = ss((u - 2.7) / 0.5)
    if c > 0.01:
        r = 78 * (0.6 + 0.4 * c)
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        px, py = P(790, 640)
        do.ellipse((px - r * S, py - r * S, px + r * S, py + r * S), fill=(*MENTA, 255))
        do.line([(px - 36 * S, py + 2 * S), (px - 8 * S, py + 30 * S), (px + 40 * S, py - 28 * S)], fill=NAVYA, width=int(14 * S), joint='curve')
        ov.putalpha(ov.split()[3].point(lambda v: int(v * c)))
        ln.alpha_composite(ov)
    # texto flotante
    a = ss((u - 0.3) / 0.5) * (1 - ss((u - 2.2) / 0.5))
    if a > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        tx(ImageDraw.Draw(ov), 540, 570, 'Primero, las manos libres', POP_B, 40, (*CREMA, 255))
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a)))
        ln.alpha_composite(ov)
    return ln


def escena_altura(u):
    ln, d = capa()
    suelo = 990
    cap(d, 150, suelo + 8, 930, suelo + 8, 8, (255, 255, 255, 90))
    k = ss((u - 1.3) / 2.2)
    # niña
    xh, ancho_n, alto_n = 730, 108, 125
    cap(d, xh, suelo - 40, xh, suelo - alto_n, ancho_n, (*AMBAR, 255))
    cy_n = suelo - alto_n - 62
    circ(d, xh, cy_n, 50, PIEL)
    # papá: de pie y luego agachado
    xp = 350
    alto_p = 330 - (330 - 118) * k
    ancho_p = 150 + 44 * k
    cap(d, xp, suelo - 40, xp, suelo - alto_p, ancho_p, (*BLANCO, 255))
    cy_p = suelo - alto_p - 78
    circ(d, xp, cy_p, 64, PIEL)
    # ojos / mirada al mismo nivel
    for (x, y, r) in ((xp + 22, cy_p - 6, 7), (xh - 16, cy_n - 6, 6)):
        circ(d, x, y, r, NAVYA)
    f = ss((u - 3.7) / 0.5)
    if f > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        y = cy_n - 6
        x = xp + 70
        while x < xh - 52:
            a, b = P(x, y), P(min(x + 22, xh - 52), y)
            do.line([a, b], fill=(*CREMA, 255), width=int(6 * S))
            x += 40
        ov.putalpha(ov.split()[3].point(lambda v: int(v * f)))
        ln.alpha_composite(ov)
    # flecha hacia abajo mientras se agacha
    a = ss((u - 0.5) / 0.4) * (1 - ss((u - 3.4) / 0.5))
    if a > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        cap(do, 150, 640, 150, 790, 18, (*CREMA, 255))
        pts = [P(110, 780), P(190, 780), P(150, 840)]
        do.polygon(pts, fill=(*CREMA, 255))
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a)))
        ln.alpha_composite(ov)
    return ln


def escena_repite(u):
    ln, d = capa()
    a1 = ss((u - 0.4) / 0.5)
    if a1 > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        burbuja(do, 110, 600, 700, 740, (*AMBAR, 255), 190, False)
        tx(do, 405, 670, 'Hoy no quise ir al cole.', POP_B, 40, NAVYA)
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a1)))
        ln.alpha_composite(ov)
    a2 = ss((u - 2.8) / 0.5)
    if a2 > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        burbuja(do, 300, 830, 990, 970, (*MENTA, 255), 880, False)
        tx(do, 645, 900, 'Entonces hoy no quisiste ir.', POP_B, 40, NAVYA)
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a2)))
        ln.alpha_composite(ov)
    a3 = ss((u - 0.2) / 0.4)
    ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
    tx(ImageDraw.Draw(ov), 120, 548, 'POR EJEMPLO', POP_B, 28, (255, 255, 255, 255), 'lm')
    ov.putalpha(ov.split()[3].point(lambda v: int(v * a3 * 0.65)))
    ln.alpha_composite(ov)
    return ln


def escena_pregunta(u):
    ln, d = capa()
    a1 = ss((u - 0.2) / 0.5)
    if a1 > 0.01:
        sc = 0.75 + 0.25 * a1
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        circ(do, 285, 790, 150 * sc, (*MENTA, 255))
        tx(do, 285, 800, '?', ANTON, int(250 * sc), NAVYA)
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a1)))
        ln.alpha_composite(ov)
    a2 = ss((u - 1.4) / 0.5)
    if a2 > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        burbuja(do, 500, 660, 970, 900, (255, 255, 255, 255), 560, False)
        tx(do, 735, 740, '¿Y qué pasó', POP_B, 52, NAVYA)
        tx(do, 735, 815, 'después?', POP_B, 52, NAVYA)
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a2)))
        ln.alpha_composite(ov)
    a3 = ss((u - 4.2) / 0.5)
    if a3 > 0.01:
        ov = Image.new('RGBA', ln.size, (0, 0, 0, 0))
        tx(ImageDraw.Draw(ov), 540, 1000, 'Una sola. Después, escucha.', POP_B, 40, (*CREMA, 255))
        ov.putalpha(ov.split()[3].point(lambda v: int(v * a3)))
        ln.alpha_composite(ov)
    return ln


ESCENAS = [escena_suelta, escena_altura, escena_repite, escena_pregunta]


def pegar_escena(img, i, u, a):
    ln = ESCENAS[i](u)
    if a < 0.999:
        ln.putalpha(ln.split()[3].point(lambda v: int(v * a)))
    peq = ln.resize((SX1 - SX0, SY1 - SY0), Image.LANCZOS)
    img.paste(peq, (SX0, SY0), peq)


# ---------------------------------------------------------------- cuadro
def reloj(d, t, a):
    if a < 0.004:
        return
    seg = int(min(max(t - T0, 0), 30))
    pastilla(d, (CX - 150, 340, CX + 150, 428), (255, 255, 255, 40), a, 44)
    texto(d, (CX, 385), f'{seg // 60}:{seg % 60:02d}', POP_B, 60, BLANCO, a)


def niveles(d, t, v, final, a):
    if a < 0.004:
        return
    ancho, sep = 232, 17
    x0 = (W - (4 * ancho + 3 * sep)) // 2
    for i, nom in enumerate(NOMBRES):
        x = x0 + i * (ancho + sep)
        hecho = final or (v is not None and i < v)
        activo = (not final) and v is not None and i == v
        if activo:
            pulso = 0.78 + 0.22 * (0.5 + 0.5 * math.sin(2 * math.pi * t / 2.0))
            pastilla(d, (x, 1475, x + ancho, 1565), (*COL[i], int(255 * pulso)), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 33, NAVY, a)
        elif hecho:
            pastilla(d, (x, 1475, x + ancho, 1565), (*COL[i], 190), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 33, NAVY, a)
        else:
            pastilla(d, (x, 1475, x + ancho, 1565), (255, 255, 255, 34), a)
            texto(d, (x + ancho / 2, 1520), nom, POP_B, 33, BLANCO, a * 0.55)


def cuadro_escucha(p, t):
    k = ss((t - T0) / 30.0)
    img = fondo(k, 1.0)
    d = ImageDraw.Draw(img, 'RGBA')
    en_reto = T0 <= t < T1
    i = min(int((t - T0) // PASO), 3) if t >= T0 else None
    u = (t - T0) - (i * PASO) if i is not None else 0.0

    # Gancho (0 a 4,6 s)
    ag, dyg = ap(t, 0.2, 4.4, 0.5, 0.35)
    texto(d, (CX, 480 + dyg), 'TU HIJA TE CUENTA', ANTON, 112, BLANCO, ag)
    texto(d, (CX, 610 + dyg), 'UN PROBLEMA.', ANTON, 112, AMBAR, ag)
    ag2, dyg2 = ap(t, 1.3, 4.4, 0.5, 0.35)
    texto(d, (CX, 800 + dyg2), '¿Qué le das primero?', POP_B, 62, BLANCO, ag2)
    for j, (nom, c) in enumerate((('SOLUCIÓN', CORAL), ('ESCUCHA', MENTA), ('ABRAZO', AMBAR))):
        aj, dyj = ap(t, 2.0 + 0.3 * j, 4.4, 0.45, 0.35)
        x = 60 + j * 330
        pastilla(d, (x, 920 + dyj, x + 300, 1020 + dyj), (*c, 255), aj)
        texto(d, (x + 150, 970 + dyj), nom, POP_B, 40, NAVY, aj)
    ap1, dyp = ap(t, 4.0, T0 - 0.05, 0.4, 0.3)
    texto(d, (CX, 1190 + dyp), 'Esta noche prueba', POP_B, 66, BLANCO, ap1)
    texto(d, (CX, 1275 + dyp), '30 segundos de escucha.', POP_B, 66, AMBAR, ap1)

    # Título y reloj durante el reto
    a_t, dy_t = ap(t, T0 - 0.2, T1, 0.5, 0.3)
    texto(d, (CX, 235 + dy_t), 'RETO DE ESCUCHA', ANTON, 118, BLANCO, a_t)
    a_l, dy_l = ap(t, T1, None, 0.45)
    texto(d, (CX, 235 + dy_l), '¡LISTO!', ANTON, 150, MENTA, a_l)
    reloj(d, t, ap(t, T0 - 0.2, None, 0.5)[0])

    # Escenario y gesto actual
    if en_reto:
        a_st = ap(t, T0 - 0.2, T1, 0.5, 0.45)[0]
        pastilla(d, (SX0, SY0, SX1, SY1), (255, 255, 255, 26), a_st, 60)
        a_e = ss(u / 0.35) * (1 - ss((u - (PASO - 0.35)) / 0.35)) if i < 3 else ss(u / 0.35) * (1 - ss((t - (T1 - 0.4)) / 0.4))
        pegar_escena(img, i, u, max(a_e, 0.0) * a_st)
        d = ImageDraw.Draw(img, 'RGBA')
        a_n = ss(u / 0.4) * (1 - ss((u - (PASO - 0.3)) / 0.3)) if i < 3 else ss(u / 0.4) * (1 - ss((t - (T1 - 0.3)) / 0.3))
        texto(d, (CX, 1150), TITULOS[i], ANTON, 84 if i != 1 else 78, COL[i], a_n)
        texto(d, (CX, 1245), SUBS[i], POP_M, 44, CREMA, a_n)
        # barra de avance del gesto
        pastilla(d, (SX0, 1325, SX1, 1343), (255, 255, 255, 40), a_st, 9)
        ancho = int((SX1 - SX0) * min(u / PASO, 1.0))
        if ancho > 18:
            pastilla(d, (SX0, 1325, SX0 + ancho, 1343), (*COL[i], 255), a_st, 9)

    # Niveles
    a_n2 = ap(t, 0.8, T1 + 1.8, 0.5, 0.35)[0] if t >= T0 - 0.4 else 0.0
    niveles(d, t, i if en_reto else None, t >= T1, a_n2)

    # Cierre: pregunta de comentarios y línea de WhatsApp
    tq = T1 + 2.0
    aq, dyq = ap(t, tq, None, 0.55)
    texto(d, (CX, 760 + dyq), '¿CUÁL TE', ANTON, 128, BLANCO, aq)
    texto(d, (CX, 910 + dyq), 'COSTÓ MÁS?', ANTON, 128, AMBAR, aq)
    ab, dyb = ap(t, tq + 1.1, None, 0.5)
    texto(d, (CX, 1070 + dyb), 'Responde con el número: 1, 2, 3 o 4.', POP_M, 44, CREMA, ab)
    ac, dyc = ap(t, tq + 2.4, None, 0.5)
    pastilla(d, (80, 1465 + dyc, W - 80, 1630 + dyc), (255, 255, 255, 30), ac, 34)
    texto(d, (CX, 1515 + dyc), 'Los 4 gestos, con ejemplos, están en la guía.', POP_M, 37, BLANCO, ac)
    texto(d, (CX, 1573 + dyc), f'Escribe GUÍA por WhatsApp · {WA}', POP_B, 40, AMBAR, ac)
    return img


br.PIEZAS['T03'] = PIEZA
br.CUADROS['escucha'] = cuadro_escucha

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.argv.append('T03')
    br.main()
