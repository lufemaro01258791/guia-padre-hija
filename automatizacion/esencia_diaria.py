#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tres piezas orgánicas al día para Esencia de Hoy (6:00, 12:00 y 20:20, hora Colombia), hechas con la clave de OpenAI de Luis.

Fases (las corre .github/workflows/esencia-imagen-diaria.yml):
  crear <carpeta>     llena los espacios vacíos de mañana y pasado mañana (y lo que quede de hoy con --hoy):
                      aprende de los resultados -> escribe las frases -> pide la ilustración SIN letras -> pone las letras
                      por código (anuncios/estilo-referencias/desde_ilustracion.py) -> revisa la imagen -> la deja en la carpeta.
  integrar <carpeta>  pasa lo creado al calendario (Facebook e Instagram) y a la cola de TikTok. Se puede repetir sin duplicar.

Se prepara con anticipación porque el reloj de GitHub puede atrasarse varias horas; quien publica a la hora exacta es
«Publicar contenido» (FB e IG) y Buffer (TikTok). Toda llamada tiene tiempo límite: nunca se queda colgado.
Las imágenes de referencia de Luis no están aquí (repositorio público): se usa lo aprendido de ellas, en contenido/referencias/MOLDES.md.
"""
import base64
import datetime as dt
import difflib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'anuncios' / 'estilo-referencias'))
import agregar_calendario as AC  # noqa: E402

TZ = ZoneInfo('America/Bogota')
CAL, COLA = RAIZ / 'contenido/calendario.json', RAIZ / 'contenido/tiktok-cola.json'
DIARIAS = RAIZ / 'contenido/referencias/diarias.json'
RES, MEDIA = RAIZ / 'contenido/resultados', RAIZ / 'contenido/media'
HORAS = ['06:00', '12:00', '20:20']
DIAS_ADELANTE = 2
DIAS_GUARDAR_VIDEO = 21
TEXTO = os.environ.get('OPENAI_TEXT_MODEL') or 'gpt-5.5'
IMAGENES = [m for m in [os.environ.get('OPENAI_IMAGE_MODEL'), 'gpt-image-2.6-flare', 'gpt-image-2.5-flare', 'gpt-image-2'] if m]
CALIDAD = os.environ.get('OPENAI_IMAGE_QUALITY') or 'high'

MOLDES = {
    'lo que de verdad se recuerda': 'dos tiempos: lo que parece importante / lo que de verdad queda',
    'metáfora animal': 'primera persona; una familia de animales hace algo cotidiano y tierno',
    'pregunta que divide': 'una pregunta corta que obliga a elegir un bando con respeto, para comentar',
    'consejo para guardar': 'una frase útil que se puede decir o hacer hoy mismo',
    'valor propio': 'algo bueno de quien la comparte: límites, descanso, empezar tarde',
    'confesión con humor': 'una verdad cotidiana de familia contada con ternura y gracia',
}
TEMAS = ['crianza', 'familia', 'pareja', 'amistad', 'abuelos', 'limites', 'autoestima', 'calma']
OBJETIVOS = ['comentarios', 'compartidos', 'guardados', 'seguidores']


def log(*a):
    print(dt.datetime.now(TZ).strftime('%H:%M:%S'), *a, flush=True)


def leer(ruta, defecto):
    return json.loads(ruta.read_text(encoding='utf-8')) if ruta.exists() else defecto


def guardar(ruta, d):
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


# ------------------------------------------------------------------ OpenAI
class SinSaldo(RuntimeError):
    pass


def api(ruta, cuerpo, limite):
    """Llamada directa con tiempo límite. Reintenta 2 veces solo si el fallo es pasajero."""
    clave = os.environ.get('OPENAI_API_KEY', '').strip()
    if not clave:
        raise SystemExit('::error::Falta el secreto OPENAI_API_KEY en GitHub.')
    for intento in range(3):
        try:
            req = urllib.request.Request('https://api.openai.com/v1/' + ruta, data=json.dumps(cuerpo).encode(),
                                         headers={'Authorization': 'Bearer ' + clave, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=limite) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            det = e.read().decode(errors='replace')[:500]
            if 'insufficient_quota' in det or 'billing' in det:
                raise SinSaldo(det)
            if e.code not in (429, 500, 502, 503, 504) or intento == 2:
                raise RuntimeError(f'OpenAI HTTP {e.code}: {det}')
            log('  fallo pasajero', e.code, '- reintento')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if intento == 2:
                raise RuntimeError(f'OpenAI no respondió: {e}')
            log('  sin respuesta - reintento')
        time.sleep(15 * (intento + 1))


USO = {'texto_ent': 0, 'texto_sal': 0, 'img_ent': 0, 'img_sal': 0}


def pedir_json(entrada, nombre, esquema):
    r = api('responses', {'model': TEXTO, 'input': entrada, 'text': {'format': {
        'type': 'json_schema', 'name': nombre, 'strict': True, 'schema': esquema}}}, 180)
    u = r.get('usage') or {}
    USO['texto_ent'] += u.get('input_tokens', 0)
    USO['texto_sal'] += u.get('output_tokens', 0)
    txt = ''.join(c.get('text', '') for o in r.get('output', []) if o.get('type') == 'message' for c in o.get('content', []))
    return json.loads(txt)


def ilustrar(prompt, destino):
    ultimo = None
    for modelo in dict.fromkeys(IMAGENES):
        try:
            t0 = time.time()
            r = api('images/generations', {'model': modelo, 'prompt': prompt, 'size': '1024x1280', 'quality': CALIDAD}, 240)
            destino.write_bytes(base64.b64decode(r['data'][0]['b64_json']))
            u = r.get('usage') or {}
            USO['img_ent'] += u.get('input_tokens', 0)
            USO['img_sal'] += u.get('output_tokens', 0)
            log(f'  ilustración lista con {modelo} en {time.time() - t0:.0f} s')
            return
        except SinSaldo:
            raise
        except RuntimeError as e:
            ultimo = e
            log(f'  {modelo} no sirvió: {str(e)[:200]}')
    raise RuntimeError(f'Ningún modelo de imagen respondió: {ultimo}')


# ------------------------------------------------------------------ aprender
def aprendizaje():
    """Interacción por alcance (suma de todas las piezas del grupo, con 48 h o más). Un grupo opina desde 300 de alcance y 2 piezas."""
    archivos = sorted(RES.glob('20*.json'))
    filas = leer(archivos[-1], {}).get('filas', []) if archivos else []
    filas = filas + leer(RES / 'tiktok.json', {}).get('piezas', [])
    ahora = dt.datetime.now(TZ).replace(tzinfo=None)
    fichas = {d['id']: d for d in leer(DIARIAS, [])}
    g = {'molde': {}, 'tema': {}, 'hora': {}, 'plantilla': {}}
    tot = [0, 0]
    for f in filas:
        if f.get('campana') != 'referencias' or not f.get('alcance'):
            continue
        try:
            if (ahora - dt.datetime.fromisoformat(f"{f['fecha']}T{f['hora']}:00")).total_seconds() < 48 * 3600:
                continue
        except Exception:  # noqa: BLE001
            continue
        inter = (f.get('reacciones') or 0) + 3 * (f.get('comentarios') or 0) + 4 * (f.get('guardados') or 0) + 5 * (f.get('compartidos') or 0)
        tot[0] += inter
        tot[1] += f['alcance']
        for k in g:
            v = f.get(k) or fichas.get(f['id'], {}).get(k)
            if v:
                x = g[k].setdefault(v, [0, 0, set()])
                x[0] += inter
                x[1] += f['alcance']
                x[2].add(f['id'])
    media = 100 * tot[0] / tot[1] if tot[1] else 0
    puntaje, lineas = {}, []
    for k, vs in g.items():
        for v, (i, a, ids) in sorted(vs.items(), key=lambda kv: -kv[1][0] / kv[1][1]):
            if a < 300 or len(ids) < 2:
                continue
            t = 100 * i / a
            puntaje[(k, v)] = t / media if media else 1
            lineas.append(f'- {k} «{v}»: {t:.2f} % de interacción ({len(ids)} piezas, alcance {a}); media general {media:.2f} %')
    return puntaje, '\n'.join(lineas) or 'Todavía no hay datos suficientes: se prueba variado y no se declara ganador.'


def escoger(n, puntaje, historia):
    """Combinación de molde, tema y plantilla: gana lo que mejor rinde, sin repetir lo reciente. Uno de cada tres espacios explora."""
    recientes = historia[-6:]
    elegidos = []
    for k in range(n):
        explorar = len(historia + elegidos) % 3 == 2
        opciones = []
        for m in MOLDES:
            for t in TEMAS:
                p = 1.0 if explorar else puntaje.get(('molde', m), 1.0) * puntaje.get(('tema', t), 1.0)
                usados = recientes + elegidos
                p *= 0.55 ** sum(x['molde'] == m for x in usados) * 0.55 ** sum(x['tema'] == t for x in usados)
                opciones.append((p * random.uniform(0.85, 1.15), m, t))
        _, m, t = max(opciones)
        ult = (historia + elegidos)[-1]['plantilla'] if historia + elegidos else 'B'
        elegidos.append({'molde': m, 'tema': t, 'plantilla': 'B' if m == 'metáfora animal' else ('A' if ult == 'B' else 'B')})
    return elegidos


# ------------------------------------------------------------------ textos
def _obj(props):
    return {'type': 'object', 'properties': props, 'required': list(props), 'additionalProperties': False}


S = {'type': 'string'}
ESQ_PIEZA = _obj({'parte1': S, 'parte2': S, 'acento': S, 'escena': S, 'emoji': S, 'cuerpo': S, 'pregunta': S, 'hashtags': S,
                  'titulo_tiktok': S, 'objetivo': {'type': 'string', 'enum': OBJETIVOS}, 'hipotesis': S,
                  'balanza': {'type': 'string', 'enum': ['identidad', 'valor']}})
ESQ_LOTE = _obj({'piezas': {'type': 'array', 'items': ESQ_PIEZA}})
PROHIBIDO = re.compile(r'padre soltero|\$|garant[ií]a|compra|depresi[oó]n|ansiedad|cura\b|trauma', re.I)
EMOJI = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF]')


def frase(p):
    return (p['parte1'].strip() + ' ' + p['parte2'].strip()).strip()


def defectos(p, plantilla, previas):
    f, n = frase(p), len(frase(p).split())
    tope = 24 if plantilla == 'A' else 17
    e = []
    if not 7 <= n <= tope:
        e.append(f'la frase tiene {n} palabras (debe tener de 7 a {tope})')
    if not p['parte2'].strip():
        e.append('falta parte2')
    if not acentuar(f.split(), p['acento']):
        e.append('«acento» no aparece igual en la frase')
    todo = ' '.join([f, p['cuerpo'], p['pregunta'], p['titulo_tiktok']])
    if PROHIBIDO.search(todo):
        e.append('usa palabras no permitidas: ' + PROHIBIDO.search(todo).group(0))
    if EMOJI.search(todo):
        e.append('hay emojis fuera del campo emoji')
    if any(difflib.SequenceMatcher(None, f.lower(), x.lower()).ratio() > 0.72 for x in previas):
        e.append('se parece demasiado a una frase ya publicada')
    return e


def escribir(plan, fechas, resumen, previas):
    moldes = (RAIZ / 'contenido/referencias/MOLDES.md').read_text(encoding='utf-8')
    cabeza = moldes[:4200]
    banco = moldes[moldes.find('## Ángulos para los próximos lotes'):][:2200]
    pedido = '\n'.join(f"{i + 1}. {fechas[i]} · molde «{x['molde']}» ({MOLDES[x['molde']]}) · tema {x['tema']} · plantilla {x['plantilla']} "
                       f"(máximo {24 if x['plantilla'] == 'A' else 17} palabras en total; {'personas' if x['plantilla'] == 'A' else 'animales tiernos'} en la escena)"
                       for i, x in enumerate(plan))
    base = f"""Eres el director creativo de «Esencia de Hoy», página colombiana sobre familia, crianza, vínculos, límites y calma. Creas imágenes con frase para ganar me gusta, comentarios, guardados, compartidos y seguidores. No vendes nada.

