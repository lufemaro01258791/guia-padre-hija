# -*- coding: utf-8 -*-
"""Agrega al calendario de Facebook e Instagram (contenido/calendario.json) las 10 citas en video Z01..Z10, con la balanza 70/30:
las de valor e identidad terminan con una sola línea suave (sin bloque de precio); las 3 de venta llevan el bloque completo.
Uso: python3 anuncios/citas-sonido/agregar_calendario.py            (muestra el plan)
     python3 anuncios/citas-sonido/agregar_calendario.py --aplicar  (guarda)
campana='citas': así agendar_por_foco.py no las mueve de ventana."""
import json
import os
import sys
import urllib.parse

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
CAL = RAIZ + 'contenido/calendario.json'
BASE = 'https://lufemaro01258791.github.io/guia-padre-hija/'
WA = 'https://wa.me/573117082179?text='
HORA = '14:30'
SUAVE_G = 'Si quieres la guía completa, escribe GUÍA por WhatsApp: 311 708 2179.'
SUAVE_C = 'Si quieres la guía completa, escribe CALMA por WhatsApp: 311 708 2179.'
AVISO_C = 'Material educativo: no reemplaza a un profesional de la salud. Si te mareas, para y respira normal.'
H_G = '#crianzarespetuosa #papasdehijas #padresolteros #comunicacionfamiliar'
H_C = '#calmamental #autocuidado #bienestar #pausa'
PRECIO_C = '💰 $9.000 COP · precio de lanzamiento (antes $19.900) · pago único · descarga al instante · garantía de 7 días.'
PRECIO_G = '💰 $9.000 COP · precio de lanzamiento (antes $24.900) · pago único · descarga al instante · garantía de 7 días.'

# id: (fecha, producto, a, venta?, fuente, texto principal, texto para estado de WhatsApp)
PLAN = {
    'Z01': ('2026-12-29', 'g', 'C', False, 'Valor · cita · «Una hija no necesita un papá perfecto»',
            'Una hija no necesita un papá perfecto. Necesita uno que vuelva a hablarle después de equivocarse.\n\n'
            '¿Cuándo fue la última vez que le pediste perdón a tu hija sin “peros”? En el capítulo 4 de la guía «Criar a mi hija» hay qué decir y cómo reparar cuando te equivocas.',
            'Una hija no necesita un papá perfecto. Necesita uno que vuelva a hablarle después de equivocarse.'),
    'Z05': ('2026-12-30', 'c', 'M', False, 'Identidad · cita · un minuto para respirar (Calma Mental)',
            'No necesitas más fuerza de voluntad. Necesitas un minuto para respirar.\n\n'
            'Prueba «Soplar una vela»: inhala por la nariz contando 4, exhala como si soplaras una vela y repite 5 veces, despacio.',
            'No necesitas más fuerza de voluntad. Necesitas un minuto para respirar.'),
    'Z08': ('2026-12-31', 'c', 'N', True, 'Venta · Calma Mental $9.000 (imagen de venta con música)',
            '¿Tu cabeza no se apaga de noche?\n\n'
            'Calma Mental: guía en PDF con 10 ejercicios de 1 a 15 minutos, 24 tarjetas de calma de 1 minuto, ritual de la noche con registro de sueño, plan de 21 días y 5 bonos para imprimir.\n\n'
            + PRECIO_C + '\n\nCompra en el link del perfil o escríbenos al WhatsApp 311 708 2179.',
            'Calma Mental: guía en PDF con 10 ejercicios y 24 tarjetas. $9.000. Escríbeme CALMA y te cuento.'),
    'Z02': ('2027-01-01', 'g', 'C', False, 'Identidad · carta · «Hoy no quiero hablar» (guía de crianza)',
            'Lo que tu hija quizá no sabe decirte:\n\n«Papá, hoy no quiero hablar. Pero quédate cerca. Si me preguntas sin regañar, te cuento.»\n\n'
            '¿Tu hija también se cierra a veces? Cuéntanos en los comentarios qué te funciona.',
            'Lo que tu hija quizá no sabe decirte: «Hoy no quiero hablar. Pero quédate cerca».'),
    'Z06': ('2027-01-02', 'c', 'M', False, 'Valor · nota · 4 tarjetas reales de Calma Mental',
            'Pausas de 1 a 2 minutos para hoy:\n\n☑ Soplar una vela\n☑ Escuchar tres sonidos\n☑ Calor de las manos\n☑ Contar 10 exhalaciones\n\n'
            'Son 4 de las 24 tarjetas de Calma Mental. Guarda la publicación y elige una para hoy.',
            'Pausas de 1 a 2 minutos para hoy: soplar una vela, escuchar tres sonidos, calor de las manos, contar 10 exhalaciones.'),
    'Z09': ('2027-01-03', 'g', 'C', True, 'Venta · Guía Criar a mi hija $9.000 · «no quiero hablar»',
            '¿Tu hija te dice “no quiero hablar”?\n\n'
            '«Criar a mi hija siendo padre soltero»: guía en PDF de 68 páginas y 15 capítulos, con 5 bonos para imprimir. En el capítulo 3 (página 11) está qué hacer y qué decir cuando ella se encierra y no quiere hablar.\n\n'
            + PRECIO_G + '\n\nCompra en el link del perfil o escríbenos al WhatsApp 311 708 2179.\n\nMaterial educativo: no reemplaza a un profesional.',
            'Criar a mi hija siendo padre soltero: guía de 68 páginas y 5 bonos. $9.000. Escríbeme GUÍA y te cuento.'),
    'Z03': ('2027-01-04', 'g', 'D', False, 'Valor · nota · lista de la noche (guía de crianza)',
            'Antes de dormir, pregúntate:\n\n☑ ¿La escuché sin interrumpir?\n☑ ¿Pedí perdón sin “peros”?\n☑ ¿Jugué 10 minutos a lo que ella eligió?\n☑ ¿Le dije algo bonito?\n\n'
            'Con uno solo, ya cuenta. Guárdala para esta noche. Son ideas que salen de la guía «Criar a mi hija».',
            'Antes de dormir, pregúntate: ¿la escuché sin interrumpir? ¿pedí perdón sin “peros”? ¿jugué 10 minutos a lo que ella eligió?'),
    'Z07': ('2027-01-05', 'c', 'M', False, 'Identidad · carta · para quien carga con todo (Calma Mental)',
            'Carta para ti, que cargas con todo:\n\nHoy hiciste lo que pudiste. Y todavía puedes parar un minuto para respirar. Eso también es avanzar.\n\n'
            'Compártela con alguien que hoy lo necesite.',
            'Carta para ti, que cargas con todo: hoy hiciste lo que pudiste. Parar un minuto también es avanzar.'),
    'Z10': ('2027-01-06', 'g', 'P9000', True, 'Venta · Guía Criar a mi hija $9.000 · qué decirle cuando se enoja',
            '¿Qué decirle a tu hija cuando se enoja?\n\n'
            '«Criar a mi hija siendo padre soltero»: 50 frases listas para usar, qué hacer en cada edad y un capítulo sobre la primera menstruación, en una guía en PDF de 68 páginas con 5 bonos para imprimir.\n\n'
            + PRECIO_G + '\n\nCompra en el link del perfil o escríbenos al WhatsApp 311 708 2179.\n\nMaterial educativo: no reemplaza a un profesional.',
            'Qué decirle a tu hija cuando se enoja: 50 frases en una guía de 68 páginas. $9.000. Escríbeme GUÍA.'),
    'Z04': ('2027-01-07', 'g', 'C', False, 'Valor · pregunta · «¿Quieres que te escuche…?» (guía de crianza)',
            'Antes de aconsejar a tu hija, pregúntale:\n\n«¿Quieres que te escuche, que busquemos juntos una solución o que te dé un abrazo?»\n\n'
            'Casi siempre queremos arreglarlo ya. Muchas veces ella solo necesita que la escuchen primero.\n\n¿Qué sueles darle primero: solución, escucha o abrazo?',
            'Antes de aconsejar a tu hija, pregúntale: ¿quieres que te escuche, que busquemos una solución o que te dé un abrazo?'),
}


