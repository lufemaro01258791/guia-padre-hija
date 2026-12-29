# -*- coding: utf-8 -*-
"""Agrega al calendario de Facebook e Instagram (contenido/calendario.json) los dos retos de Calma Mental hechos con build_reto.py:
 - T01 (valor): reto «Exhala largo», sin precio, con una sola línea suave de WhatsApp.
 - T02 (venta): gancho + prueba de 10 s + oferta con precio y WhatsApp.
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
FECHAS = {'T01': ('2026-12-29', '21:30'), 'T02': ('2027-01-04', '20:30')}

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


def main():
    cal = json.load(open(ac.CAL, encoding='utf-8'))
    ya = {e['id'] for e in cal}
    nuevos = []
    for i in ('T01', 'T02'):
        if i in ya:
            print(i, 'ya existe, se salta'); continue
        for f in ('reel.mp4', 'cover.jpg'):
            if not os.path.exists(RAIZ + f'contenido/media/{i}/{f}'):
                sys.exit(f'Falta contenido/media/{i}/{f}')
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
