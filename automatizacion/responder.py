#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Responde los comentarios de las publicaciones de la guía en Facebook e Instagram.

Se ejecuta solo cada 30 minutos con GitHub Actions (.github/workflows/responder.yml).
Usa la misma configuración que publicar.py (META_PAGE_TOKEN, FB_PAGE_ID, IG_USER_ID).

Qué hace con cada comentario nuevo (solo los de los últimos 3 días, solo los principales):
  - Pide información, precio o enlace  -> responde con el WhatsApp (en Facebook, con enlace con código Ref).
  - Comentario corto (gracias, emoji, "excelente") -> responde con un agradecimiento breve.
  - Tema delicado (abuso, violencia, custodia, salud mental), queja, pregunta o comentario largo
    -> NO responde. Lo deja anotado en contenido/comentarios.json (lista "revisar") para que lo contestes tú.
Nunca responde dos veces el mismo comentario ni responde a la propia Página.

Uso:
  python automatizacion/responder.py             responde de verdad
  python automatizacion/responder.py --prueba    solo muestra qué haría (no publica ni guarda nada)
"""
import os, sys, json, re, time, unicodedata, datetime as dt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publicar as P

RAIZ = P.RAIZ
COM = os.path.join(RAIZ, 'contenido', 'comentarios.json')
MAX_EDAD_COMENTARIO_H = 72
MAX_EDAD_PUBLICACION_D = 14
MAX_RESPUESTAS_POR_CORRIDA = 15
PAUSA_S = 4
WA_MOSTRAR = '311 708 2179'

DELICADO = ['abus', 'violacion', 'violen', 'maltrat', 'suicid', 'matarme', 'quitarme la vida', 'quiero morir',
            'autolesion', 'golpea', 'golpes', 'amenaz', 'deprim', 'custodia', 'demanda', 'abogado', 'icbf',
            'denuncia', 'ansiedad', 'panico', 'psicolog', 'psiquiatr', 'medicamento', 'trastorno', 'ataque de', 'crisis']
QUEJA = ['estafa', 'fraude', 'mentira', 'robo', 'spam', 'basura', 'engano', 'falso', 'ladron', 'timo']
INTERES = re.compile(
    r'\b(precio|cuanto|costo|cuesta|vale|valor|link|enlace|info|informacion|quiero|quisiera|interesa|interesada|'
    r'interesado|donde|comprar|compra|pdf|guia|necesito|mandame|enviame|envia|manda|pasame|disponible|adquirir|'
    r'privado|inbox|whatsapp|numero|dm)\b')

R_FB_INTERES = [
    '¡Hola! Con gusto. Escríbeme por WhatsApp y te cuento todo: {wa}',
    '¡Gracias por tu interés! Aquí te atiendo directo por WhatsApp: {wa}',
    'Claro que sí. Por WhatsApp te cuento cómo recibirla y cuánto cuesta: {wa}',
]
R_IG_INTERES = [
    f'¡Hola! Con gusto. Escríbeme GUÍA por WhatsApp al {WA_MOSTRAR} y te cuento todo.',
    f'¡Gracias por tu interés! Te atiendo por WhatsApp al {WA_MOSTRAR}. Escribe GUÍA.',
    f'Claro que sí. Escríbeme GUÍA al WhatsApp {WA_MOSTRAR} y te cuento cómo recibirla.',
]
R_FB_EDAD = [
    '¡Sí! La guía cubre de los 3 a los 17 años (capítulo 2, «Tu hija por etapas»). Si quieres, escríbeme por WhatsApp: {wa}',
]
R_IG_EDAD = [
    f'¡Sí! La guía cubre de los 3 a los 17 años (capítulo 2, «Tu hija por etapas»). Escríbeme GUÍA al WhatsApp {WA_MOSTRAR}.',
]
# Piezas del kit de conciliación bancaria (campana = 'kit'): no hablan de la guía ni del WhatsApp de la guía
R_FB_KIT = [
    '¡Hola! Aquí tienes toda la información del kit: {url}',
    '¡Gracias por tu interés! Todo sobre el kit está aquí: {url}',
]
R_IG_KIT = [
    '¡Hola! El enlace está en la biografía de este perfil: elige «Concilia tu Banco en 30 Minutos».',
    '¡Gracias por tu interés! En el enlace de la biografía elige «Concilia tu Banco en 30 Minutos».',
]
# Piezas de la guía de postres en vaso (campana = 'postres')
R_FB_POSTRES = [
    '¡Hola! Aquí ves lo que incluye la guía, el precio y cómo se paga: {url}',
    '¡Gracias por tu interés! Todo sobre «Postres en vaso que sí cuajan» está aquí: {url}',
]
R_IG_POSTRES = [
    '¡Hola! El enlace está en la biografía de este perfil: elige «Postres en vaso que sí cuajan».',
    '¡Gracias por tu interés! En el enlace de la biografía elige «Postres en vaso que sí cuajan».',
]
# Piezas de «Hablando con Amor» (campana = 'hablando'): no hablan de la guía de crianza ni de su WhatsApp
R_FB_HABLANDO = [
    '¡Hola! Aquí ves lo que incluye «Hablando con Amor», el precio y cómo se paga: {url}',
    '¡Gracias por tu interés! Todo sobre «Hablando con Amor» está aquí: {url}',
]
R_IG_HABLANDO = [
    '¡Hola! El enlace está en la biografía de este perfil: elige «Hablando con Amor».',
    '¡Gracias por tu interés! En el enlace de la biografía elige «Hablando con Amor».',
]
# Piezas de «Calma Mental» (campana = 'calma'): no hablan de la guía de crianza ni de su WhatsApp
R_FB_CALMA = [
    '¡Hola! Aquí ves lo que incluye «Calma Mental», el precio y cómo se paga: {url}',
    '¡Gracias por tu interés! Todo sobre «Calma Mental» está aquí: {url}',
]
R_IG_CALMA = [
    '¡Hola! El enlace está en la biografía de este perfil: elige «Calma Mental».',
    '¡Gracias por tu interés! En el enlace de la biografía elige «Calma Mental».',
]
R_GENERICO = [
    '¡Gracias por comentar!',
    'Gracias por estar aquí.',
    'Gracias por tu comentario.',
    'Gracias por leernos.',
]

# Respuestas para publicaciones de comunidad: agradecen la interacción sin vender ni enviar a WhatsApp.
R_COMUNIDAD = [
    '¡Gracias por compartir este momento con Esencia de hoy! ❤️',
    'Qué bueno tenerte aquí. Gracias por acompañarnos. ✨',
    '¡Gracias por tu cariño! Si te gustan estas reflexiones, síguenos para encontrar más. 💛',
    'Nos alegra que esta reflexión haya llegado hasta ti. ¡Un abrazo! ❤️',
]


def norm(t):
    t = unicodedata.normalize('NFKD', t.lower())
    return ''.join(c for c in t if not unicodedata.combining(c))


def clasificar(texto):
    """Devuelve (categoria, motivo). Categorías: edad, interes, generico, revisar."""
    n = norm(texto)
    for w in DELICADO:
        if w in n:
            return 'revisar', f'tema delicado ({w})'
    for w in QUEJA:
        if re.search(r'\b' + w, n):
            return 'revisar', f'posible queja ({w})'
    m = re.search(r'\b(\d{1,2}) ?(anos|ano)\b', n)
    if m and '?' in texto:
        edad = int(m.group(1))
        if 3 <= edad <= 17:
            return 'edad', f'pregunta por {edad} años'
        return 'revisar', f'pregunta por {edad} años (fuera del rango 3 a 17)'
    if INTERES.search(n):
        return 'interes', 'pide información'
    palabras = re.findall(r'\w+', n)
    if '?' in texto:
        return 'revisar', 'pregunta'
    if len(palabras) <= 8:
        return 'generico', 'comentario corto'
    return 'revisar', 'comentario largo'


def variante(lista, cid):
    return lista[sum(ord(c) for c in cid) % len(lista)]


def parse_t(s):
    if not s:
        return None
    s = s.replace('+0000', '+00:00')
    try:
        return dt.datetime.fromisoformat(s)
    except ValueError:
        return None


def propio(texto):
    n = (texto or '').lower()
    return 'wa.me/' in n or 'lufemaro01258791.github.io' in n


def main():
    prueba = '--prueba' in sys.argv
    if not (P.TOKEN and P.PAGE and P.IG):
        P.log('Faltan los secretos META_PAGE_TOKEN, FB_PAGE_ID o IG_USER_ID.')
        sys.exit(1)
    est = json.load(open(P.EST, encoding='utf-8')) if os.path.exists(P.EST) else {}
    cal = {p['id']: p for p in json.load(open(P.CAL, encoding='utf-8'))}
    st = json.load(open(COM, encoding='utf-8')) if os.path.exists(COM) else {}
    st.setdefault('atendidos', {})
    st.setdefault('revisar', [])
    # Las publicaciones de comunidad se registran en estado.json y no necesitan una pieza comercial en el calendario.
    for _pid, _meta in est.items():
        if _meta.get('tipo') == 'comunidad':
            cal[_pid] = {'campana': 'comunidad'}
    ahora = dt.datetime.now(dt.timezone.utc)
    avisos = []
    hechos = 0

    try:
        ig_user = P.graph(P.IG, dict(fields='username'), method='GET').get('username', '')
    except Exception as e:
        ig_user = ''
        avisos.append('No pude leer el usuario de Instagram: ' + str(e)[:160])

    def registrar(cid, canal, pid, texto, accion, motivo, **extra):
        st['atendidos'][cid] = dict(canal=canal, pieza=pid, accion=accion, motivo=motivo,
                                    cuando=ahora.isoformat(timespec='seconds'), **extra)
        if accion == 'revisar':
            st['revisar'].append(dict(id=cid, canal=canal, pieza=pid, texto=texto[:300], motivo=motivo,
                                      cuando=ahora.isoformat(timespec='seconds')))
            st['revisar'] = st['revisar'][-100:]

    def atender(canal, pid, c_id, texto, de_pagina):
        nonlocal hechos
        if c_id in st['atendidos'] or de_pagina or propio(texto):
            return
        cat, motivo = clasificar(texto)
        es_kit = cal[pid].get('campana') == 'kit'
        es_postres = cal[pid].get('campana') == 'postres'
        es_hablando = cal[pid].get('campana') == 'hablando'
        es_calma = cal[pid].get('campana') == 'calma' or '/calma-mental/' in (cal[pid].get('enlace_landing') or '')   # incluye las citas y retos de Calma Mental
        es_comunidad = cal[pid].get('campana') == 'comunidad'
        if es_comunidad and cat == 'interes':
            cat, motivo = 'revisar', 'pregunta o posible solicitud; requiere respuesta humana'
        if (es_kit or es_postres or es_hablando or es_calma) and cat == 'edad':
            cat, motivo = 'revisar', 'pregunta'
        resumen = texto.replace('\n', ' ')[:90]
        if cat == 'revisar':
            P.log(f'  [{canal} {pid}] REVISAR ({motivo}): {resumen}')
            if not prueba:
                registrar(c_id, canal, pid, texto, 'revisar', motivo)
            return
        if hechos >= MAX_RESPUESTAS_POR_CORRIDA:
            return
        if es_comunidad:
            r = variante(R_COMUNIDAD, c_id)
        elif es_calma and cat == 'interes':
            if canal == 'facebook':
                r = variante(R_FB_CALMA, c_id).format(url=cal[pid]['enlace_landing'])
            else:
                r = variante(R_IG_CALMA, c_id)
        elif es_hablando and cat == 'interes':
            if canal == 'facebook':
                r = variante(R_FB_HABLANDO, c_id).format(url=cal[pid]['enlace_landing'])
            else:
                r = variante(R_IG_HABLANDO, c_id)
        elif es_postres and cat == 'interes':
            if canal == 'facebook':
                r = variante(R_FB_POSTRES, c_id).format(url=cal[pid]['enlace_landing'])
            else:
                r = variante(R_IG_POSTRES, c_id)
        elif es_kit and cat == 'interes':
            if canal == 'facebook':
                r = variante(R_FB_KIT, c_id).format(url=cal[pid]['enlace_landing'])
            else:
                r = variante(R_IG_KIT, c_id)
        elif cat == 'edad':
            if canal == 'facebook':
                r = variante(R_FB_EDAD, c_id).format(wa=cal[pid]['enlace_whatsapp'])
            else:
                r = variante(R_IG_EDAD, c_id)
        elif cat == 'interes':
            if canal == 'facebook':
                wa = cal[pid]['enlace_whatsapp']
                r = variante(R_FB_INTERES, c_id).format(wa=wa)
            else:
                r = variante(R_IG_INTERES, c_id)
        else:
            r = variante(R_GENERICO, c_id)
        P.log(f'  [{canal} {pid}] {cat.upper()}: "{resumen}" -> "{r[:70]}"')
        if prueba:
            return
        try:
            if canal == 'facebook':
                nid = P.graph(f'{c_id}/comments', dict(message=r)).get('id')
            else:
                nid = P.graph(f'{c_id}/replies', dict(message=r)).get('id')
            registrar(c_id, canal, pid, texto, 'respondido', motivo, respuesta=nid)
            hechos += 1
            time.sleep(PAUSA_S)
        except Exception as e:
            registrar(c_id, canal, pid, texto, 'error', str(e)[:200])
            P.log('    ERROR al responder:', str(e)[:200])

    for pid, s in est.items():
        if pid not in cal:
            continue
        t = parse_t(s.get('actualizado'))
        if t is None or (ahora - t.astimezone(dt.timezone.utc)).days > MAX_EDAD_PUBLICACION_D:
            continue
        # Facebook
        if s.get('facebook'):
            try:
                r = P.graph(f'{s["facebook"]}/comments',
                            dict(fields='id,message,from,created_time', filter='toplevel', limit=100), method='GET')
                for c in r.get('data', []):
                    ct = parse_t(c.get('created_time'))
                    if ct and (ahora - ct.astimezone(dt.timezone.utc)).total_seconds() > MAX_EDAD_COMENTARIO_H * 3600:
                        continue
                    de_pag = str((c.get('from') or {}).get('id', '')) == str(P.PAGE)
                    atender('facebook', pid, c['id'], c.get('message', ''), de_pag)
            except Exception as e:
                avisos.append(f'Facebook {pid}: {str(e)[:220]}')
        # Instagram
        if s.get('instagram'):
            try:
                try:
                    r = P.graph(f'{s["instagram"]}/comments', dict(fields='id,text,timestamp,username', limit=100), method='GET')
                except Exception:
                    r = P.graph(f'{s["instagram"]}/comments', dict(fields='id,text,timestamp', limit=100), method='GET')
                for c in r.get('data', []):
                    ct = parse_t(c.get('timestamp'))
                    if ct and (ahora - ct.astimezone(dt.timezone.utc)).total_seconds() > MAX_EDAD_COMENTARIO_H * 3600:
                        continue
                    de_pag = bool(ig_user) and c.get('username', '') == ig_user
                    atender('instagram', pid, c['id'], c.get('text', ''), de_pag)
            except Exception as e:
                avisos.append(f'Instagram {pid}: {str(e)[:220]}')

    for a in avisos:
        P.log('AVISO:', a)
        if os.environ.get('GITHUB_ACTIONS'):
            print('::warning::' + a.replace('\n', ' ')[:400])
    if any('permission' in a.lower() or '(#10)' in a or '(#200)' in a or '(#3)' in a for a in avisos):
        P.log('Parece faltar un permiso en el token: para leer comentarios necesita pages_read_user_engagement '
              '(Facebook) e instagram_manage_comments (Instagram).')
    if not prueba:
        json.dump(st, open(COM, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    P.log(f'Listo. Respuestas nuevas: {hechos}. Pendientes para revisar a mano: '
          f'{sum(1 for v in st["atendidos"].values() if v["accion"] == "revisar")}')


if __name__ == '__main__':
    main()
