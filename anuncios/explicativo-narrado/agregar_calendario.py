# -*- coding: utf-8 -*-
"""Agrega un video explicativo (E01, E02…) al calendario de Facebook/Instagram y a la cola de TikTok.
Uso: python3 -I agregar_calendario.py <ID> <carpeta_del_video_con_reel.mp4_y_cover.jpg> <AAAA-MM-DD> <HH:MM_fb> <HH:MM_tiktok> [--aplicar]
Copia reel.mp4 y cover.jpg a contenido/media/<ID>/ y agrega las entradas (sin --aplicar solo muestra lo que haría).
Los textos salen de TEXTOS (abajo): un tema por ID. Al hacer un video nuevo se agrega su bloque aquí."""
import json, os, shutil, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')) + '/'
BASE = 'https://lufemaro01258791.github.io/guia-padre-hija/'
WA = 'https://wa.me/573117082179?text='

TEXTOS = {
    'E01': dict(
        tema='E', campana='postres', fuente='Explicativo E01 · Postre en vaso (datos de contenido/textos.md)', landing='postres/', utm='explicativo_postres',
        producto='Guía «Postres en vaso que sí cuajan»: 12 recetas, 4 bonos y descarga al instante. $14.900 COP, pago único, garantía de 7 días',
        wa='Hola, quiero la guía "Postres en vaso que sí cuajan". Ref: FB-E01',
        titulo_tt='Nunca prepares así tu postre en vaso',
        cuerpo=['Si tu gelatina no cuaja, casi siempre es por una de estas 3 cosas:', '',
                '1. No la hidrataste 5 minutos en agua fría.', '2. La dejaste hervir y perdió fuerza.',
                '3. Usaste piña, papaya o kiwi frescos: sus enzimas deshacen la gelatina (cocidos o de lata sí sirven).', '',
                'Y deja mínimo 4 horas en la nevera.'],
        emoji='🍮', gancho='Nunca prepares así tu postre en vaso.',
        pregunta='¿Cuál de los tres errores no conocías? Cuéntalo en los comentarios.',
        hashtags='#postresenvaso #gelatina #postres #recetasfaciles #postrescaseros',
        estado='Nunca prepares así tu postre en vaso: mira el video. Si quieres la guía, escríbeme POSTRES.'),
}


def url(t, red, id_):
    return f"{BASE}{t['landing']}?utm_source={red}&utm_medium=organic&utm_campaign={t['utm']}&utm_content={id_}"


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    id_, carpeta, fecha, hfb, htt = a
    t = TEXTOS[id_]
    cal_ruta = RAIZ + 'contenido/calendario.json'; cola_ruta = RAIZ + 'contenido/tiktok-cola.json'
    cal = json.load(open(cal_ruta, encoding='utf-8')); cola = json.load(open(cola_ruta, encoding='utf-8'))
    if any(e['id'] == id_ for e in cal) or any(p['id'] == id_ for p in cola['piezas']):
        sys.exit(id_ + ' ya existe')
    for f in ('reel.mp4', 'cover.jpg'):
        if not os.path.exists(os.path.join(carpeta, f)):
            sys.exit('Falta ' + f)
    ocupado = [e['id'] for e in cal if e['fecha'] == fecha and e['hora'] == hfb]
    if ocupado:
        sys.exit(f'{fecha} {hfb} ya está ocupado por {ocupado}')
    cuerpo = '\n'.join(t['cuerpo'])
    fb = f"{t['emoji']} {t['gancho']}\n\n{cuerpo}\n\n{t['pregunta']}\n\n👉 Más información en el primer comentario y en el enlace del perfil\n\n{t['hashtags']}"
    ig = f"{t['emoji']} {t['gancho']}\n\n{cuerpo}\n\n{t['pregunta']}\n\n👉 Más información en el enlace del perfil (y en el primer comentario)\n\n{t['hashtags']}"
    entrada = dict(id=id_, fecha=fecha, hora=hfb, formato='reel', tema=t['tema'], oferta=False, campana=t['campana'], fuente=t['fuente'],
                   medios=[f'contenido/media/{id_}/reel.mp4'], portada=f'contenido/media/{id_}/cover.jpg',
                   whatsapp_estado_medios=[f'contenido/media/{id_}/reel.mp4'], fecha_grupos=None,
                   enlace_landing=url(t, 'facebook', id_), enlace_whatsapp=WA + t['wa'].replace(' ', '%20').replace('"', '%22').replace(':', '%3A').replace(',', '%2C'),
                   facebook=fb, facebook_comentario=f"{t['producto']}: {url(t, 'facebook', id_)}",
                   instagram=ig, instagram_comentario=f"{t['producto']}: {url(t, 'instagram', id_)}",
                   grupos=None, whatsapp_estado=t['estado'])
    tt_texto = (f"{t['gancho']} " + ' '.join(x for x in t['cuerpo'] if x) + f" Sigue Esencia de Hoy para más. Link en el perfil. " +
                t['hashtags'])
    pieza = dict(id=id_, dueAt=f'{fecha}T{htt}:00-05:00', video=f'{BASE}contenido/media/{id_}/reel.mp4', titulo=t['titulo_tt'], texto=tt_texto, venta=False, serie='explicativo')
    if any(ord(c) > 0x2000 for c in tt_texto + pieza['titulo']):
        sys.exit('El texto de TikTok no puede llevar emojis')
    print(json.dumps(entrada, ensure_ascii=False, indent=1)[:1600]); print(json.dumps(pieza, ensure_ascii=False, indent=1))
    if '--aplicar' in sys.argv:
        dest = RAIZ + f'contenido/media/{id_}/'
        os.makedirs(dest, exist_ok=True)
        shutil.copy(os.path.join(carpeta, 'reel.mp4'), dest + 'reel.mp4'); shutil.copy(os.path.join(carpeta, 'cover.jpg'), dest + 'cover.jpg')
        cal.append(entrada); cal.sort(key=lambda e: (e['fecha'], e['hora']))
        cola['piezas'].append(pieza)
        json.dump(cal, open(cal_ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(cola, open(cola_ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('Guardado', id_)


if __name__ == '__main__':
    main()
