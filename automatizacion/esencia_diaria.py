#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tres piezas orgánicas al día para Esencia de Hoy (6:00, 12:00 y 20:20, hora Colombia), SIN claves ni pagos.

Quién hace qué (decisión de Luis, 30 dic 2026: nada de OpenAI ni Gemini):
  - Claude (tarea programada diaria): lee resultados, escribe las frases, MIRA las ilustraciones y escoge.
  - GitHub («Ilustraciones gratis»): dibuja con un modelo abierto (licencia Apache 2.0) en su propio computador.
  - Este programa: valida textos, pone las letras, arma el video y agenda.

Uso (siempre desde la raíz del repositorio):
  plan                               espacios libres, lo aprendido, molde/tema de cada espacio y frases ya usadas
  pedir <textos.json>                valida y guarda en pedidos.json (al subirlo, GitHub dibuja 2 opciones por pieza)
  armar <carpeta> <eleccion.json>    {"D2701021": 1, "D2701022": 0}: 1 o 2 = opción escogida; 0 = ninguna sirve (libera el espacio)
  integrar <carpeta>                 pasa lo armado al calendario (FB e IG) y a la cola de TikTok; se puede repetir sin duplicar
"""
import datetime as dt
import difflib
import json
import random
import re
import shutil
import subprocess
import sys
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
DIAS_ADELANTE = 3
DIAS_GUARDAR_VIDEO = 21
PEDIDOS = RAIZ / 'contenido/referencias/pedidos.json'
DIBUJOS = RAIZ / 'contenido/referencias/ilustraciones/diarias'
PAPEL = (247, 232, 205)

MOLDES = {
    'lo que de verdad se recuerda': 'dos tiempos: lo que parece importante / lo que de verdad queda',
    'metáfora animal': 'primera persona; una familia de animales hace algo cotidiano y tierno',
    'pregunta que divide': 'una pregunta corta que obliga a elegir un bando con respeto, para comentar',
    'consejo para guardar': 'una frase útil que se puede decir o hacer hoy mismo',
    'valor propio': 'algo bueno de quien la comparte: límites, descanso, empezar tarde',
    'metáfora con objetos': 'sin personas: uno o dos objetos cotidianos cuentan una verdad sobre vínculos o sobre salir adelante',
    'confesión con humor': 'una verdad cotidiana de familia contada con ternura y gracia',
}
TEMAS = ['crianza', 'familia', 'pareja', 'amistad', 'abuelos', 'limites', 'autoestima', 'calma', 'fe', 'nostalgia', 'futbol', 'mascotas', 'trabajo', 'humor']
OBJETIVOS = ['comentarios', 'compartidos', 'guardados', 'seguidores']


def log(*a):
    print(dt.datetime.now(TZ).strftime('%H:%M:%S'), *a, flush=True)


def leer(ruta, defecto):
    return json.loads(ruta.read_text(encoding='utf-8')) if ruta.exists() else defecto


def guardar(ruta, d):
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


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
        elegidos.append({'molde': m, 'tema': t, 'plantilla': 'B' if m == 'metáfora animal' else 'C' if m == 'metáfora con objetos' else ('A' if ult == 'B' else 'B')})
    return elegidos


# ------------------------------------------------------------------ textos
CAMPOS = ['parte1', 'parte2', 'acento', 'escena', 'emoji', 'cuerpo', 'pregunta', 'hashtags', 'titulo_tiktok', 'objetivo', 'hipotesis', 'balanza']
PROHIBIDO = re.compile(r'padre soltero|\$|garant[ií]a|compra|depresi[oó]n|ansiedad|cura\b|trauma', re.I)
EMOJI = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF]')


TOPES = {'A': 24, 'B': 17, 'C': 20}
GUIA = {'A': 'personas, letra a mano arriba', 'B': 'animales, letra con serifa arriba',
        'C': 'objetos a lápiz y acuarela, SIN personas ni animales protagonistas; la frase va en el centro y el dibujo la rodea por abajo y por los lados'}


def frase(p):
    return (p['parte1'].strip() + ' ' + p['parte2'].strip()).strip()


def defectos(p, plantilla, previas):
    f, n = frase(p), len(frase(p).split())
    tope = TOPES[plantilla]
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


# ------------------------------------------------------------------ imagen
ESTILO = ("Hand-painted children's storybook illustration, delicate watercolor washes with fine ink linework on warm cream watercolor paper, "
          'expressive tender faces, soft golden light. ')
HOJA = ' The top 45% of the picture is plain empty cream paper; the scene is a wide soft-edged vignette at the bottom. No text, no letters, no signs.'


ESTILO_C = ('Fine graphite pencil drawing with cross-hatching and delicate muted watercolor touches on ivory textured paper, vintage botanical notebook style, poetic still life, '
            'mostly gray pencil with a few soft color accents. ')
HOJA_C = (' COMPOSITION: the objects rest on an old wooden table along the bottom third; slender stems, leaves or smoke climb along the left and right edges. '
          'The whole center and top of the page is large plain empty ivory paper. No text, no letters, no handwriting, no people.')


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


def ficha(p, plantilla, semilla, caja=None):
    """`caja` = (alto, ancho) del hueco real donde va la frase; sin ella se usan las medidas normales de la plantilla."""
    p1, p2 = p['parte1'].split(), p['parte2'].split()
    marca = acentuar(p1 + p2, p['acento'])
    alto, ancho, inter, maxt = (530, 940, 1.12, 88) if plantilla == 'A' else (300, 950, 1.24, 72) if plantilla == 'B' else (520, 640, 1.28, 70)
    if caja:
        alto, ancho = caja
    opciones = []
    for tope in range(9 if caja else 13, 34):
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
    f = {'plantilla': 'A' if plantilla == 'A' else 'B', 'centro': plantilla == 'C', 'tam': int(tam), 'interlinea': inter, 'texto_y': 70, 'desplazar_y': 0, 'fade': 90,
         'grupos': [{'t': 0.6, 'lineas': renglones(p1, r1, 0)}, g2],
         'firma_izq': 'Esencia de Hoy', 'firma_der': 'Guárdalo y compártelo', 't_firma': tf,
         'audio': [random.choice(['esperanza', 'nostalgia', 'calido']), semilla], 'cola': 3.6}
    if plantilla != 'A':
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


def hueco(a, rehacer):
    """Estilo C con el centro ocupado (un tallo, una llama): busca el rectángulo de papel libre donde la letra quede más grande.
    Devuelve (ficha nueva, x0, x1, y) o None si ni así cabe con letra legible (46 px o más)."""
    import cv2
    import numpy as np
    sucio = np.abs(cv2.GaussianBlur(a, (0, 0), 3).astype(np.float32) - np.array(PAPEL)).sum(axis=2) > 70
    mejor = None
    for ancho in range(400, 861, 20):
        for x0 in range(60, 1020 - ancho + 1, 20):
            libre = sucio[:, x0 - 20:x0 + ancho + 20].mean(axis=1) < 0.004
            largo, ini = (0, 0), None
            for y in range(60, 1180):
                if libre[y] and ini is None:
                    ini = y
                if ini is not None and (not libre[y] or y == 1179):
                    largo, ini = max(largo, (y - ini, ini)), None
            if largo[0] < 260:
                continue
            f = rehacer((min(520, largo[0] - 50), ancho))
            nota = f['tam'] - abs(x0 + ancho / 2 - 540) / 40       # letra grande primero; después, cerca del centro
            if f['tam'] >= 46 and (mejor is None or nota > mejor[0]):
                alto = round(sum(len(g['lineas']) for g in f['grupos']) * f['tam'] * f['interlinea'])
                mejor = (nota, f, x0, x0 + ancho, int(largo[1] + (largo[0] - alto) * 0.5))
    return mejor[1:] if mejor else None


def acomodar(ruta, f, destino, rehacer=None):
    """Garantiza que las letras nunca pisen el dibujo: baja o achica la ilustración según el alto real del texto."""
    import cv2
    import numpy as np
    from PIL import Image
    im = Image.open(ruta).convert('RGB')
    a = np.asarray(im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS))[:1350]
    if len(a) < 1350:
        a = np.concatenate([a, np.repeat(a[-1:], 1350 - len(a), axis=0)])
    # el modelo a veces deja el papel blanco o frío: se lleva al crema cálido de la marca
    claro = np.median(a[:120].reshape(-1, 3), axis=0)
    a = np.clip(a * (np.array(PAPEL) / np.maximum(claro, 1)), 0, 255).astype(np.uint8)
    renglones = sum(len(g['lineas']) for g in f['grupos'])
    fin_texto = f['texto_y'] + round(renglones * f['tam'] * f['interlinea'])
    y0, y1 = filas_dibujo(a)
    if f.get('centro'):
        # estilo C: la frase va en el hueco de papel más alto que haya en el centro
        import cv2 as _cv
        banda = np.abs(_cv.GaussianBlur(a, (0, 0), 3).astype(np.float32) - np.array(PAPEL)).sum(axis=2)[:, 210:870]
        libre = (banda > 70).mean(axis=1) < 0.02
        mejor, ini = (0, 0), None
        for y in range(60, 1180):
            if libre[y] and ini is None:
                ini = y
            if ini is not None and (not libre[y] or y == 1179):
                mejor, ini = max(mejor, (y - ini, ini)), None
        alto = fin_texto - f['texto_y']
        if mejor[0] < alto + 50:
            h = hueco(a, rehacer) if rehacer else None
            if h:
                nueva, x0, x1, y = h
                f.update(nueva, caja_x=[x0, 1080 - x1], texto_y=y)
                Image.fromarray(a).save(destino)
                return
            raise SystemExit(f'El dibujo no deja espacio en el centro (hay {mejor[0]} px y se necesitan {alto + 50}): usa la otra opción o 0.')
        # dentro del hueco, la altura donde la frase pisa menos trazos suaves (vapor, humo); a igualdad, la más centrada
        tinta = np.cumsum(np.concatenate([[0], (banda > 28).mean(axis=1)]))
        medio = mejor[1] + (mejor[0] - alto) * 0.5
        f['texto_y'] = int(min(range(mejor[1] + 20, mejor[1] + mejor[0] - alto - 20),
                               key=lambda y: (tinta[y + alto] - tinta[y]) + abs(y - medio) / 100))
        Image.fromarray(a).save(destino)
        return
    lados = np.concatenate([a[y0:y1, :14], a[y0:y1, -14:]], axis=1).astype(np.float32)
    suelto = (np.abs(lados - np.array(PAPEL)).sum(axis=2) > 75).mean() < 0.35     # viñeta con papel a los lados
    if f['plantilla'] == 'B' and not suelto:
        baja = max(0, min(260, fin_texto + 25 - y0))
        if baja:
            a = np.concatenate([a[:baja][::-1], a[:1350 - baja]])
        Image.fromarray(a).save(destino)
        return
    y0, y1 = filas_dibujo(a, 0, 1080)
    arriba, abajo = fin_texto + (75 if f['plantilla'] == 'A' else 40), 1252   # debajo del texto y encima de las firmas
    e = min(1.0, (abajo - arriba) / (y1 - y0))       # nunca se agranda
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


def montar(ilus, f, salida, id_, rehacer=None):
    ruta, lista = salida / f'{id_}.ficha.json', salida / f'{id_}.lista.png'
    acomodar(ilus, f, lista, rehacer)
    guardar(ruta, f)
    subprocess.run([sys.executable, str(RAIZ / 'anuncios/estilo-referencias/desde_ilustracion.py'), str(lista), str(salida), id_, str(ruta)],
                   check=True, timeout=600)


# ------------------------------------------------------------------ fases
def espacios(cal, con_hoy):
    ahora = dt.datetime.now(TZ).replace(tzinfo=None)
    ids = {e['id'] for e in cal} | {p['id'] for p in leer(PEDIDOS, [])}
    libres = []
    for d in range(0 if con_hoy else 1, DIAS_ADELANTE + 1):
        dia = ahora.date() + dt.timedelta(days=d)
        for k, h in enumerate(HORAS, 1):
            id_ = f'D{dia:%y%m%d}{k}'
            if id_ not in ids and dt.datetime.fromisoformat(f'{dia}T{h}:00') > ahora + dt.timedelta(minutes=30):
                libres.append((id_, dia.isoformat(), h))
    return libres


def plan():
    cal, historia, pedidos = leer(CAL, []), leer(DIARIAS, []), leer(PEDIDOS, [])
    print('PEDIDOS EN CURSO (ilustraciones listas):')
    for p in pedidos:
        print(' ', p['id'], p['fecha'], p['hora'], '|', p['gancho'], '|', [str(x.relative_to(RAIZ)) for x in sorted(DIBUJOS.glob(p['id'] + '-*.jpg'))])
    puntaje, resumen = aprendizaje()
    print('\nLO APRENDIDO:\n' + resumen)
    libres = espacios(cal, False)
    pl = escoger(len(libres), puntaje, historia + pedidos)
    print('\nESPACIOS LIBRES (una pieza para cada uno, en este orden):')
    for (i, f, h), x in zip(libres, pl):
        print(f"  {i} {f} {h} | molde «{x['molde']}»: {MOLDES[x['molde']]} | tema {x['tema']} | plantilla {x['plantilla']} "
              f"({GUIA[x['plantilla']]}; máximo {TOPES[x['plantilla']]} palabras)")
    usadas = {q.get('gancho') for q in historia + pedidos}
    banco = [b for b in leer(RAIZ / 'contenido/referencias/banco_frases.json', []) if frase(b) not in usadas]
    if banco:
        print('\nBANCO DE FRASES LISTAS (usar primero, sin dos del mismo tema seguidas; valen con su molde, tema y plantilla):')
        for b in banco:
            print(f"  - parte1: {b['parte1']} | parte2: {b['parte2']} | acento: {b['acento']} | {b['molde']} · {b['tema']} · {b['plantilla']} | nació de: {b['referencia']}")
    print('\nFRASES YA USADAS (no repetir ni parafrasear):')
    for q in leer(RAIZ / 'contenido/referencias/piezas.json', [])[-30:] + historia[-60:] + pedidos:
        print('  -', q.get('gancho'))


def pedir(ruta):
    """Cada texto: id, fecha, hora, molde, tema, plantilla (como los dio «plan») + CAMPOS."""
    nuevos, pedidos = json.loads(Path(ruta).read_text(encoding='utf-8')), leer(PEDIDOS, [])
    usadas = [q.get('gancho', '') for q in leer(RAIZ / 'contenido/referencias/piezas.json', []) + leer(DIARIAS, []) + pedidos]
    libres = {i: (f, h) for i, f, h in espacios(leer(CAL, []), False)}
    fallas = []
    for p in nuevos:
        e = [f'falta {c}' for c in ['id', 'molde', 'tema', 'plantilla'] + CAMPOS if not p.get(c)]
        if not e:
            if p['id'] not in libres:
                e.append('ese espacio no está libre')
            if p['molde'] not in MOLDES or p['tema'] not in TEMAS or p['objetivo'] not in OBJETIVOS or p['plantilla'] not in TOPES or p['balanza'] not in ('identidad', 'valor'):
                e.append('molde, tema, objetivo, plantilla o balanza fuera de la lista')
            e += defectos(p, p['plantilla'], usadas)
            usadas.append(frase(p))
        fallas += [f"{p.get('id')}: {x}" for x in e]
    if fallas:
        raise SystemExit('NO se guardó. Corrige:\n  ' + '\n  '.join(fallas))
    for p in nuevos:
        p['fecha'], p['hora'] = libres[p['id']]
        p.update(hora_tt=p['hora'], gancho=frase(p), prompt=(ESTILO_C if p['plantilla'] == 'C' else ESTILO) + p['escena'].strip() + (HOJA_C if p['plantilla'] == 'C' else HOJA))
    guardar(PEDIDOS, pedidos + nuevos)
    print('Pedidas:', [p['id'] for p in nuevos], '· sube el cambio y GitHub las dibuja (unos 60 minutos).')


def armar(salida, ruta):
    salida.mkdir(parents=True, exist_ok=True)
    eleccion, pedidos = json.loads(Path(ruta).read_text(encoding='utf-8')), {p['id']: p for p in leer(PEDIDOS, [])}
    listas = []
    for id_, v in eleccion.items():
        if v:
            p = pedidos[id_]
            semilla = random.randint(10, 9999)
            montar(DIBUJOS / f'{id_}-{v}.jpg', ficha(p, p['plantilla'], semilla), salida, id_,
                   lambda caja, p=p, semilla=semilla: ficha(p, p['plantilla'], semilla, caja))
            listas.append({k: x for k, x in p.items() if k not in ('prompt', 'parte1', 'parte2', 'acento')})
    guardar(salida / 'nuevas.json', listas)
    guardar(salida / 'resueltas.json', list(eleccion))
    print('Armadas:', [p['id'] for p in listas], '· mira cada', salida / '<ID>/post.jpg', 'antes de integrar.')


def sin_venta(e, tt=False):
    """Esta serie es solo para crecer (comentarios, compartidos, seguidores): nada de tienda ni enlaces (Luis, 31 dic 2026)."""
    if tt:
        e['texto'] = e['texto'].replace(' Link en el perfil.', '')
        return e
    e['instagram'] = e['instagram'].replace(' Link en la bio.', '')
    e['facebook_comentario'] = '💬 Te leemos aquí abajo. Y si te gustó, sigue Esencia de Hoy: cada día hay una nueva.'
    e['instagram_comentario'] = '💬 Te leemos en los comentarios.'
    e['enlace_landing'] = e['enlace_whatsapp'] = None
    return e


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
            cal.append(sin_venta(e))
        if p['id'] not in ya_tt:
            cola['piezas'].append(sin_venta(dict(AC.entrada_tiktok(p, p['fecha']), serie='diaria'), True))
        if p['id'] not in ya_h:
            historia.append(p)
    cal.sort(key=lambda e: (e['fecha'], e['hora']))
    cola['piezas'].sort(key=lambda e: e['dueAt'])
    CAL.write_text(json.dumps(cal, ensure_ascii=False, indent=2), encoding='utf-8')
    COLA.write_text(json.dumps(cola, ensure_ascii=False, indent=2), encoding='utf-8')
    guardar(DIARIAS, historia)
    hechas = set(leer(salida / 'resueltas.json', []))
    guardar(PEDIDOS, [p for p in leer(PEDIDOS, []) if p['id'] not in hechas])
    for i in hechas:                              # las opciones ya resueltas no se guardan: la imagen final queda en contenido/media
        for x in DIBUJOS.glob(f'{i}-*.jpg'):
            x.unlink()
    # Los videos viejos de esta serie ya salieron: se quitan para no llenar GitHub Pages (tope de 1 GB). La imagen se conserva.
    limite = (dt.datetime.now(TZ).date() - dt.timedelta(days=DIAS_GUARDAR_VIDEO)).isoformat()
    for p in historia:
        if p['fecha'] < limite:
            for f in ('reel.mp4', 'cover.jpg', 'story.jpg'):
                (MEDIA / p['id'] / f).unlink(missing_ok=True)
    print('Integradas:', [p['id'] for p in nuevas])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['plan']:
        plan()
    elif a[:1] == ['pedir'] and len(a) == 2:
        pedir(a[1])
    elif a[:1] == ['armar'] and len(a) == 3:
        armar(Path(a[1]).resolve(), a[2])
    elif a[:1] == ['integrar'] and len(a) == 2:
        integrar(Path(a[1]).resolve())
    else:
        raise SystemExit(__doc__)
