# -*- coding: utf-8 -*-
"""Contenido de los reels de Calma Mental: ejercicios que ENSEÑAN (mañana) y reels que VENDEN (tarde).
Todo sale de lo que ya dice y entrega la guía: las 24 tarjetas del Bono 2, las páginas reales y los estudios de la página de venta.
Sin testimonios inventados. Estructura de venta de Luis: gancho que toca un dolor, beneficio, prueba, producto con precio y llamado a comprar."""
from motor import *

LANDING = 'https://lufemaro01258791.github.io/guia-padre-hija/calma-mental/'
WA_TXT = '311 708 2179'; WA_LINK = 'https://wa.me/573117082179?text=Hola%2C%20quiero%20la%20gu%C3%ADa%20%22Calma%20Mental%22.'
AVISO = 'Material educativo de autocuidado: no diagnostica ni trata, y no reemplaza a un profesional de la salud.'
HASH = '#calmamental #autocuidado #respiracion #bienestar #pausa'
B, A_, C = BLANCO, AMAR, CLARO

# ---------- reels que enseñan (tarjetas reales del Bono 2)
ENSENA = {
 'T1': dict(dur='1 minuto', gancho=[[('¿Antes de una reunión', B)], [('se te acelera todo?', A_)]], titulo='Soplar una vela',
            pasos=['Inhala por la nariz contando 4.', 'Exhala como si soplaras una vela.', 'Repite 5 veces, despacio.'],
            guiado=[dict(dur=4, r0=130, r1=330, titulo='Inhala', sub='por la nariz · cuenta 4', num='cuenta', aire='sube', cuenco=293.66),
                    dict(dur=5, r0=330, r1=130, titulo='Sopla', sub='despacio, como a una vela', aire='baja', cuenco=220.0)] * 2,
            pie='Hazlo conmigo. Tú sigues hasta 5.', paleta='frio', respira=True, a='M'),
 'T2': dict(dur='2 a 3 minutos', gancho=[[('¿Tienes todo en la', B)], [('cabeza a la vez?', A_)]], titulo='Cuenta regresiva 5-4-3-2-1',
            pasos=['Nombra 5 cosas que ves y 4 que tocas.', 'Luego 3 que escuchas y 2 que hueles.', 'Termina con 1 trago de agua.'],
            guiado=[dict(dur=3.3, r0=235, r1=250, titulo='Cosas que ves', sub='nombra 5, en voz baja', num=5, cuenco=293.66),
                    dict(dur=3.3, r0=250, r1=235, titulo='Cosas que tocas', sub='nombra 4', num=4),
                    dict(dur=3.3, r0=235, r1=250, titulo='Sonidos que escuchas', sub='nombra 3', num=3),
                    dict(dur=3.3, r0=250, r1=235, titulo='Olores que notas', sub='nombra 2', num=2),
                    dict(dur=3.3, r0=235, r1=200, titulo='Un trago de agua', sub='tómalo despacio', num=1, cuenco=220.0)],
            pie='Hazlo conmigo, de 5 a 1.', paleta='frio', respira=False, a='M'),
 'T3': dict(dur='2 minutos', gancho=[[('¿En la cama la', B)], [('cabeza no para?', A_)]], titulo='Contar 10 exhalaciones',
            pasos=['Respira normal, sin forzar.', 'Cuenta 1 en cada exhalación, hasta 10.', 'Si te pierdes, vuelve al 1.'],
            guiado=sum([[dict(dur=2.6, r0=150, r1=290, titulo='Inhala', sub='normal, sin forzar', aire='sube', cuenco=293.66 if i == 0 else None),
                         dict(dur=3.6, r0=290, r1=150, titulo='Exhala', sub=f'cuenta {i + 1}', num=i + 1, aire='baja', cuenco=220.0 if i == 0 else None)] for i in range(3)], []),
            pie='Hazlo conmigo. Tú sigues hasta 10.', paleta='frio', respira=True, a='M'),
 'T4': dict(dur='1 minuto', gancho=[[('¿Sientes las manos y', B)], [('el pecho tensos?', A_)]], titulo='Calor de las manos',
            pasos=['Frota las palmas con calma.', 'Siente el calor en las manos.', 'Apóyalas un momento en tu pecho.'],
            guiado=[dict(dur=5, r0=150, r1=230, titulo='Frota las palmas', sub='con calma', cuenco=293.66),
                    dict(dur=5, r0=230, r1=310, titulo='Siente el calor', sub='en tus manos'),
                    dict(dur=5, r0=310, r1=260, titulo='Apóyalas en tu pecho', sub='y respira normal', cuenco=220.0)],
            pie='Hazlo conmigo, un momento en cada paso.', paleta='calido', respira=False, a='M'),
 'T5': dict(dur='1 minuto', gancho=[[('¿En la fila o en el bus', B)], [('no puedes parar?', A_)]], titulo='Escucha tres sonidos',
            pasos=['Cierra los ojos o baja la mirada.', 'Nombra un sonido lejano y uno cercano.', 'Busca uno más y abre los ojos.'],
            guiado=[dict(dur=4.6, r0=150, r1=250, titulo='Un sonido lejano', sub='baja la mirada o cierra los ojos', cuenco=293.66),
                    dict(dur=4.6, r0=250, r1=330, titulo='Uno cercano', sub='nómbralo en voz baja'),
                    dict(dur=4.6, r0=330, r1=240, titulo='Uno más', sub='y abre los ojos', cuenco=220.0)],
            pie='Hazlo conmigo, un sonido a la vez.', paleta='frio', respira=False, a='M'),
}

