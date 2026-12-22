# -*- coding: utf-8 -*-
"""Portada neutra para las piezas orgánicas: igual a guia-01.png pero con el título «Guía para papás que crían a una hija»
(sin «padre soltero»). Genera assets/guia-neutra.png."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import numpy as np
from common import font, B

im = Image.open(B + 'assets/guia-01.png').convert('RGB')
a = np.asarray(im).astype(int)
bloque = a[144:378, 100:1060]
oscuros = bloque[bloque.sum(axis=2) < 300]
color = tuple(int(x) for x in oscuros.mean(axis=0)) if len(oscuros) else (18, 41, 91)
print('color del título', color)
BG = im.getpixel((300, 60))
d = ImageDraw.Draw(im)
d.rectangle([40, 120, im.width - 40, 398], fill=BG)
cx = im.width // 2


def centrado(txt, y, f):
    w = f.getlength(txt)
    d.text((cx - w / 2, y), txt, font=f, fill=color)
    return w


def ajustar(txt, tam, ancho=900, wt=700):
    while True:
        f = font('B', tam, wt)
        if f.getlength(txt) <= ancho or tam < 40:
            return f
        tam -= 2

f1 = ajustar('GUÍA PARA PAPÁS', 82)
centrado('GUÍA PARA PAPÁS', 122, f1)
f2 = font('B', 44, 700)
t2 = 'QUE CRÍAN A'
w2 = f2.getlength(t2)
y2 = 226
d.text((cx - w2 / 2, y2), t2, font=f2, fill=color)
oro = (201, 154, 27)
d.line([(cx - w2 / 2 - 290, y2 + 28), (cx - w2 / 2 - 30, y2 + 28)], fill=oro, width=3)
d.line([(cx + w2 / 2 + 30, y2 + 28), (cx + w2 / 2 + 290, y2 + 28)], fill=oro, width=3)
f3 = ajustar('UNA HIJA', 96, 800)
centrado('UNA HIJA', 274, f3)
im.save(B + 'assets/guia-neutra.png')
print('listo', im.size)
