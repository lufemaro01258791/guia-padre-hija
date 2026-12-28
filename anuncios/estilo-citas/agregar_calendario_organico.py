#!/usr/bin/env python3
"""Agrega al calendario las 14 piezas orgánicas de VALOR (V01–V14, sin vender) en las franjas de las 6:00 a. m. y las 9:00 p. m.
Son piezas de comunidad (campana = 'comunidad'): sin producto, sin precios, sin enlaces. El llamado a la acción es
comentar, guardar, compartir y seguir. El comentario de enlace no se usa (Instagram no deja enlaces en comentarios).
Uso: python3 agregar_calendario_organico.py <raiz_del_repo>"""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(AQUI, '..', '..'))
CAL = os.path.join(RAIZ, 'contenido', 'calendario.json')

SEGUIR_FB = '➕ Sigue Esencia de Hoy para más ideas de crianza y calma cada día.'
SEGUIR_IG = '➕ Síguenos para más ideas de crianza y calma cada día.'

# id: (fecha, hora, fuente, gancho, cuerpo, pregunta, hashtags)
P = {
 'V01': ('2026-12-28', '06:00', 'Valor · pastel · «Nadie nace sabiendo criar» (ref. frase de mamá sobre pradera)',
         'Nadie nace sabiendo criar. 🌱',
         'Se aprende con cada error, cada abrazo y cada «lo intento de nuevo».',
         '💬 ¿Qué es lo primero que aprendiste por el camino? Cuéntalo en los comentarios.',
         '#crianza #paternidad #maternidad #familia #hijos #consejosparapadres'),
 'V05': ('2026-12-28', '21:00', 'Valor · lista · «Cosas que pasan en casas con niños» (humor, ref. lista de pantalla)',
         'Cosas que pasan en casas con niños 😅',
         'Pisar un juguete a oscuras, un café que se enfría tres veces, «cinco minutitos más»…',
         '✅ ¿A cuántas les pones check? Cuéntanos tu favorita en los comentarios.\n\n👥 Etiqueta a esa persona que vive esto todos los días.',
         '#humor #vidafamiliar #crianza #papasymamas #familia #hijos'),
 'V09': ('2026-12-29', '06:00', 'Valor · acuarela · «Los hijos no piden un tiempo perfecto. Piden tiempo.»',
         'Los hijos no piden un tiempo perfecto. Piden tiempo. ⏳',
         'Un cuento a medias, una trenza torcida, un «ven, te muestro algo». Eso también cuenta.',
         '💬 ¿Cuál es ese momento pequeño que vale oro? Cuéntalo abajo.',
         '#crianza #tiempoenfamilia #paternidad #maternidad #hijos #familia'),
 'V06': ('2026-12-29', '21:00', 'Valor · lista · «Antes de la pantalla…» (ref. no tiempo de pantalla hasta)',
         'Antes de la pantalla… 📱',
         'Seis ideas para probar en casa antes de encender la tablet o el celular: cama hecha, tarea lista, 10 minutos de lectura, algo creativo, ayudar en casa y salir a jugar.',
         '🔖 Guárdala y pégala en la nevera.\n\n💬 ¿Qué agregarías a la lista?',
         '#crianza #pantallas #rutinas #consejosparapadres #familia #hijos'),
 'V02': ('2026-12-30', '06:00', 'Valor · pastel · «Hay días en que criar es puro cansancio…»',
         'Hay días en que criar es puro cansancio… 💛',
         'y noches en que un «te quiero» lo compensa todo.',
         '💬 ¿Cuál es ese pequeño gesto que lo compensa todo? Cuéntanos.',
         '#crianza #paternidad #maternidad #familia #hijos #amor'),
 'V13': ('2026-12-30', '21:00', 'Valor · pregunta · «¿Qué momento de tu infancia volverías a vivir?» (ref. Manos en la Tierra)',
         'Si pudieras volver a un solo momento de tu infancia, ¿cuál sería? 🕰️',
         'Una tarde, un olor, una voz, un lugar. Solo uno.',
         '💬 Respóndelo en los comentarios. Nos encantará leerte.',
         '#infancia #nostalgia #recuerdos #familia #crianza #hijos'),
 'V03': ('2026-12-31', '06:00', 'Valor · pastel · fin de año · «Que el año que viene haya más abrazos que prisas»',
         'Que el año que viene haya más abrazos que prisas. ✨',
         'Más risas que pantallas y más tardes juntos. Feliz fin de año.',
         '💬 Escribe en los comentarios un deseo para el año nuevo.',
         '#findeaño #añonuevo #familia #crianza #abrazos #deseos'),
 'V10': ('2026-12-31', '21:00', 'Valor · acuarela · «Escuchar sin interrumpir también es una forma de abrazar»',
         'Escuchar sin interrumpir también es una forma de abrazar. 🤍',
         'Feliz última noche del año.',
         '💬 ¿Quién te escucha de verdad? Escribe su nombre o un «gracias» abajo.',
         '#escuchar #crianza #familia #findeaño #conexion #hijos'),
 'V11': ('2027-01-01', '06:00', 'Valor · acuarela · «Las mejores tardes no se planean: se juegan»',
         'Las mejores tardes no se planean: se juegan. 🧩',
         '🎉 ¡Feliz 2027! Que este año tenga más juego y menos prisa.',
         '💬 ¿Cuál fue tu juego favorito de niño? Cuéntalo abajo.',
         '#feliz2027 #juegos #crianza #familia #infancia #hijos'),
 'V07': ('2027-01-01', '21:00', 'Valor · lista · «En esta casa…» (reglas de casa para guardar)',
         'En esta casa… 🏠',
         'Se pide perdón. Se escucha sin gritar. Se dice gracias. Equivocarse está permitido. Se ayuda. Se abraza.',
         '🔖 Guárdala para tenerla a la mano.\n\n💬 ¿Qué regla le pondrías tú?',
         '#encasa #valores #crianza #familia #hijos #consejosparapadres'),
 'V12': ('2027-01-02', '06:00', 'Valor · acuarela · «Detrás de cada berrinche hay una emoción sin palabras»',
         'Detrás de cada berrinche hay una emoción que aún no tiene palabras. 💭',
         'Ponerle nombre a lo que siente («estás enojado», «estás triste») es el primer paso para calmarse.',
         '💬 ¿Qué palabra le enseñarías primero a un niño para decir lo que siente?',
         '#crianza #emociones #berrinches #educacionemocional #hijos #consejosparapadres'),
 'V14': ('2027-01-02', '21:00', 'Valor · pregunta · «¿Qué frase repetían tus papás?»',
         '¿Qué frase repetían tus papás que todavía recuerdas? 🗣️',
         'Esa que decían tanto que ya podrías recitarla.',
         '💬 Escríbela en los comentarios.\n\n👥 Etiqueta a quien la diría contigo.',
         '#infancia #recuerdos #familia #nostalgia #papasymamas #humor'),
 'V04': ('2027-01-03', '06:00', 'Valor · pastel · «Criar es amar a alguien mientras todavía estás aprendiendo»',
         'Criar es amar a alguien mientras todavía estás aprendiendo cómo se hace. 💛',
         'Y está bien no saberlo todo.',
         '💬 ¿Qué has aprendido en el camino? Cuéntanos.',
         '#crianza #paternidad #maternidad #familia #amor #hijos'),
 'V08': ('2027-01-03', '21:00', 'Valor · lista · «Antes de dormir…» (rutina corta)',
         'Antes de dormir… 🌙',
         'Pijama lista, dientes limpios, un cuento, tres cosas buenas del día, luz bajita y un abrazo largo.',
         '🔖 Guárdala para armar tu propia rutina.\n\n💬 ¿Qué es lo que nunca falta en la hora de dormir?',
         '#rutinas #antesdedormir #crianza #familia #hijos #consejosparapadres'),
}