# ---------- reels que venden (cada uno con una página real de la guía como prueba)
VENDE = {
 'S1': dict(gancho=[[('Te acuestas cansado…', B)], [('y tu cabeza sigue', B)], [('repasando el día.', A_)]],
            beneficio=[[('Un ritual de cierre', C)], [('en 4 pasos para el final del día', C)]],
            pagina='calma-mental/img/ver-plan.jpg', arriba=[[('Un plan de 21 días,', B)], [('semana por semana', A_)]], abajo=[[('Página real de la guía', C)], [('con casillas para marcar tu avance', C)]],
            prueba='numeros', a='N', texto_gancho='Te acuestas cansado… y tu cabeza sigue repasando el día.',
            texto_beneficio='La guía trae un ritual de cierre del día en 4 pasos y un registro de sueño de dos semanas.'),
 'S2': dict(gancho=[[('Cinco pestañas abiertas', B)], [('en la cabeza y', B)], [('ninguna cerrada.', A_)]],
            beneficio=[[('La pausa de 3 minutos', C)], [('para parar y volver a empezar', C)]],
            pagina='calma-mental/img/ver-termometro.jpg', arriba=[[('Tu termómetro de 0 a 10,', B)], [('antes y después', A_)]], abajo=[[('Página real de la guía:', C)], [('mide qué ejercicio te sirve a ti', C)]],
            prueba='numeros', a='E', texto_gancho='Cinco pestañas abiertas en la cabeza y ninguna cerrada.',
            texto_beneficio='La guía trae la pausa de 3 minutos para parar y volver a empezar, y un termómetro de 0 a 10 para ver qué te sirve.'),
 'S3': dict(gancho=[[('¿Le das vueltas', B)], [('a algo que', B)], [('ya pasó?', A_)]],
            beneficio=[[('Nombrar el pensamiento y un', C)], [('tiempo fijo para las preocupaciones', C)]],
            pagina='calma-mental/img/ver-tarjetas.jpg', arriba=[[('24 tarjetas de', B)], [('calma en 1 minuto', A_)]], abajo=[[('Para recortar y llevar contigo:', C)], [('una por cada momento del día', C)]],
            prueba='numeros', a='E', texto_gancho='¿Le das vueltas a algo que ya pasó?',
            texto_beneficio='La guía trae el ejercicio de nombrar el pensamiento, un tiempo fijo para las preocupaciones con hojas para escribirlas y 24 tarjetas de 1 minuto.'),
 'S4': dict(gancho=[[('Tu cuerpo está tenso', B)], [('aunque no', B)], [('pase nada.', A_)]],
            beneficio=[[('Relajación muscular progresiva:', C)], [('zona por zona, de la cara a los pies', C)]],
            pagina='calma-mental/img/ver-anclaje.jpg', arriba=[[('Soltar la tensión', B)], [('del cuerpo', A_)]], abajo=[[('Página real de la guía:', C)], [('7 zonas, con sus cuidados', C)]],
            prueba='numeros', a='E', texto_gancho='Tu cuerpo está tenso aunque no pase nada.',
            texto_beneficio='La guía trae la relajación muscular progresiva, zona por zona, de la cara a los pies, con sus cuidados.'),
 'S5': dict(gancho=[[('Un estudio de Stanford', B)], [('midió 5 minutos', B)], [('de respiración al día', A_)]],
            beneficio=[[('Suspiro cíclico:', C)], [('el ejercicio 1 de la guía', C)]],
            pagina='calma-mental/img/ver-suspiro.jpg', arriba=[[('Suspiro cíclico,', B)], [('paso a paso', A_)]], abajo=[[('Página real de la guía,', C)], [('con qué hacer si hoy no funciona', C)]],
            prueba='estudio', a='M', texto_gancho='Un estudio de Stanford midió 5 minutos de respiración al día durante un mes.',
            texto_beneficio='El suspiro cíclico es el ejercicio 1 de Calma Mental. Es un estudio exploratorio: sus autores hablan de potencial, no de cura.'),
}


def esc_final_venta():
    return esc_imagen(8.5, 'anuncios/calma-mental/P01/story.jpg')


