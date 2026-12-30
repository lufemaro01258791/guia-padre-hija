# -*- coding: utf-8 -*-
"""Pone las piezas de contenido/referencias/piezas.json en los calendarios:
  - contenido/calendario.json  (Facebook e Instagram: imagen 4:5, la publica el Action «Publicar contenido»)
  - contenido/tiktok-cola.json (TikTok: video con sonido, se sube a Buffer según cupo)
Reglas: campana 'referencias' (agendar_por_foco.py no las mueve); sin bloque de precio; sin emojis en TikTok;
una pieza al día en cada red (FB/IG 17:45, TikTok 19:45) salvo que la pieza ya traiga fecha, 'hora' (FB/IG) y 'hora_tt' (TikTok).
Uso: python3 agregar_calendario.py [--desde AAAA-MM-DD] [--media CARPETA]        (muestra el plan)
     python3 agregar_calendario.py [--desde AAAA-MM-DD] [--media CARPETA] --aplicar  (copia medios y guarda)"""
import datetime as dt
import json
import os
import shutil
import sys
import urllib.parse

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
PIEZAS = RAIZ + 'contenido/referencias/piezas.json'
CAL = RAIZ + 'contenido/calendario.json'
COLA = RAIZ + 'contenido/tiktok-cola.json'
BASE = 'https://lufemaro01258791.github.io/guia-padre-hija/'
HUB = BASE + 'tienda/?o={red}&utm_source={red}&utm_medium=organic&utm_campaign=referencias&utm_content={id}'
WA = 'https://wa.me/573117082179?text='
HORA_FB, HORA_TT = '17:45', '19:45'
TZ = '-05:00'


def args():
    a = sys.argv[1:]
    def val(k, d=None):
        return a[a.index(k) + 1] if k in a else d
    manana = (dt.date.today() + dt.timedelta(days=1)).isoformat()
    return val('--desde', manana), val('--media', None), '--aplicar' in a


def textos(p):
    desliza = f"Desliza y mira las {len(p['tarjetas'])} 👉\n\n" if p.get('plantilla') == 'baraja' else ''
    fb_ig = f"{p['emoji']} {p['gancho']}\n\n{desliza}{p['cuerpo']}\n\n{p['pregunta']}\n\n"
    fb = fb_ig + 'Compártela con alguien que hoy la necesite y sigue Esencia de Hoy para más.\n\n' + p['hashtags']
    ig = fb_ig + 'Guárdala, compártela y sigue Esencia de Hoy para más. Link en la bio.\n\n' + p['hashtags']
    tt = f"{p['gancho']}\n\n{p['cuerpo']}\n\n{p['pregunta']}\n\nSigue Esencia de Hoy para más. Link en el perfil.\n\n{p['hashtags']}" + ('' if p.get('tema') == 'mascotas' else ' #reflexion')
    return fb, ig, tt


def laminas(p, media=None):
    """Nombres de las tarjetas (slide-1..N.jpg) que tiene la pieza, en la carpeta del repositorio o en --media."""
    n = 0
    for base in (RAIZ + f'contenido/media/{p["id"]}', os.path.join(media, p['id']) if media else None):
        if base and os.path.exists(os.path.join(base, 'slide-1.jpg')):
            while os.path.exists(os.path.join(base, f'slide-{n + 1}.jpg')):
                n += 1
            break
    return [f'slide-{k}.jpg' for k in range(1, n + 1)]