def entrada(pid):
    fecha, hora, fuente, gancho, cuerpo, pregunta, tags = P[pid]
    pregunta_g = pregunta.replace('🔖 Guárdala y pégala en la nevera.\n\n', '').replace('🔖 Guárdala para tenerla a la mano.\n\n', '').replace('🔖 Guárdala para armar tu propia rutina.\n\n', '')
    fb = f'{gancho}\n\n{cuerpo}\n\n{pregunta}\n\n↗️ Compártelo con alguien que lo necesite hoy.\n{SEGUIR_FB}\n\n{tags}'
    ig = f'{gancho}\n\n{cuerpo}\n\n{pregunta}\n\n🔖 Guárdalo para volver a leerlo.\n↗️ Compártelo con alguien que lo necesite hoy.\n{SEGUIR_IG}\n\n{tags}'
    return dict(id=pid, fecha=fecha, hora=hora, formato='image', tema='V', oferta=False, campana='comunidad', fuente=fuente,
                medios=[f'contenido/media/{pid}/post.jpg'], portada=None, whatsapp_estado_medios=[f'contenido/media/{pid}/story.jpg'],
                fecha_grupos=None, enlace_landing=None, enlace_whatsapp=None,
                facebook=fb, facebook_comentario='', instagram=ig, instagram_comentario='',
                grupos=f'{gancho}\n\n{cuerpo}\n\n{pregunta_g}', whatsapp_estado='Guárdalo y compártelo con quien lo necesite. 💛')


if __name__ == '__main__':
    raw = open(CAL, encoding='utf-8').read()
    cal = json.loads(raw)
    ids = {x['id'] for x in cal}
    ocupado = {(x['fecha'], x['hora']) for x in cal}
    nuevas = []
    for pid in P:
        if pid in ids:
            print('ya existe', pid); continue
        e = entrada(pid)
        if (e['fecha'], e['hora']) in ocupado:
            raise SystemExit(f'franja ocupada: {pid} {e["fecha"]} {e["hora"]}')
        nuevas.append(e)
    cal += nuevas
    open(CAL, 'w', encoding='utf-8').write(json.dumps(cal, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('agregadas', len(nuevas))
