# -*- coding: utf-8 -*-
"""Vuelve a generar SOLO textos (todas las piezas R/C/I) e imágenes de carruseles de la guía de crianza,
sin tocar el resto del calendario (kit, postres)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C, build_all as B, render_img as RI
cal_path = B.OUT + 'contenido/calendario.json'
cal = json.load(open(cal_path, encoding='utf-8'))
idx = {e['id']: e for e in cal}
cambios = []
for p in C.P:
    e = idx.get(p['id'])
    if not e:
        continue
    tx = B.compose(p)
    for k in ('facebook', 'instagram', 'whatsapp_estado', 'grupos'):
        if (e.get(k) or '') != (tx[k] or ''):
            cambios.append((p['id'], k)); e[k] = tx[k]
    if p['kind'] == 'carousel' and '--sin-imagenes' not in sys.argv:
        d = B.MEDIA + p['id'] + '/'
        for i, im in enumerate(RI.carousel(p)):
            RI.save_jpg(im, d + f'slide-{i + 1}.jpg')
json.dump(cal, open(cal_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('textos cambiados:', cambios)