def entrada(i):
    fecha, prod, a, venta, fuente, texto, estado = PLAN[i]
    if prod == 'g':
        landing = f'{BASE}?a={a}&utm_source=facebook&utm_medium=organic&utm_campaign=guia_padre_hija&utm_content={i}'
        wa = WA + urllib.parse.quote('Hola, quiero la guía "Criar a mi hija siendo padre soltero". Ref: FB-' + i)
        suave, hashes, aviso = SUAVE_G, H_G, ''
    else:
        landing = f'{BASE}calma-mental/?a={a}&utm_source=facebook&utm_medium=organic&utm_campaign=calma_mental&utm_content={i}'
        wa = WA + urllib.parse.quote('Hola, quiero la guía "Calma Mental". Ref: FB-' + i)
        suave, hashes, aviso = SUAVE_C, H_C, '\n\n' + AVISO_C
    cierre = '' if venta else '\n\n' + suave          # venta: el bloque de precio ya está en el texto
    if venta:
        aviso = ''                                     # el aviso ya viene en el texto de venta
    texto_ig_extra = '\n\nLink en la bio.' if venta else ''
    fb = texto + cierre + aviso + '\n\n' + hashes
    ig = texto + cierre + texto_ig_extra + aviso + '\n\n' + hashes
    return dict(id=i, fecha=fecha, hora=HORA, formato='reel', tema=('N' if venta and prod == 'c' else a if a in 'CMNED' else 'C'), oferta=venta,
                campana='citas', fuente=fuente,
                medios=[f'contenido/media/{i}/reel.mp4'], portada=f'contenido/media/{i}/cover.jpg', whatsapp_estado_medios=[f'contenido/media/{i}/reel.mp4'],
                fecha_grupos=None, enlace_landing=landing, enlace_whatsapp=wa,
                facebook=fb, facebook_comentario=f'👉 Mira qué incluye y cómo se paga: {landing}\n💬 WhatsApp: {wa}',
                instagram=ig, instagram_comentario='💬 WhatsApp 311 708 2179. El enlace para comprar está en la biografía.',
                grupos=None, whatsapp_estado=estado + (' Escríbeme GUÍA y te cuento.' if prod == 'g' and not venta else ' Escríbeme CALMA y te cuento.' if prod == 'c' and not venta else ''))


def main():
    cal = json.load(open(CAL, encoding='utf-8'))
    ya = {e['id'] for e in cal}
    nuevos = []
    for i in sorted(PLAN, key=lambda k: PLAN[k][0]):
        if i in ya:
            print(i, 'ya existe, se salta'); continue
        for f in ('reel.mp4', 'cover.jpg'):
            if not os.path.exists(RAIZ + f'contenido/media/{i}/{f}'):
                sys.exit(f'Falta contenido/media/{i}/{f}')
        e = entrada(i); nuevos.append(e)
        print(e['fecha'], e['hora'], i, 'VENTA' if e['oferta'] else 'valor/identidad', '|', e['fuente'][:60])
    if '--aplicar' in sys.argv and nuevos:
        cal += nuevos
        cal.sort(key=lambda e: (e['fecha'], e['hora']))
        json.dump(cal, open(CAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('Guardado', len(nuevos))


if __name__ == '__main__':
    main()
