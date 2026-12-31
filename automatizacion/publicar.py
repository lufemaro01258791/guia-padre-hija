#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Publica en la Página de Facebook y en Instagram lo que toque según contenido/calendario.json.

Lo mantiene vivo automatizacion/bucle.py desde GitHub Actions (.github/workflows/publicar.yml): revisa el calendario cada minuto.
Usa únicamente la biblioteca estándar de Python. Los secretos vienen del entorno:
  META_PAGE_TOKEN  token de acceso de la Página (larga duración)
  FB_PAGE_ID       id de la Página de Facebook
  IG_USER_ID       id de la cuenta profesional de Instagram vinculada a la Página
Opcionales:
  MEDIA_BASE       dirección pública donde están los archivos (por defecto GitHub Pages del repo)
  GRAPH_VERSION    versión de la API de Meta (por defecto v26.0)

Uso:
  python automatizacion/publicar.py              publica lo que ya esté a tiempo
  python automatizacion/publicar.py --prueba     muestra qué publicaría, sin publicar
  python automatizacion/publicar.py --solo R01   publica esa pieza ahora (aunque no sea su fecha)
"""
import os, sys, json, time, datetime as dt, urllib.request, urllib.parse, urllib.error
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAL = os.path.join(RAIZ, 'contenido', 'calendario.json')
EST = os.path.join(RAIZ, 'contenido', 'estado.json')
TZ = ZoneInfo('America/Bogota')
GV = os.environ.get('GRAPH_VERSION', 'v26.0')
BASE = os.environ.get('MEDIA_BASE', 'https://lufemaro01258791.github.io/guia-padre-hija/').rstrip('/') + '/'
TOKEN = os.environ.get('META_PAGE_TOKEN', '')
PAGE = os.environ.get('FB_PAGE_ID', '')
IG = os.environ.get('IG_USER_ID', '')
GRAPH_HOST = os.environ.get('GRAPH_HOST', 'https://graph.facebook.com')
RUPLOAD_HOST = os.environ.get('RUPLOAD_HOST', 'https://rupload.facebook.com')
MAX_ATRASO_H = 36      # si una pieza lleva más de 36 h vencida, no se publica sola
MAX_INTENTOS = 4


def log(*a):
    print(*a, flush=True)


def http(method, url, data=None, headers=None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            txt = r.read().decode()
    except urllib.error.HTTPError as e:
        txt = e.read().decode()
        raise RuntimeError(f'HTTP {e.code}: {txt[:600]}')
    return json.loads(txt) if txt else {}


def graph(path, data=None, method='POST'):
    d = dict(data or {})
    d['access_token'] = TOKEN
    url = f'{GRAPH_HOST}/{GV}/{path}'
    if method == 'GET':
        return http('GET', url + '?' + urllib.parse.urlencode(d))
    return http('POST', url, d)


def u(rel):
    return BASE + rel


# ---------------------------------------------------------------- Facebook
def fb_foto(url, texto):
    r = graph(f'{PAGE}/photos', dict(url=url, caption=texto, published='true'))
    return r.get('post_id') or r.get('id')


def fb_album(urls, texto):
    ids = []
    for x in urls:
        r = graph(f'{PAGE}/photos', dict(url=x, published='false'))
        ids.append(r['id'])
    d = dict(message=texto)
    for i, fid in enumerate(ids):
        d[f'attached_media[{i}]'] = json.dumps({'media_fbid': fid})
    return graph(f'{PAGE}/feed', d)['id']


def fb_reel(url, texto):
    ini = graph(f'{PAGE}/video_reels', dict(upload_phase='start'))
    vid = ini['video_id']
    http('POST', f'{RUPLOAD_HOST}/video-upload/{GV}/{vid}', None,
         {'Authorization': 'OAuth ' + TOKEN, 'file_url': url})
    graph(f'{PAGE}/video_reels', dict(video_id=vid, upload_phase='finish', video_state='PUBLISHED', description=texto))
    return vid


def fb_comentario(obj_id, texto):
    for i in range(6):
        try:
            return graph(f'{obj_id}/comments', dict(message=texto)).get('id')
        except RuntimeError as e:
            log('  comentario aún no disponible:', str(e)[:120])
            time.sleep(20)
    return None


# ---------------------------------------------------------------- Instagram
def ig_esperar(cid, max_s=600):
    t0 = time.time()
    while time.time() - t0 < max_s:
        s = graph(cid, dict(fields='status_code'), method='GET').get('status_code')
        if s == 'FINISHED':
            return
        if s in ('ERROR', 'EXPIRED'):
            raise RuntimeError('Instagram rechazó el contenedor: ' + str(s))
        time.sleep(15)
    raise RuntimeError('Instagram tardó demasiado en procesar el archivo')


def ig_comentario(media_id, texto):
    for i in range(4):
        try:
            return graph(f'{media_id}/comments', dict(message=texto)).get('id')
        except RuntimeError as e:
            detalle = str(e)
            # La publicación del contenido ya puede haber salido; no repetir cuatro veces
            # cuando Meta indica que la app no tiene permiso para comentar en Instagram.
            if '(#10)' in detalle or 'permission for this action' in detalle.lower():
                log('  comentario de Instagram omitido: Meta no ha concedido el permiso de comentarios.')
                return None
            log('  comentario de Instagram aún no disponible:', detalle[:120])
            time.sleep(15)
    return None


def ig_publicar(cid):
    ig_esperar(cid)
    return graph(f'{IG}/media_publish', dict(creation_id=cid))['id']


def ig_imagen(url, texto):
    return ig_publicar(graph(f'{IG}/media', dict(image_url=url, caption=texto))['id'])


def ig_carrusel(urls, texto):
    hijos = []
    for x in urls:
        c = graph(f'{IG}/media', dict(image_url=x, is_carousel_item='true'))['id']
        ig_esperar(c)
        hijos.append(c)
    cid = graph(f'{IG}/media', dict(media_type='CAROUSEL', children=','.join(hijos), caption=texto))['id']
    return ig_publicar(cid)


def ig_reel(url, texto, portada=None):
    d = dict(media_type='REELS', video_url=url, caption=texto, share_to_feed='true')
    if portada:
        d['cover_url'] = portada
    return ig_publicar(graph(f'{IG}/media', d)['id'])


# ---------------------------------------------------------------- lógica
def publicar_pieza(p, canales, prueba):
    medios = [u(m) for m in p['medios']]
    res = {}
    for canal in canales:
        if prueba:
            log(f'  [prueba] {canal}: {p["formato"]} -> {medios[0]}' + (f' (+{len(medios) - 1})' if len(medios) > 1 else ''))
            continue
        if canal == 'facebook':
            if p['formato'] == 'reel':
                oid = fb_reel(medios[0], p['facebook'])
            elif p['formato'] == 'carousel':
                oid = fb_album(medios, p['facebook'])
            else:
                oid = fb_foto(medios[0], p['facebook'])
            res['facebook'] = oid
            if p.get('facebook_comentario'):
                try:
                    fb_comentario(oid, p['facebook_comentario'])
                except Exception as e:
                    log('  no se pudo dejar el primer comentario:', e)
        else:
            if p['formato'] == 'reel':
                oid = ig_reel(medios[0], p['instagram'], u(p['portada']) if p.get('portada') else None)
            elif p['formato'] == 'carousel':
                oid = ig_carrusel(medios, p['instagram'])
            else:
                oid = ig_imagen(medios[0], p['instagram'])
            res['instagram'] = oid
            if p.get('instagram_comentario'):
                try:
                    ig_comentario(oid, p['instagram_comentario'])
                except Exception as e:
                    log('  no se pudo dejar el primer comentario en Instagram:', e)
    return res


def main():
    prueba = '--prueba' in sys.argv
    solo = sys.argv[sys.argv.index('--solo') + 1] if '--solo' in sys.argv else None
    cal = json.load(open(CAL, encoding='utf-8'))
    est = json.load(open(EST, encoding='utf-8')) if os.path.exists(EST) else {}
    ahora = dt.datetime.now(TZ)
    if not prueba and not (TOKEN and PAGE and IG):
        log('Faltan los secretos META_PAGE_TOKEN, FB_PAGE_ID o IG_USER_ID. No se publica nada.')
        sys.exit(1)
    hechos = 0
    for p in cal:
        if solo and p['id'] != solo:
            continue
        due = dt.datetime.fromisoformat(f'{p["fecha"]}T{p["hora"]}:00').replace(tzinfo=TZ)
        if not solo and due > ahora:
            continue
        s = est.setdefault(p['id'], {})
        if not solo and ahora - due > dt.timedelta(hours=MAX_ATRASO_H) and not s.get('facebook') and not s.get('instagram'):
            if not s.get('omitida'):
                s['omitida'] = 'vencida sin publicar'
                log(p['id'], 'vencida hace más de', MAX_ATRASO_H, 'h: no se publica sola (usa --solo', p['id'] + ')')
            continue
        pendientes = [c for c in ('facebook', 'instagram') if not s.get(c)]
        if not pendientes or (s.get('intentos', 0) >= MAX_INTENTOS and not solo):
            continue
        log(f'Publicando {p["id"]} ({p["formato"]}) en: ' + ', '.join(pendientes))
        for canal in pendientes:
            try:
                r = publicar_pieza(p, [canal], prueba)
                if r.get(canal):
                    s[canal] = r[canal]
                    s.pop('error_' + canal, None)
                    log(f'  {canal}: publicado ({r[canal]})')
                    hechos += 1
                    # se guarda enseguida: si algo falla después, esa pieza no se vuelve a publicar
                    if not prueba:
                        s['actualizado'] = ahora.isoformat(timespec='seconds')
                        json.dump(est, open(EST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            except Exception as e:
                s['intentos'] = s.get('intentos', 0) + 1
                s['error_' + canal] = str(e)[:400]
                log(f'  {canal}: ERROR {e}')
        s['actualizado'] = ahora.isoformat(timespec='seconds')
    if not prueba:
        json.dump(est, open(EST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log(f'Listo. Publicaciones nuevas: {hechos}')


if __name__ == '__main__':
    main()
