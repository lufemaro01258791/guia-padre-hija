# -*- coding: utf-8 -*-
"""Agrega un video explicativo narrado (E01, E02…) al calendario de Facebook/Instagram y a la cola de TikTok.
Uso: python3 -I agregar_calendario.py <ID> <carpeta_del_video_con_reel.mp4_y_cover.jpg> <AAAA-MM-DD> <HH:MM_fb> <HH:MM_tiktok> [--aplicar]
Copia reel.mp4 y cover.jpg a contenido/media/<ID>/ y agrega las entradas (sin --aplicar solo muestra lo que haría).
Los textos salen de TEXTOS (abajo): un bloque por ID. Al hacer un video nuevo se agrega su bloque aquí.
Todos van con campana 'referencias' y los campos molde, tema_ref y objetivo, para que automatizacion/aprender.py los mida
junto con los demás y se pueda comparar «explicativo con voz» contra los otros moldes."""
import json, os, shutil, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')) + '/'
BASE = 'https://lufemaro01258791.github.io/guia-padre-hija/'
HUB = BASE + 'tienda/'
WA = 'https://wa.me/573117082179?text='
MOLDE = 'explicativo con voz narrada y ciclo'

TEXTOS = {
    'E01': dict(
        tema_ref='postres', objetivo='guardados', producto=True,
        fuente='Explicativo con voz E01 · Postre en vaso (datos de contenido/textos.md)',
        hipotesis='Un explicativo con voz narrada y final que vuelve al inicio retiene más que los videos sin voz (90 a 550 de alcance en TikTok).',
        landing='postres/', utm='explicativo_postres',
        enlace_prod='Guía «Postres en vaso que sí cuajan»: 12 recetas, 4 bonos y descarga al instante. $14.900 COP, pago único, garantía de 7 días',
        wa='Hola, quiero la guía "Postres en vaso que sí cuajan". Ref: FB-E01',
        titulo_tt='Nunca prepares así tu postre en vaso',
        emoji='🍮', gancho='Nunca prepares así tu postre en vaso.',
        cuerpo=['Si tu gelatina no cuaja, casi siempre es por una de estas 3 cosas:', '',
                '1. No la hidrataste 5 minutos en agua fría.', '2. La dejaste hervir y perdió fuerza.',
                '3. Usaste piña, papaya o kiwi frescos: sus enzimas deshacen la gelatina (cocidos o de lata sí sirven).', '',
                'Y deja mínimo 4 horas en la nevera.'],
        pregunta='¿Cuál de los tres errores no conocías? Cuéntalo en los comentarios.',
        hashtags='#postresenvaso #gelatina #postres #recetasfaciles #postrescaseros',
        estado='Nunca prepares así tu postre en vaso: mira el video. Si quieres la guía, escríbeme POSTRES.'),
    'E02': dict(
        tema_ref='propósitos de año', objetivo='guardados', producto=False,
        fuente='Explicativo con voz E02 · Propósitos de año (estudio de hábitos de Lally y colegas, UCL)',
        hipotesis='El ángulo «por qué se abandonan los propósitos» toma la ola de año nuevo sin repetir el contenido de gimnasio, y un dato de estudio real se guarda y se comparte.',
        landing='tienda/', utm='referencias',
        wa='Hola, vi una publicación de Esencia de Hoy. Ref: FB-E02',
        titulo_tt='Nunca empieces así tu propósito de año',
        emoji='🎯', gancho='Nunca empieces así tu propósito de año.',
        cuerpo=['Estos 3 errores hacen que un propósito se abandone casi antes de empezar:', '',
                '1. Una meta gigante (ir al gimnasio todos los días).', '2. Depender solo de las ganas, que suben y bajan.',
                '3. Creer que un día fallado lo arruina todo.', '',
                'Un estudio de una universidad de Londres siguió a 96 personas durante 84 días: el hábito tardó 66 días en promedio (según la persona, entre 18 y 254) y fallar un día no importó. Lo que sí importó fue la constancia.', '',
                'Lo que sí funciona: una cosa pequeña, pegada a algo que ya haces cada día, y volver al día siguiente si fallas.', '',
                'Fuente: Lally y colegas, European Journal of Social Psychology. 66 días es un promedio, no una regla.'],
        pregunta='Comenta 1, 2 o 3: ¿cuál de los tres errores no conocías?\n📌 Guárdalo para cuando te den ganas de rendirte.\n📩 Envíaselo a alguien que esté empezando un propósito.',
        pregunta_tt='Comenta 1, 2 o 3: ¿cuál de los tres errores no conocías? Guárdalo y envíaselo a alguien que esté empezando un propósito.',
        hashtags='#propositos #habitos #añonuevo #constancia #crecimientopersonal',
        estado='Nunca empieces así tu propósito de año: 3 errores y lo que dice un estudio de hábitos. Mira el video.'),
}


