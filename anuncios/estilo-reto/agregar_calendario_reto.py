# -*- coding: utf-8 -*-
"""Agrega al calendario de Facebook e Instagram (contenido/calendario.json) los retos hechos con build_reto.py y build_reto_crianza.py:
 - T01 (valor): reto «Exhala largo» de Calma Mental, sin precio, con una sola línea suave de WhatsApp.
 - T02 (venta): gancho + prueba de 10 s + oferta con precio y WhatsApp (Calma Mental).
 - T03 (valor): reto de escucha de 30 s de «Criar a mi hija» (4 gestos del capítulo 3), sin precio. Se arma clonando una entrada de crianza (R13).
Reutiliza la plantilla de textos de anuncios/citas-sonido/agregar_calendario.py (mismos enlaces, avisos y hashtags de Calma Mental).
campana='reto': no tiene ventana en foco.json (agendar_por_foco.py no las mueve) y responder.py las trata como Calma Mental por su enlace.
Uso: python3 anuncios/estilo-reto/agregar_calendario_reto.py            (muestra el plan)
     python3 anuncios/estilo-reto/agregar_calendario_reto.py --aplicar  (guarda)"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'citas-sonido'))
import agregar_calendario as ac  # noqa: E402

RAIZ = ac.RAIZ

# id: (fecha, hora)
FECHAS = {'T01': ('2026-12-29', '21:30'), 'T02': ('2027-01-04', '20:30'), 'T03': ('2027-01-09', '20:30')}

ac.PLAN['T01'] = ('2026-12-29', 'c', 'M', False, 'Valor · reto «Exhala largo» (Calma Mental): 3 vueltas, inhala 4 / exhala 6',
                  '¿Qué número le pones a tu tensión hoy, del 1 al 10?\n\n'
                  'Respira conmigo 30 segundos: inhala por la nariz contando 4 y exhala por la boca contando 6. '
                  'Es el ejercicio «Exhalación larga 4-6» de la guía Calma Mental.\n\n'
                  'Hazlo sentado.\n\n'
                  'Cuéntanos en los comentarios: ¿qué número eras al empezar y cuál eres ahora?',
                  'Respira conmigo 30 segundos: inhala 4, exhala 6. ¿Qué número le pones a tu tensión, del 1 al 10, antes y después?')
ac.PLAN['T02'] = ('2027-01-04', 'c', 'N', True, 'Venta · Calma Mental $9.000 · «¿Tu cabeza no se apaga de noche?» con prueba de 10 s',
                  '¿Tu cabeza no se apaga de noche?\n\n'
                  'Prueba esto 10 segundos, sentado: inhala por la nariz contando 4 y exhala por la boca contando 6. Es 1 de los 10 ejercicios de Calma Mental.\n\n'
                  'Calma Mental: guía en PDF de 25 páginas con 10 ejercicios de 1 a 15 minutos, 7 situaciones del día a día, plan de 21 días y 5 bonos para imprimir '
                  '(24 tarjetas de calma de 1 minuto, ritual de la noche con registro de sueño y más).\n\n'
                  + ac.PRECIO_C + '\n\nCompra en el link del perfil o escríbenos al WhatsApp 311 708 2179.\n\n'
                  'Material educativo: no reemplaza a un profesional de la salud. Si te mareas, para y respira normal.',
                  'Calma Mental: guía de 25 páginas con 10 ejercicios, plan de 21 días y 5 bonos. $9.000. Escríbeme CALMA y te cuento.')


T03_FUENTE = 'Valor · reto de escucha de 30 s (cap. 3 de la guía de crianza): suelta, ponte a su altura, repite, una pregunta curiosa'
T03_FB = ('🗣️ Cuando tu hija te cuenta un problema, ¿qué le das primero: solución, escucha o abrazo?\n\n'
          'Prueba este reto de 30 segundos esta noche:\n\n'
          '1️⃣ Suelta lo que tienes en la mano.\n2️⃣ Ponte a su altura.\n3️⃣ Repite lo que entendiste.\n4️⃣ Haz una sola pregunta curiosa.\n\n'
          'Son los 4 gestos para escucharla de verdad. Cada uno trae un ejemplo en el capítulo 3 de la guía.\n\n'
          '💭 ¿Cuál te costó más? Respóndenos con el número.\n\n'
          '📘 Sale de la guía para papás que crían a una hija.\n')
T03_AVISO = '\nℹ️ Material educativo: no reemplaza a un profesional.\n\n'


def entrada_crianza(i, fecha, hora):
    """Clona la entrada R13 (reel de crianza de valor) y cambia textos, medios y marcas de seguimiento."""
    base = {e['id']: e for e in json.load(open(ac.CAL, encoding='utf-8'))}['R13']
    e = json.loads(json.dumps(base))
    j = json.dumps(e, ensure_ascii=False).replace('R13', i)
    e = json.loads(j)
    e['fecha'], e['hora'], e['campana'] = fecha, hora, 'reto'
    e['tema'], e['oferta'], e['fuente'] = 'C', False, T03_FUENTE
    e['facebook'] = T03_FB + '👉 Link en el primer comentario\n' + T03_AVISO + '#crianzarespetuosa #papayhija #crianza'
    e['instagram'] = T03_FB + '👉 Link en la bio del perfil\n' + T03_AVISO + '#crianzarespetuosa #papasdehijas #comunicacionfamiliar #crianzapositiva #papayhija #crianza'
    e['whatsapp_estado'] = ('Prueba este reto de escucha de 30 segundos con tu hija: suelta lo que tienes en la mano, ponte a su altura, repite lo que entendiste '
                            'y haz una sola pregunta curiosa. Escríbeme GUÍA y te cuento cómo recibir la guía para papás que crían a una hija. Garantía de 7 días.')
    return e


def main():
    cal = json.load(open(ac.CAL, encoding='utf-8'))
    ya = {e['id'] for e in cal}
    nuevos = []
    for i in ('T01', 'T02', 'T03'):
        if i in ya:
            print(i, 'ya existe, se salta'); continue
        for f in ('reel.mp4', 'cover.jpg'):
            if not os.path.exists(RAIZ + f'contenido/media/{i}/{f}'):
                sys.exit(f'Falta contenido/media/{i}/{f}')
        if i == 'T03':
            e = entrada_crianza(i, *FECHAS[i])
        else:
            e = ac.entrada(i)
            e['fecha'], e['hora'] = FECHAS[i]
            e['campana'] = 'reto'
        nuevos.append(e)
        print(e['fecha'], e['hora'], i, 'VENTA' if e['oferta'] else 'valor', '|', e['fuente'][:70])
    if '--aplicar' in sys.argv and nuevos:
        cal += nuevos
        cal.sort(key=lambda e: (e['fecha'], e['hora']))
        json.dump(cal, open(ac.CAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('Guardado', len(nuevos))


if __name__ == '__main__':
    main()
