# -*- coding: utf-8 -*-
"""Vuelve a generar SOLO los medios (imágenes, carruseles, reels) de las piezas indicadas, sin tocar el calendario.
Uso: python3 render_solo.py C15 I07 R30"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C, render_img as RI, render_reel as RR, build_all as B

ids = sys.argv[1:]
por_id = {p['id']: p for p in C.P}
for i in ids:
    p = por_id[i]
    d = B.MEDIA + i + '/'
    os.makedirs(d, exist_ok=True)
    if p['kind'] == 'image':
        fn = RI.image_frase if p['tpl'] == 'frase' else RI.image_cita
        RI.save_jpg(fn(p), d + 'post.jpg')
        RI.save_jpg(fn(p, 1080, 1920, story=True), d + 'story.jpg')
    elif p['kind'] == 'carousel':
        for k, im in enumerate(RI.carousel(p)):
            RI.save_jpg(im, d + f'slide-{k + 1}.jpg')
    else:
        RR.render(p, d)
    print('ok', i, flush=True)