def url(t, red, id_):
    return f"{BASE}{t['landing']}?{'o=' + red + '&' if t['landing'] == 'tienda/' else ''}utm_source={red}&utm_medium=organic&utm_campaign={t['utm']}&utm_content={id_}"


def entrada(id_, t, fecha, hfb):
    cuerpo = '\n'.join(t['cuerpo'])
    cta_fb = '👉 Más información en el primer comentario y en el enlace del perfil' if t['producto'] else '👉 Más ideas prácticas en el primer comentario y en el enlace del perfil'
    cta_ig = '👉 Más información en el enlace del perfil (y en el primer comentario)' if t['producto'] else '👉 Más ideas prácticas en el enlace del perfil'
    fb = f"{t['emoji']} {t['gancho']}\n\n{cuerpo}\n\n{t['pregunta']}\n\n{cta_fb}\n\n{t['hashtags']}"
    ig = f"{t['emoji']} {t['gancho']}\n\n{cuerpo}\n\n{t['pregunta']}\n\n{cta_ig}\n\n{t['hashtags']}"
    if t['producto']:
        com_fb = f"{t['enlace_prod']}: {url(t, 'facebook', id_)}"
        com_ig = f"{t['enlace_prod']}: {url(t, 'instagram', id_)}"
    else:
        com_fb = f"👉 Más ideas para el día a día en el enlace del perfil: {url(t, 'facebook', id_)}"
        com_ig = '💬 El enlace está en la biografía.'
    wa = WA + t['wa'].replace(' ', '%20').replace('"', '%22').replace(':', '%3A').replace(',', '%2C')
    return dict(id=id_, fecha=fecha, hora=hfb, formato='reel', tema='R', oferta=False, campana='referencias', fuente=t['fuente'],
                medios=[f'contenido/media/{id_}/reel.mp4'], portada=f'contenido/media/{id_}/cover.jpg',
                whatsapp_estado_medios=[f'contenido/media/{id_}/reel.mp4'], fecha_grupos=None,
                enlace_landing=url(t, 'facebook', id_), enlace_whatsapp=wa,
                facebook=fb, facebook_comentario=com_fb, instagram=ig, instagram_comentario=com_ig,
                grupos=None, whatsapp_estado=t['estado'], molde=MOLDE, tema_ref=t['tema_ref'], objetivo=t['objetivo'], hipotesis=t['hipotesis'])


def pieza_tiktok(id_, t, fecha, htt):
    base = ' '.join(x for x in t['cuerpo'] if x and not x.startswith('Fuente:'))
    tt_texto = f"{t['gancho']} {base} {t.get('pregunta_tt', '')} Sigue Esencia de Hoy para más. Link en el perfil. {t['hashtags']}".replace('  ', ' ')
    p = dict(id=id_, dueAt=f'{fecha}T{htt}:00-05:00', video=f'{BASE}contenido/media/{id_}/reel.mp4', titulo=t['titulo_tt'], texto=tt_texto, venta=False, serie='explicativo')
    if any(ord(c) > 0x2000 for c in tt_texto + p['titulo']):
        sys.exit('El texto de TikTok no puede llevar emojis')
    return p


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
    e, p = entrada(id_, t, fecha, hfb), pieza_tiktok(id_, t, fecha, htt)
    print(json.dumps(e, ensure_ascii=False, indent=1)[:2600]); print(json.dumps(p, ensure_ascii=False, indent=1))
    if '--aplicar' in sys.argv:
        dest = RAIZ + f'contenido/media/{id_}/'
        os.makedirs(dest, exist_ok=True)
        shutil.copy(os.path.join(carpeta, 'reel.mp4'), dest + 'reel.mp4'); shutil.copy(os.path.join(carpeta, 'cover.jpg'), dest + 'cover.jpg')
        cal.append(e); cal.sort(key=lambda x: (x['fecha'], x['hora']))
        cola['piezas'].append(p)
        json.dump(cal, open(cal_ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(cola, open(cola_ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('Guardado', id_)


if __name__ == '__main__':
    main()
