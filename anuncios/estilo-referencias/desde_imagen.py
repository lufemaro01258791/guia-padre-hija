#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma una pieza de «referencias» a partir de una imagen ya hecha (por ejemplo en Gemini) que trae las letras incluidas.
La imagen debe ser 4:5 (queda 1080x1350). Deja en <salida>/<ID>/ lo mismo que build_referencias.py:
  post.jpg 1080x1350, story.jpg y cover.jpg 1080x1920 (el papel se extiende arriba y abajo), reel.mp4 con las líneas apareciendo una a una y sonido original.
Para el video, el texto se borra de la imagen (relleno del papel) y vuelve a aparecer línea por línea, igual que en las otras piezas.
Uso: python3 -I desde_imagen.py <imagen> <carpeta_salida> <ID> --cajas "y0-y1[@x0-x1],y0-y1,..." [--audio nostalgia:61] [--espacio 1.6]
  --cajas: una por cada aparición, en orden, con las coordenadas de la imagen ya reducida a 1080x1350 (la última suele ser la firma).
           Cada caja solo debe contener texto sobre papel liso (sin dibujo). x0-x1 es opcional (por defecto 40-1040).
Todo lo que sale es de Luis (la imagen la generó él) o propio (sonido sintetizado); no se usa nada de terceros."""
import argparse
import os
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'anuncios', 'citas-sonido'))
import audio_citas                  # noqa: E402
import build_citas as BC            # noqa: E402

W, H, PH, Y0 = 1080, 1920, 1350, 285


def cajas_de(txt):
    out = []
    for c in txt.split(','):
        ys, _, xs = c.strip().partition('@')
        y0, y1 = (int(v) for v in ys.split('-'))
        x0, x1 = (int(v) for v in xs.split('-')) if xs else (40, 1040)
        out.append((y0, y1, x0, x1))
    return out


def lienzo(img):
    """1080x1920: la imagen en el centro y el papel extendido arriba y abajo con el mismo color y grano."""
    a = np.asarray(img).astype(np.float32)
    s = np.zeros((H, W, 3), np.float32)
    s[Y0:Y0 + PH] = a
    rng = np.random.default_rng(5)
    parche = a[0:60, 700:1000]
    sigma = float((parche - cv2.GaussianBlur(parche, (0, 0), 3)).std()) or 1.5
    for ini, fin, fila in ((0, Y0, a[:16].mean(axis=0)), (Y0 + PH, H, a[-16:].mean(axis=0))):
        fila = cv2.GaussianBlur(fila.reshape(1, W, 3), (0, 0), sigmaX=25, sigmaY=0.1).reshape(W, 3)
        s[ini:fin] = fila[None] + rng.normal(0, sigma, (fin - ini, W, 3))
    # costura suave
    for k in range(20):
        w = k / 20
        s[Y0 + k] = (1 - w) * (s[Y0 - 1] * 0 + a[:16].mean(axis=0)) + w * a[k]
        s[Y0 + PH - 1 - k] = (1 - w) * a[-16:].mean(axis=0) + w * a[PH - 1 - k]
    return np.clip(s, 0, 255).astype(np.uint8), sigma


def mascara(s, caja):
    y0, y1, x0, x1 = caja
    m = np.zeros((H, W), np.uint8)
    reg = s[Y0 + y0:Y0 + y1, x0:x1].astype(np.float32).mean(axis=2)
    papel = np.median(reg)
    m[Y0 + y0:Y0 + y1, x0:x1] = (reg < papel - 20).astype(np.uint8) * 255
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('imagen')
    ap.add_argument('salida')
    ap.add_argument('id')
    ap.add_argument('--cajas', required=True)
    ap.add_argument('--audio', default='nostalgia:61')
    ap.add_argument('--espacio', type=float, default=1.6)
    a = ap.parse_args()
    carpeta = os.path.join(os.path.abspath(a.salida), a.id)
    os.makedirs(carpeta, exist_ok=True)
    img = Image.open(a.imagen).convert('RGB').resize((W, PH), Image.LANCZOS)
    s, sigma = lienzo(img)
    cajas = cajas_de(a.cajas)
    masks = [mascara(s, c) for c in cajas]
    total = np.zeros((H, W), np.uint8)
    for m in masks:
        total = np.maximum(total, m)
    base = cv2.inpaint(cv2.cvtColor(s, cv2.COLOR_RGB2BGR), total, 5, cv2.INPAINT_TELEA)
    base = cv2.cvtColor(base, cv2.COLOR_BGR2RGB).astype(np.float32)
    rng = np.random.default_rng(9)
    suav = (cv2.GaussianBlur(total, (0, 0), 1.2).astype(np.float32) / 255.0)[..., None]
    base = np.clip(base + rng.normal(0, sigma, base.shape) * suav, 0, 255).astype(np.uint8)
    modo, semilla = a.audio.split(':')
    with tempfile.TemporaryDirectory() as trabajo:
        ruta_base = os.path.join(trabajo, 'base.png')
        Image.fromarray(base).save(ruta_base)
        capas = []
        for k, m in enumerate(masks):
            rgba = np.dstack([s, cv2.GaussianBlur(m, (0, 0), 0.8)])
            ruta = os.path.join(trabajo, f'capa{k:02d}.png')
            Image.fromarray(rgba, 'RGBA').save(ruta)
            t = 0.5 + a.espacio * k
            if k == len(masks) - 1 and len(masks) > 1:
                t += 0.1
            capas.append((ruta, t))
        dur = capas[-1][1] + 3.4
        wav = audio_citas.audio(dur, [t for _, t in capas[:-1]], os.path.join(trabajo, a.id), modo, int(semilla))
        parte = os.path.join(carpeta, 'reel.mp4.parte.mp4')
        BC.componer_video(ruta_base, capas, dur, wav, parte)
        BC.estatica(ruta_base, capas, os.path.join(carpeta, 'story.jpg'))
    os.replace(parte, os.path.join(carpeta, 'reel.mp4'))
    st = Image.open(os.path.join(carpeta, 'story.jpg')).convert('RGB')
    st.crop((0, Y0, W, Y0 + PH)).save(os.path.join(carpeta, 'post.jpg'), quality=93)
    st.save(os.path.join(carpeta, 'cover.jpg'), quality=91)
    print('ok', a.id, f'{dur:.1f} s', len(capas), 'apariciones', flush=True)


if __name__ == '__main__':
    main()