def reel_ensena(r):
    ex = ENSENA[r]
    esc = [esc_texto(3.4, [(ex['gancho'], 600, 90), ([[('Pruébalo ahora:', C)], [(f"dura {ex['dur']}.", A_)]], 1060, 58, LORA)]),
           esc_texto(2.4, [([[(f"Ejercicio de {ex['dur']}", C)]], 500, 46, LORA_I), ([[(ex['titulo'], B)]], 610, 104), ([[('en 3 pasos', A_)]], 780 + 0, 60, LORA)]),
           esc_pasos(9.6, ex['titulo'], ex['pasos'])]
    g = esc_guiado(ex['guiado'], ex['pie'], ex['paleta'], ex['respira']); esc.append(g)
    esc.append(esc_pagina(5.2, 'calma-mental/img/ver-tarjetas.jpg', [[('Esta es 1 de las', B)], [('24 tarjetas de Calma Mental', A_)]],
                          [[('Más ejercicios así: link en el perfil', C)], [('Material educativo. No reemplaza a un profesional de la salud.', TENUE)]]))
    return esc


def reel_vende(r):
    v = VENDE[r]
    esc = [esc_texto(3.6, [(v['gancho'], 540, 92)]),
           esc_texto(4.4, [([[('Casi nadie nos enseñó', B)], [('a hacer una pausa.', A_)]], 400, 82), (v['beneficio'], 800, 56, LORA)]),
           esc_pagina(8.0, v['pagina'], v['arriba'], v['abajo'])]
    if v['prueba'] == 'estudio':
        esc.append(esc_texto(6.4, [([[('Lo que midió el estudio', C)]], 360, 50, LORA_I),
                                   ([[('Stanford · 2023', A_)], [('108 personas · 28 días', A_)]], 470, 64),
                                   ([[('5 minutos al día de', B)], [('suspiro cíclico mejoraron', B)], [('el ánimo más que meditar', B)]], 740, 70),
                                   ([[('Estudio exploratorio: sus autores hablan', C)], [('de potencial, no de cura.', C)]], 1250, 42, LORA),
                                   ([[('Balban y cols. · Cell Reports Medicine', TENUE)]], 1420, 34, LORA)]))
    else:
        esc.append(esc_numeros(5.6, [[('Lo que trae', B)], [('Calma Mental', A_)]],
                               [('10', 'ejercicios con su paso a paso'), ('24', 'tarjetas de calma de 1 minuto'), ('21', 'días de plan para practicar'), ('5', 'bonos para imprimir')],
                               'Guía en PDF · descarga al instante'))
    esc.append(esc_final_venta())
    return esc


def construir(rid):
    return reel_ensena(rid) if rid in ENSENA else reel_vende(rid)


def eventos_extra(rid, ini_escenas):
    """Cuenco suave al llegar a la tarjeta final de venta (además de los del ejercicio)."""
    return [dict(t=ini_escenas[-1] + 0.4, dur=1, aire=None, cuenco=293.66)] if rid in VENDE else []


# ---------- textos de las publicaciones
def _url(a, red, rid):
    return f'{LANDING}?a={a}&utm_source={red}&utm_medium=organic&utm_campaign=calma_mental&utm_content=reel_{rid.lower()}'


def textos(rid, pid):
    """Textos de Facebook, Instagram y TikTok para la pieza pid (M01…) del reel rid (T1…, S1…)."""
    if rid in ENSENA:
        ex = ENSENA[rid]; pregunta = ' '.join(t for ln in ex['gancho'] for t, _ in ln)
        cuerpo = (f'{pregunta} 🌙\n\nPrueba «{ex["titulo"]}». Dura {ex["dur"]}:\n1) {ex["pasos"][0]}\n2) {ex["pasos"][1]}\n3) {ex["pasos"][2]}\n\n'
                  'Es 1 de las 24 tarjetas de Calma Mental: 10 ejercicios de 1 a 15 minutos, plan de 21 días y 5 bonos para imprimir. Link en el perfil.\n\n'
                  'Material educativo: no reemplaza a un profesional de la salud.' + (' Si te mareas, para y respira normal.' if ex['respira'] else '') + f'\n\n{HASH}')
        titulo_tt = f'{ex["titulo"]}: {ex["dur"]}'; a = ex['a']
    else:
        v = VENDE[rid]
        cuerpo = (f'{v["texto_gancho"]}\n{v["texto_beneficio"]}\n\n'
                  'Calma Mental: guía en PDF con 10 ejercicios paso a paso, 24 tarjetas de 1 minuto, plan de 21 días y 5 bonos para imprimir.\n'
                  '$9.000 COP · pago único · descarga al instante · garantía de 7 días.\n'
                  f'Compra en el link del perfil o escríbenos al WhatsApp {WA_TXT}.\n\n{AVISO}\n\n{HASH}')
        titulo_tt = 'Calma Mental, guía en PDF: $9.000'; a = v['a']
    return dict(facebook=cuerpo, instagram=cuerpo, tiktok=cuerpo, tiktok_titulo=titulo_tt[:90],
                facebook_comentario=f'👉 Mira qué incluye y cómo se paga: {_url(a, "facebook", pid)}\n💬 WhatsApp: {WA_LINK}',
                instagram_comentario=f'💬 WhatsApp {WA_TXT}. El enlace para comprar está en la biografía.',
                enlace_landing=_url(a, 'facebook', pid), enlace_whatsapp=WA_LINK)