LO QUE HACEN BIEN LAS REFERENCIAS (se copia el molde, jamás frases, personajes ni cuentas):
{cabeza}

{banco}

RESULTADOS REALES DE LO PUBLICADO:
{resumen}

FRASES YA USADAS (no repetir ni parafrasear):
{json.dumps(previas[-70:], ensure_ascii=False)}

ESCRIBE {len(plan)} PIEZAS, en este orden:
{pedido}

Reglas de la frase: español natural de Colombia, concreta (un gesto, un objeto, una hora del día), sin cursilería ni frase de almanaque; que alguien piense «esto me pasa a mí» y quiera mandársela a otra persona. Se entiende a la primera lectura y suena a como habla la gente: frases cortas con punto, sin punto y coma ni metáforas rebuscadas. Antes de responder piensa 5 opciones por pieza y entrega solo la que más gente reenviaría al grupo de la familia. Ortografía y puntuación perfectas, con ¿ y ¡ de apertura. Trata bien a mamás, papás, abuelos y personas sin hijos según el tema; no hables siempre de paternidad. Sin culpa, sin consejos médicos ni psicológicos, sin cifras, sin religión ni política, sin atribuir a autores. Si la fecha es especial en Colombia (31 de diciembre, 1 de enero, Reyes, regreso al colegio) puedes usarla con naturalidad.
Campos:
- parte1: primera mitad de la frase (prepara). parte2: el remate (aparece después en el video). Juntas forman la frase completa.
- acento: 1 o 2 palabras seguidas copiadas EXACTAS de parte1 o parte2, las que llevan la emoción.
- escena: EN INGLÉS, 40 a 70 palabras: qué se ve, quiénes (personajes originales, ropa, edades; latinoamericanos si son personas), qué hacen, lugar, luz y un detalle inolvidable. Que se entienda en un segundo y cuente lo mismo que la frase. Varía lugares, horas y personajes. Sin letreros, libros con letras, pantallas ni marcas.
- emoji: uno solo. cuerpo: 2 a 4 frases cortas o 3 pasos numerados en líneas aparte, útiles, sin emojis. pregunta: una que se conteste fácil en comentarios, sin emojis.
- hashtags: 5 o 6 en minúscula, separados por espacio. titulo_tiktok: máximo 60 caracteres, sin emojis.
- hipotesis: por qué creemos que funcionará, en una frase."""
    nota = ''
    for intento in range(3):
        lote = pedir_json(base + nota, 'lote', ESQ_LOTE)['piezas']
        fallas = [f'pieza {i + 1}: {d}' for i, p in enumerate(lote[:len(plan)]) for d in
                  defectos(p, plan[i]['plantilla'], previas + [frase(q) for q in lote[:i]])]
        if len(lote) < len(plan):
            fallas.append(f'faltan piezas: se pidieron {len(plan)}')
        if not fallas:
            return lote[:len(plan)]
        log('  textos por corregir:', '; '.join(fallas))
        nota = '\n\nTU VERSIÓN ANTERIOR FALLÓ. Corrige: ' + '; '.join(fallas) + '\nVersión anterior: ' + json.dumps(lote, ensure_ascii=False)
    buenas = [None if defectos(p, plan[i]['plantilla'], previas) else p for i, p in enumerate(lote[:len(plan)])]
    return buenas + [None] * (len(plan) - len(buenas))


# ------------------------------------------------------------------ imagen
ESTILO = ('Hand-painted children\'s storybook illustration: delicate watercolor washes with fine ink linework on warm cream watercolor paper (#F6E7CB), '
          'expressive faces, tender mood, rich natural detail, soft golden light. Original characters only, no resemblance to any known franchise. '
          'Vertical 4:5 page. ABSOLUTELY NO text, letters, numbers, signs, signature, watermark, frame or border anywhere. ')
HOJA = {'A': 'LAYOUT: the entire top 58% of the page is completely EMPTY plain cream paper. The whole scene, including heads and treetops, sits only in the bottom 42% as a WIDE, SHORT landscape band, '
             'as a vignette with soft irregular watercolor edges and a cream margin on both sides. SCENE: ',
        'B': 'LAYOUT: the top 30% of the page is completely EMPTY plain cream paper; the scene fills the rest edge to edge and its background dissolves softly upward into the cream paper. '
             'Characters\' heads stay below 36% of the page height. Animals as main characters. SCENE: '}


def limpio(w):
    return w.strip('.,;:!?¡¿()«»“”"…').lower()


def acentuar(palabras, acento):
    """Índices de las palabras seguidas que coinciden con el acento."""
    a = [limpio(x) for x in acento.split()]
    p = [limpio(x) for x in palabras]
    for i in range(len(p) - len(a) + 1):
        if a and p[i:i + len(a)] == a:
            return set(range(i, i + len(a)))
    return set()


def partir(palabras, tope):
    """Renglones parejos (mínima diferencia de largo) sin pasar de `tope` letras."""
    n = len(palabras)
    mejor = [(0, [])] + [(1e9, [])] * n
    for j in range(1, n + 1):
        for i in range(j):
            largo = len(' '.join(palabras[i:j]))
            if largo > tope and j - i > 1:
                continue
            c = mejor[i][0] + (tope - largo) ** 2 + 12
            if c < mejor[j][0]:
                mejor[j] = (c, mejor[i][1] + [(i, j)])
    return mejor[n][1]


def ficha(p, plantilla, semilla):
    p1, p2 = p['parte1'].split(), p['parte2'].split()
    marca = acentuar(p1 + p2, p['acento'])
    alto, ancho, inter, maxt = (530, 940, 1.12, 88) if plantilla == 'A' else (300, 950, 1.24, 72)
    opciones = []
    for tope in range(13, 34):
        r1, r2 = partir(p1, tope), partir(p2, tope)
        largo = max(len(' '.join(q[i:j])) for q, r in ((p1, r1), (p2, r2)) for i, j in r)
        opciones.append((min(maxt, ancho / (0.53 * largo), alto / (inter * (len(r1) + len(r2)))), -tope, r1, r2))
    tam, _, r1, r2 = max(opciones, key=lambda x: (round(x[0]), x[1]))

    def renglones(q, r, desde):
        return [' '.join(f'<em>{q[k]}</em>' if desde + k in marca else q[k] for k in range(i, j)) for i, j in r]
    t2 = round(0.6 + max(2.4, 0.34 * len(p1)), 1)
    tf = round(t2 + max(2.6, 0.36 * len(p2)), 1)
    g2 = {'t': t2, 'lineas': renglones(p2, r2, len(p1))}
    if plantilla == 'A':
        g2.update(subrayar=True, subrayar_ancho=400)
    f = {'plantilla': plantilla, 'tam': int(tam), 'interlinea': inter, 'texto_y': 70, 'desplazar_y': 0, 'fade': 90,
         'grupos': [{'t': 0.6, 'lineas': renglones(p1, r1, 0)}, g2],
         'firma_izq': 'Esencia de Hoy', 'firma_der': 'Guárdalo y compártelo', 't_firma': tf,
         'audio': [random.choice(['esperanza', 'nostalgia', 'calido']), semilla], 'cola': 3.6}
    if plantilla == 'B':
        f.update(texto_y=70, fade=150, fade_ganancia=2.2)
    return f


def filas_dibujo(a, x0=110, x1=970):
    """Primera y última fila con dibujo de verdad (distinto del papel) en la franja donde va el texto."""
    import cv2
    import numpy as np
    papel = np.median(a[:60].reshape(-1, 3), axis=0)
    d = np.abs(cv2.GaussianBlur(a, (0, 0), 3).astype(np.float32) - papel).sum(axis=2)
    filas = np.where((d[:, x0:x1] > 60).mean(axis=1) > 0.03)[0]
    return (int(filas[0]), int(filas[-1])) if len(filas) else (len(a) // 2, len(a) - 1)


def acomodar(ruta, f, destino):
    """Garantiza que las letras nunca pisen el dibujo: baja o achica la ilustración según el alto real del texto."""
    import cv2
    import numpy as np
    from PIL import Image
    im = Image.open(ruta).convert('RGB')
    a = np.asarray(im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS))[:1350]
    if len(a) < 1350:
        a = np.concatenate([a, np.repeat(a[-1:], 1350 - len(a), axis=0)])
    renglones = sum(len(g['lineas']) for g in f['grupos'])
    fin_texto = f['texto_y'] + round(renglones * f['tam'] * f['interlinea'])
    y0, y1 = filas_dibujo(a)
    if f['plantilla'] == 'B':
        baja = max(0, min(260, fin_texto + 25 - y0))
        if baja:
            a = np.concatenate([a[:baja][::-1], a[:1350 - baja]])
        Image.fromarray(a).save(destino)
        return
    y0, y1 = filas_dibujo(a, 0, 1080)
    arriba, abajo = fin_texto + 75, 1252              # debajo del subrayado y encima de las firmas
    e = min(1.0, (abajo - arriba) / (y1 - y0))
    rec = Image.fromarray(a[max(0, y0 - 12):min(1350, y1 + 12)])
    w, h = round(1080 * e), round(rec.height * e)
    rec = np.asarray(rec.resize((w, h), Image.LANCZOS)).astype(np.float32)
    papel = np.median(a[:60].reshape(-1, 3), axis=0)
    fondo = papel + np.random.default_rng(4).normal(0, 1.6, (1350, 1080, 1))
    borde = 34
    m = np.ones((h, w), np.float32)
    rampa = np.linspace(0, 1, borde) ** 1.3
    m[:borde] *= rampa[:, None]
    m[-borde:] *= rampa[::-1][:, None]
    m[:, :borde] *= rampa[None]
    m[:, -borde:] *= rampa[::-1][None]
    m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]
    x, y = (1080 - w) // 2, max(arriba - 12, abajo + 12 - h)
    h = min(h, 1350 - y)
    fondo[y:y + h, x:x + w] = fondo[y:y + h, x:x + w] * (1 - m[:h]) + rec[:h] * m[:h]
    Image.fromarray(np.clip(fondo, 0, 255).astype(np.uint8)).save(destino)


def montar(ilus, f, salida, id_):
    ruta, lista = salida / f'{id_}.ficha.json', salida / f'{id_}.lista.png'
    guardar(ruta, f)
    acomodar(ilus, f, lista)
    subprocess.run([sys.executable, str(RAIZ / 'anuncios/estilo-referencias/desde_ilustracion.py'), str(lista), str(salida), id_, str(ruta)],
                   check=True, timeout=600)


ESQ_REV = _obj({'apta': {'type': 'boolean'}, 'problema': S})


def revisar(post, p):
    b = base64.b64encode(post.read_bytes()).decode()
    return pedir_json([{'role': 'user', 'content': [
        {'type': 'input_text', 'text': 'Control de calidad antes de publicar. La imagen debe decir exactamente: «' + frase(p) + '» más la firma «Esencia de Hoy» y «Guárdalo y compártelo». '
         'Marca apta=false SOLO por un defecto claro: cualquier letra de la frase que toque o tape el dibujo, una cabeza o un objeto; texto cortado; otras letras o garabatos de texto dentro del dibujo; '
         'manos, caras o cuerpos deformes o de más; parecido evidente con un personaje famoso; escena que contradice la frase o resulta inapropiada. Detalles menores no cuentan. problema: en español, breve (vacío si está apta).'},
        {'type': 'input_image', 'image_url': 'data:image/jpeg;base64,' + b, 'detail': 'high'}]}], 'revision', ESQ_REV)


def producir(p, x, id_, salida):
    """Ilustración + letras + video. Dos intentos; si ninguno pasa la revisión, el espacio queda libre para la próxima corrida."""
    nota = ''
    for intento in (1, 2):
        carpeta = salida / id_
        shutil.rmtree(carpeta, ignore_errors=True)
        ilus = salida / f'{id_}-{intento}.png'
        ilustrar(ESTILO + HOJA[x['plantilla']] + p['escena'] + nota, ilus)
        montar(ilus, ficha(p, x['plantilla'], random.randint(10, 9999)), salida, id_)
        r = revisar(carpeta / 'post.jpg', p)
        if r['apta']:
            return True
        log(f'  {id_} intento {intento} no pasó la revisión: {r["problema"]}')
        nota = ' IMPORTANT, avoid this defect seen in a previous attempt: ' + r['problema']
    shutil.rmtree(carpeta, ignore_errors=True)
    return False


# ------------------------------------------------------------------ fases
def espacios(cal, con_hoy):
    ahora = dt.datetime.now(TZ).replace(tzinfo=None)
    ids = {e['id'] for e in cal}
    libres = []
    for d in range(0 if con_hoy else 1, DIAS_ADELANTE + 1):
        dia = ahora.date() + dt.timedelta(days=d)
        for k, h in enumerate(HORAS, 1):
            id_ = f'D{dia:%y%m%d}{k}'
            if id_ not in ids and dt.datetime.fromisoformat(f'{dia}T{h}:00') > ahora + dt.timedelta(minutes=30):
                libres.append((id_, dia.isoformat(), h))
    return libres


def crear(salida, con_hoy, tope):
    salida.mkdir(parents=True, exist_ok=True)
    cal, historia = leer(CAL, []), leer(DIARIAS, [])
    libres = espacios(cal, con_hoy)[:tope]
    if not libres:
        log('Mañana y pasado mañana ya están llenos. No se gasta nada.')
        return
    puntaje, resumen = aprendizaje()
    log('Lo aprendido:\n' + resumen)
    previas = [q.get('gancho', '') for q in leer(RAIZ / 'contenido/referencias/piezas.json', [])] + [h['gancho'] for h in historia]
    plan = escoger(len(libres), puntaje, historia)
    log(f'Escribiendo {len(libres)} piezas con {TEXTO}...')
    textos = escribir(plan, [f'{f} {h}' for _, f, h in libres], resumen, previas)
    listas, faltan = [], []
    for (id_, fecha, hora), x, p in zip(libres, plan, textos):
        try:
            log(f'{id_} ({fecha} {hora}) · {x["molde"]} · {x["tema"]}' + (f' · {frase(p)}' if p else ''))
            if not p or not producir(p, x, id_, salida):
                faltan.append(id_)
                continue
        except SinSaldo:
            guardar(salida / 'nuevas.json', listas)
            raise
        except Exception as e:  # noqa: BLE001
            log(f'  {id_} falló: {str(e)[:300]}')
            faltan.append(id_)
            continue
        listas.append(dict(id=id_, molde=x['molde'], tema=x['tema'], plantilla=x['plantilla'], balanza=p['balanza'], objetivo=p['objetivo'],
                           hipotesis=p['hipotesis'], emoji=p['emoji'], gancho=frase(p), cuerpo=p['cuerpo'], pregunta=p['pregunta'],
                           hashtags=p['hashtags'], titulo_tiktok=p['titulo_tiktok'], escena=p['escena'], fecha=fecha, hora=hora, hora_tt=hora))
        guardar(salida / 'nuevas.json', listas)
    log(f'Listas: {[q["id"] for q in listas]} · pendientes para la próxima corrida: {faltan}')
    log('Consumo de OpenAI (tokens):', json.dumps(USO))
    if not listas:
        raise SystemExit('::error::No quedó lista ninguna imagen; mira los mensajes de arriba.')


def integrar(salida):
    nuevas = leer(salida / 'nuevas.json', [])
    cal, cola, historia = leer(CAL, []), leer(COLA, {'piezas': []}), leer(DIARIAS, [])
    ya, ya_tt, ya_h = {e['id'] for e in cal}, {e['id'] for e in cola['piezas']}, {e['id'] for e in historia}
    for p in nuevas:
        destino = MEDIA / p['id']
        destino.mkdir(parents=True, exist_ok=True)
        for f in ('post.jpg', 'story.jpg', 'cover.jpg', 'reel.mp4'):
            shutil.copy(salida / p['id'] / f, destino / f)
        if p['id'] not in ya:
            e = AC.entrada(p, p['fecha'])
            ocupadas = {c['hora'] for c in cal if c['fecha'] == p['fecha']}
            if e['hora'] in ocupadas:            # no salir en el mismo minuto que otra publicación ya programada
                t = dt.datetime.strptime(e['hora'], '%H:%M') + dt.timedelta(minutes=20)
                e['hora'] = t.strftime('%H:%M')
            e['serie'] = 'diaria'
            cal.append(e)
        if p['id'] not in ya_tt:
            cola['piezas'].append(dict(AC.entrada_tiktok(p, p['fecha']), serie='diaria'))
        if p['id'] not in ya_h:
            historia.append(p)
    cal.sort(key=lambda e: (e['fecha'], e['hora']))
    cola['piezas'].sort(key=lambda e: e['dueAt'])
    CAL.write_text(json.dumps(cal, ensure_ascii=False, indent=2), encoding='utf-8')
    COLA.write_text(json.dumps(cola, ensure_ascii=False, indent=2), encoding='utf-8')
    guardar(DIARIAS, historia)
    # Los videos viejos de esta serie ya salieron: se quitan para no llenar GitHub Pages (tope de 1 GB). La imagen se conserva.
    limite = (dt.datetime.now(TZ).date() - dt.timedelta(days=DIAS_GUARDAR_VIDEO)).isoformat()
    for p in historia:
        if p['fecha'] < limite:
            for f in ('reel.mp4', 'cover.jpg', 'story.jpg'):
                (MEDIA / p['id'] / f).unlink(missing_ok=True)
    print('Integradas:', [p['id'] for p in nuevas])


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('crear', 'integrar'):
        raise SystemExit(__doc__)
    carpeta = Path(sys.argv[2]).resolve()
    if sys.argv[1] == 'crear':
        try:
            crear(carpeta, '--hoy' in sys.argv, int(os.environ.get('TOPE') or 6))
        except SinSaldo as e:
            raise SystemExit('::error::La cuenta de OpenAI se quedó sin saldo. Recarga en platform.openai.com > Billing. Detalle: ' + str(e)[:200])
    else:
        integrar(carpeta)