def entrada(p, fecha, media=None):
    i = p['id']
    fb, ig, _ = textos(p)
    wa = WA + urllib.parse.quote('Hola, vi una publicación de Esencia de Hoy. Ref: FB-' + i)
    clase = 'Valor' if p.get('balanza') == 'valor' else 'Cita'
    es_baraja = p.get('plantilla') == 'baraja'
    medios = [f'contenido/media/{i}/{f}' for f in laminas(p, media)] if es_baraja else [f'contenido/media/{i}/post.jpg']
    return dict(id=i, fecha=fecha, hora=p.get('hora', HORA_FB), formato='carousel' if es_baraja else 'image', tema='R', oferta=False, campana='referencias',
                fuente=f"{clase} · referencia · {p['molde']} · {p['tema']}",
                medios=medios, portada=None, whatsapp_estado_medios=[f'contenido/media/{i}/story.jpg'],
                fecha_grupos=None, enlace_landing=HUB.format(red='facebook', id=i), enlace_whatsapp=wa,
                facebook=fb, facebook_comentario=f"👉 Más ideas para el día a día en el enlace del perfil: {HUB.format(red='facebook', id=i)}",
                instagram=ig, instagram_comentario='💬 El enlace está en la biografía.',
                grupos=None, whatsapp_estado=p['gancho'] + ' ' + p['cuerpo'],
                molde=p['molde'], tema_ref=p['tema'], objetivo=p['objetivo'], hipotesis=p['hipotesis'])


def entrada_tiktok(p, fecha):
    _, _, tt = textos(p)
    i = p['id']
    return dict(id=i, dueAt=f"{fecha}T{p.get('hora_tt', HORA_TT)}:00{TZ}", video=f'{BASE}contenido/media/{i}/reel.mp4',
                titulo=p['titulo_tiktok'][:90], texto=tt, venta=False, serie='referencias')


def main():
    desde, media, aplicar = args()
    piezas = json.load(open(PIEZAS, encoding='utf-8'))
    cal = json.load(open(CAL, encoding='utf-8'))
    cola = json.load(open(COLA, encoding='utf-8'))
    ya = {e['id'] for e in cal}
    ocupadas = {e['fecha'] for e in cal if e.get('campana') == 'referencias'}
    dia = dt.date.fromisoformat(desde)
    nuevos, nuevos_tt = [], []
    for p in piezas:
        if p['id'] in ya:
            print(p['id'], 'ya está en el calendario, se salta'); continue
        if p.get('fecha'):
            fecha = p['fecha']
        else:
            while dia.isoformat() in ocupadas:
                dia += dt.timedelta(days=1)
            fecha = dia.isoformat(); dia += dt.timedelta(days=1)
        ocupadas.add(fecha)
        req = ['post.jpg', 'story.jpg', 'reel.mp4'] + (['slide-1.jpg'] if p.get('plantilla') == 'baraja' else [])
        for f in req:
            ok = os.path.exists(RAIZ + f'contenido/media/{p["id"]}/{f}') or (media and os.path.exists(os.path.join(media, p['id'], f)))
            if not ok:
                sys.exit(f'Falta {f} de {p["id"]} (usa --media con la carpeta que dejó build_referencias.py)')
        nuevos.append((p, entrada(p, fecha, media))); nuevos_tt.append(entrada_tiktok(p, fecha))
        print(fecha, p['id'], p['plantilla'], '|', p['gancho'][:60])
    if not aplicar or not nuevos:
        return
    for p, e in nuevos:
        os.makedirs(RAIZ + f'contenido/media/{p["id"]}', exist_ok=True)
        if media:
            for f in ['post.jpg', 'story.jpg', 'cover.jpg', 'reel.mp4'] + (laminas(p, media) if p.get('plantilla') == 'baraja' else []):
                shutil.copy(os.path.join(media, p['id'], f), RAIZ + f'contenido/media/{p["id"]}/{f}')
        p['fecha'] = e['fecha']
    cal += [e for _, e in nuevos]
    cal.sort(key=lambda e: (e['fecha'], e['hora']))
    json.dump(cal, open(CAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    cola['piezas'] += nuevos_tt
    cola['piezas'].sort(key=lambda e: e['dueAt'])
    json.dump(cola, open(COLA, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(piezas, open(PIEZAS, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('Guardado:', len(nuevos), 'piezas en el calendario y en la cola de TikTok')


if __name__ == '__main__':
    main()
