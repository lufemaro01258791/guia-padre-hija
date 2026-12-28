# -*- coding: utf-8 -*-
"""Agrega al calendario de FB/IG las piezas de reels de Calma Mental (campana='calma').
Uso: python3 agregar_calendario.py  M01=T1:2026-12-28:07:45  M02=S1:2026-12-28:19:00 ...  (--aplicar para guardar)"""
import json, os, sys
import reels
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')) + '/'
CAL = RAIZ + 'contenido/calendario.json'
cal = json.load(open(CAL, encoding='utf-8')); ids = {e['id'] for e in cal}
nuevos = []
for arg in [a for a in sys.argv[1:] if not a.startswith('--')]:
    pid, resto = arg.split('=', 1); rid, fecha, hh, mm = resto.split(':'); hora = f'{hh}:{mm}'
    if pid in ids: sys.exit(f'{pid} ya existe en el calendario')
    for f in ('reel.mp4', 'cover.jpg'):
        if not os.path.exists(RAIZ + f'contenido/media/{pid}/{f}'): sys.exit(f'Falta contenido/media/{pid}/{f}')
    t = reels.textos(rid, pid); v = reels.VENDE.get(rid)
    ensena = rid in reels.ENSENA
    nuevos.append(dict(id=pid, fecha=fecha, hora=hora, formato='reel', tema=(reels.ENSENA[rid]['a'] if ensena else v['a']), oferta=not ensena,
        campana='calma', fuente=('Calma Mental · tarjeta: ' + reels.ENSENA[rid]['titulo']) if ensena else 'Calma Mental · reel de venta',
        medios=[f'contenido/media/{pid}/reel.mp4'], portada=f'contenido/media/{pid}/cover.jpg', whatsapp_estado_medios=[f'contenido/media/{pid}/reel.mp4'],
        fecha_grupos=None, enlace_landing=t['enlace_landing'], enlace_whatsapp=t['enlace_whatsapp'],
        facebook=t['facebook'], facebook_comentario=t['facebook_comentario'], instagram=t['instagram'], instagram_comentario=t['instagram_comentario'],
        grupos=None, whatsapp_estado=(f'{reels.ENSENA[rid]["titulo"]}: un ejercicio de 1 minuto. Escríbeme CALMA y te cuento cómo recibir la guía.' if ensena else 'Calma Mental: guía en PDF con 10 ejercicios y 24 tarjetas. $9.000. Escríbeme CALMA y te cuento.')))
    print(pid, rid, fecha, hora)
if '--aplicar' in sys.argv:
    cal += nuevos; cal.sort(key=lambda e: (e['fecha'], e['hora']))
    json.dump(cal, open(CAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); print('Guardado', len(nuevos))
