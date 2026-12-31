#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma una pieza de «referencias» con una ILUSTRACIÓN SIN LETRAS (hecha con IA) y las letras puestas por código.
Así el texto sale siempre bien escrito y, en el video, cada línea aparece sola sobre la ilustración.

Uso:  python3 -I desde_ilustracion.py <ilustracion.png> <carpeta_salida_NUEVA> <ID> <ficha.json>
Salida en <carpeta_salida>/<ID>/: post.jpg 1080x1350, story.jpg y cover.jpg 1080x1920, reel.mp4.

Ficha (json):
{
  "plantilla": "A" | "B",            A = letra de mano arriba + escena abajo (molde «frase + escena»); B = serif arriba + escena que llena la hoja (molde «metáfora animal»)
  "grupos": [ {"t": 0.6, "lineas": ["Los niños no", "<em>tardes</em> ..."], "subrayar": false}, ... ],   # cada grupo aparece junto; <em> = palabra de acento
  "firma_izq": "Esencia de Hoy", "firma_der": "Guárdalo y compártelo", "t_firma": 6.0,
  "desplazar_y": 0,                   # sube (negativo) o baja la ilustración dentro del post, en píxeles
  "fade": 90,                         # alto (px) del borde inferior que se funde con el papel; ahí van las firmas
  "texto_y": 90,                      # arriba del bloque de texto dentro del post (1080x1350)
  "tam": 84, "interlinea": 1.12,      # tamaño de letra y alto de línea
  "audio": ["esperanza", 71], "cola": 3.4
}
La ilustración es de Luis o hecha por pedido suyo; el sonido es sintetizado aquí. No se usa nada de terceros."""
import json
import os
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'anuncios', 'citas-sonido'))
sys.path.insert(0, AQUI)
import audio_citas                  # noqa: E402
import build_citas as BC            # noqa: E402

W, H, PH, Y0 = 1080, 1920, 1350, 285
FUENTES = os.path.join(AQUI, 'fuentes')
FUENTES2 = os.path.join(RAIZ, 'anuncios', 'estilo-citas')
FUENTES3 = os.path.join(AQUI, 'fuentes_mano')


def papel_de(a):
    """Color del papel: mediana de las filas de arriba (ahí no hay dibujo)."""
    return np.median(a[:40].reshape(-1, 3), axis=0)


def preparar(ruta, plantilla, desplazar, fade=90, ganancia=1.0):
    """Devuelve (post 1080x1350 uint8, lienzo historia 1080x1920 uint8)."""
    im = Image.open(ruta).convert('RGB')
    # ajustar a 4:5 llenando el ancho; si sobra alto se recorta de abajo, si falta se completa con papel
    w, h = im.size
    nh = round(1080 * h / w)
    im = im.resize((1080, nh), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    papel = papel_de(a)
    if nh > PH:
        a = a[:PH]
    elif nh < PH:
        pad = np.tile(papel, (PH - nh, 1080, 1))
        a = np.concatenate([a, pad], axis=0)
    if desplazar:
        a = np.roll(a, desplazar, axis=0)
        if desplazar < 0:
            a[desplazar:] = papel
        else:
            a[:desplazar] = papel
    # borde inferior que se funde con el papel (así el dibujo no queda cortado en seco ni se estira en la historia)
    f = int(fade)
    k = np.clip(np.linspace(0, 1, f) * ganancia, 0, 1)[:, None, None] ** (1.6 if ganancia == 1.0 else 1.2)
    a[-f:] = a[-f:] * (1 - k) + papel * k
    post = np.clip(a, 0, 255).astype(np.uint8)
    # historia: papel arriba y abajo con el mismo color y grano
    rng = np.random.default_rng(5)
    sig = float((a[:60, 700:1000] - cv2.GaussianBlur(a[:60, 700:1000], (0, 0), 3)).std()) or 1.5
    s = np.zeros((H, W, 3), np.float32)
    s[Y0:Y0 + PH] = a
    # arriba: el color de cada columna en las primeras filas (así no se nota la costura); abajo: el papel del borde fundido
    fila_ar = cv2.GaussianBlur(a[:8].mean(axis=0).reshape(1, W, 3), (0, 0), sigmaX=30, sigmaY=0.1).reshape(W, 3)
    s[0:Y0] = fila_ar[None] + rng.normal(0, sig, (Y0, W, 3))
    s[Y0 + PH:H] = papel + rng.normal(0, sig, (H - Y0 - PH, W, 3))
    # las primeras filas de la ilustración se igualan a ese color para que la unión quede lisa
    m = 24
    kk = np.linspace(1, 0, m)[:, None, None]
    losa = s[Y0:Y0 + m].copy()
    grano = losa - cv2.GaussianBlur(losa, (0, 0), 8)          # solo el grano fino de la ilustración
    s[Y0:Y0 + m] = losa * (1 - kk) + (fila_ar[None] + grano) * kk
    # costura arriba (el borde superior ya es papel, solo se suaviza el grano)
    return post, np.clip(s, 0, 255).astype(np.uint8)


def css(ficha):
    a, b, c = f'file://{FUENTES}', f'file://{FUENTES2}', f'file://{FUENTES3}'
    tam = ficha.get('tam', 84)
    inter = ficha.get('interlinea', 1.12)
    if ficha['plantilla'] == 'A':
        txt = f"font-family:Kalam,cursive;font-weight:700;font-size:{tam}px;line-height:{inter};color:#17120d;"
        acento = '#E39A22'
        alin = 'center'
        caja = 'left:70px;right:70px'
    else:
        txt = f"font-family:Playfair,serif;font-weight:400;font-size:{tam}px;line-height:{inter};color:#17130f;"
        acento = '#B88A3A'
        alin = 'center'
        caja = 'left:60px;right:60px'
    if ficha.get('caja_x'):              # hueco libre distinto al centro: [margen izquierdo, margen derecho]
        caja = f"left:{ficha['caja_x'][0]}px;right:{ficha['caja_x'][1]}px"
    return f"""
@font-face{{font-family:Kalam;font-weight:700;src:url({c}/kalam-latin-700-normal.woff2)}}
@font-face{{font-family:Playfair;font-weight:400;src:url({a}/playfair-display-latin-400-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({b}/caveat-latin-700-normal.woff2)}}
html,body{{margin:0;background:transparent}}
#h{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.g{{position:absolute;{caja};top:{Y0 + ficha.get('texto_y', 90)}px;text-align:{alin};{txt}}}
.g .l{{display:block;white-space:nowrap}}
.g em{{font-style:normal;color:{acento}}}
.sub{{position:absolute;height:30px}}
.f{{position:absolute;top:{Y0 + PH - 92}px;font-family:Caveat,cursive;font-weight:700;font-size:52px;color:#1b1510;white-space:nowrap}}
.fi{{left:84px}} .fd{{right:84px;text-align:right}}
.cor{{position:absolute;top:{Y0 + PH - 80}px;left:0;right:0;text-align:center;font-size:30px;color:{acento}}}
"""


def trazo(ancho, color):
    """Subrayado de mano (una curva suave y un poco irregular)."""
    return (f'<svg width="{ancho}" height="30" viewBox="0 0 {ancho} 30" style="display:block;margin:6px auto 0">'
            f'<path d="M6 17 C {ancho*0.18:.0f} 6, {ancho*0.33:.0f} 24, {ancho*0.5:.0f} 14 S {ancho*0.82:.0f} 8, {ancho-8} 15" '
            f'fill="none" stroke="{color}" stroke-width="8" stroke-linecap="round"/></svg>')


def html(ficha, activo):
    """HTML con TODOS los grupos en su sitio; solo se ve el grupo `activo` ('f' = firma)."""
    acento = '#E39A22' if ficha['plantilla'] == 'A' else '#B88A3A'
    partes = []
    # los grupos se apilan: se mide la altura de cada uno con el mismo flujo
    cuerpo = ''
    for i, g in enumerate(ficha['grupos']):
        vis = 'visible' if activo == i else 'hidden'
        lineas = ''.join(f'<span class="l">{l}</span>' for l in g['lineas'])
        sub = trazo(g.get('subrayar_ancho', 560), acento) if g.get('subrayar') else ''
        cuerpo += f'<div class="gg" style="visibility:{vis}">{lineas}{sub}</div>'
    vis_f = 'visible' if activo == 'f' else 'hidden'
    firma = (f'<div style="visibility:{vis_f}"><div class="f fi">{ficha.get("firma_izq", "")}</div>'
             f'<div class="cor">♡</div><div class="f fd">{ficha.get("firma_der", "")}</div></div>')
    return (f'<!doctype html><meta charset="utf-8"><style>{css(ficha)}</style>'
            f'<div id="h"><div class="g">{cuerpo}</div>{firma}</div>')


def capas(ficha, carpeta):
    rutas = []
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = nav.new_page(viewport={'width': W, 'height': H})
        indices = list(range(len(ficha['grupos']))) + ['f']
        for k in indices:
            ruta_html = os.path.join(carpeta, f'capa_{k}.html')
            with open(ruta_html, 'w', encoding='utf-8') as fh:
                fh.write(html(ficha, k))
            pg.goto('file://' + ruta_html)
            pg.wait_for_timeout(350)
            pg.evaluate('document.fonts.ready')
            ruta_png = os.path.join(carpeta, f'capa_{k}.png')
            pg.screenshot(path=ruta_png, omit_background=True)
            rutas.append(ruta_png)
        nav.close()
    return rutas


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    ilus, salida, id_, ruta_ficha = sys.argv[1:5]
    ficha = json.load(open(ruta_ficha, encoding='utf-8'))
    carpeta = os.path.join(os.path.abspath(salida), id_)
    os.makedirs(carpeta, exist_ok=False)
    post, lienzo = preparar(ilus, ficha['plantilla'], ficha.get('desplazar_y', 0), ficha.get('fade', 90), ficha.get('fade_ganancia', 1.0))
    with tempfile.TemporaryDirectory() as tmp:
        ruta_base = os.path.join(tmp, 'base.png')
        Image.fromarray(lienzo).save(ruta_base)
        rutas = capas(ficha, tmp)
        tiempos = [g['t'] for g in ficha['grupos']] + [ficha['t_firma']]
        lista = list(zip(rutas, tiempos))
        dur = tiempos[-1] + ficha.get('cola', 3.4)
        modo, semilla = ficha.get('audio', ['esperanza', 71])
        wav = audio_citas.audio(dur, tiempos[:-1], os.path.join(tmp, id_), modo, int(semilla))
        parte = os.path.join(carpeta, 'reel.parte.mp4')
        BC.componer_video(ruta_base, lista, dur, wav, parte)
        BC.estatica(ruta_base, lista, os.path.join(carpeta, 'story.jpg'))
    os.replace(parte, os.path.join(carpeta, 'reel.mp4'))
    st = Image.open(os.path.join(carpeta, 'story.jpg')).convert('RGB')
    st.crop((0, Y0, W, Y0 + PH)).save(os.path.join(carpeta, 'post.jpg'), quality=93)
    st.save(os.path.join(carpeta, 'cover.jpg'), quality=91)
    print('ok', id_, f'{dur:.1f} s', flush=True)


if __name__ == '__main__':
    main()
