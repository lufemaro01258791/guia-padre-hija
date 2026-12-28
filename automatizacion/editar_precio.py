#!/usr/bin/env python3
"""Cambia el precio viejo ($24.900) por el de lanzamiento ($9.000) en lo que YA está publicado.

Qué hace:
  - Facebook: edita el texto de cada publicación (y el primer comentario de la Página si trae el precio).
  - Instagram: la API de Meta NO permite editar el texto de una publicación. Solo se informa cuáles
    quedaron con el precio viejo. El primer comentario de la Página se reemplaza (comentario nuevo + borrar el viejo).

Modo (primera palabra de contenido/editar-precio.txt):
  listar   -> solo lee y cuenta, no cambia nada
  aplicar  -> hace los cambios
  comentar -> deja un comentario con el precio de lanzamiento en los posts de Instagram que aún muestran
              el precio viejo (no toca Facebook). Una segunda palabra numérica limita cuántos (ej. «comentar 1»).
El resultado queda en contenido/editar-precio-log.txt
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error

GV = os.environ.get('GRAPH_VERSION', 'v26.0')
TOKEN = os.environ.get('META_PAGE_TOKEN', '')
PAGE = os.environ.get('FB_PAGE_ID', '')
IG = os.environ.get('IG_USER_ID', '')
HOST = 'https://graph.facebook.com'
VIEJO = '24.900'

LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


def http(method, url, data=None):
    body = urllib.parse.urlencode(data).encode() if (data is not None and method == 'POST') else None
    req = urllib.request.Request(url, data=body, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            txt = r.read().decode()
    except urllib.error.HTTPError as e:
        txt = e.read().decode()
        raise RuntimeError(f'HTTP {e.code}: {txt[:300]}')
    return json.loads(txt) if txt else {}


def graph(path, data=None, method='POST'):
    d = dict(data or {})
    d['access_token'] = TOKEN
    url = f'{HOST}/{GV}/{path}'
    if method in ('GET', 'DELETE'):
        return http(method, url + '?' + urllib.parse.urlencode(d))
    return http('POST', url, d)


MAPA = None


def mapa_fotos():
    """id de foto -> (id de la publicación, texto). 'name' de la foto ya no se puede leer ni editar; se usa la publicación."""
    global MAPA
    if MAPA is None:
        MAPA = {}
        params = dict(fields='id,message,attachments{target{id},subattachments{target{id}}}', limit='50')
        for _ in range(8):
            r = graph(f'{PAGE}/posts', params, method='GET')
            for p in r.get('data', []):
                for a in (p.get('attachments') or {}).get('data', []):
                    t = (a.get('target') or {}).get('id')
                    if t:
                        MAPA[str(t)] = (p['id'], p.get('message') or '')
            after = ((r.get('paging') or {}).get('cursors') or {}).get('after')
            if not (r.get('paging') or {}).get('next') or not after:
                break
            params['after'] = after
        log(f'Publicaciones de foto encontradas en la Página: {len(MAPA)}')
    return MAPA


COMENTARIO_IG = 'Precio de lanzamiento: $9.000 COP (antes $24.900). Garantía de 7 días. Venta solo en Colombia por ahora.'


def comentar_instagram(estado, limite):
    hechos = ya = fallos = 0
    for pid, v in estado.items():
        ig = v.get('instagram')
        if not ig:
            continue
        try:
            cap = graph(str(ig), dict(fields='caption'), method='GET').get('caption') or ''
            if VIEJO not in cap:
                continue
            cs = graph(f'{ig}/comments', dict(fields='id,text,username', limit='50'), method='GET').get('data', [])
            if any('9.000' in (c.get('text') or '') and 'lanzamiento' in (c.get('text') or '').lower() for c in cs):
                ya += 1
                log(f'[{pid}] IG ya tiene el comentario del precio nuevo')
                continue
            if limite and hechos >= limite:
                continue
            n = graph(f'{ig}/comments', dict(message=COMENTARIO_IG)).get('id')
            time.sleep(1.5)
            cs2 = graph(f'{ig}/comments', dict(fields='id,text', limit='50'), method='GET').get('data', [])
            if n and any(c.get('id') == n for c in cs2):
                hechos += 1
                log(f'[{pid}] IG comentario publicado y verificado (id {n})')
            else:
                fallos += 1
                log(f'[{pid}] IG: la API dio un id ({n}) pero no aparece en los comentarios')
        except RuntimeError as e:
            fallos += 1
            log(f'[{pid}] IG no se pudo comentar: {str(e)[:220]}')
        time.sleep(2)
    log('RESUMEN ' + json.dumps(dict(ig_comentados=hechos, ig_ya_tenian=ya, ig_fallos=fallos)))


def nuevo(t):
    t = t.replace('$24.900 COP · pago único', '$9.000 COP · precio de lanzamiento · pago único')
    t = t.replace('$24.900 COP, pago único', '$9.000 COP (precio de lanzamiento), pago único')
    return t


def main():
    palabras = open('contenido/editar-precio.txt').read().split() or ['listar']
    modo = palabras[0]
    limite = int(palabras[1]) if len(palabras) > 1 and palabras[1].isdigit() else 0
    log(f'Modo: {modo}' + (f' (máximo {limite})' if limite else ''))
    if not (TOKEN and PAGE and IG):
        log('Faltan los secretos de Meta. No se hace nada.')
        return
    estado = json.load(open('contenido/estado.json'))
    if modo == 'comentar':
        comentar_instagram(estado, limite)
        with open('contenido/editar-precio-log.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(LOG) + '\n')
        return
    aplicar = modo == 'aplicar'
    resumen = dict(fb_con_precio=0, fb_editados=0, fb_fallos=0, fbc_editados=0, ig_con_precio=0,
                   igc_cambiados=0, igc_fallos=0)

    for pid, v in estado.items():
        fb = v.get('facebook')
        ig = v.get('instagram')
        # ---------------- Facebook: texto de la publicación
        if fb:
            try:
                es_foto = '_' not in str(fb)
                if es_foto:
                    info = mapa_fotos().get(str(fb))
                    if not info:
                        log(f'[{pid}] FB: no encuentro la publicación de esa foto en la Página')
                        continue
                    post_id, texto = info
                else:
                    r = graph(str(fb), dict(fields='message'), method='GET')
                    texto = r.get('message') or ''
                    post_id = str(fb)
                if VIEJO in texto:
                    resumen['fb_con_precio'] += 1
                    nt = nuevo(texto)
                    if VIEJO in nt:
                        log(f'[{pid}] FB: queda precio viejo en un formato que no conozco; no se toca')
                    elif aplicar:
                        ok = False
                        errores = []
                        if post_id:
                            try:
                                graph(post_id, dict(message=nt))
                                ok = True
                            except RuntimeError as e:
                                errores.append('post: ' + str(e)[:160])
                        if ok:
                            # verificar
                            chk = graph(post_id, dict(fields='message'), method='GET').get('message', '')
                            if VIEJO not in chk and '9.000' in chk:
                                resumen['fb_editados'] += 1
                                log(f'[{pid}] FB editado y verificado')
                            else:
                                resumen['fb_fallos'] += 1
                                log(f'[{pid}] FB: la API dijo OK pero el texto sigue igual')
                        else:
                            resumen['fb_fallos'] += 1
                            log(f'[{pid}] FB no se pudo editar: ' + ' | '.join(errores))
                    else:
                        log(f'[{pid}] FB tiene el precio viejo (se editaría)')
                # comentarios de la Página en esa publicación
                obj = post_id
                try:
                    cs = graph(f'{obj}/comments', dict(fields='id,message,from', limit='50'), method='GET').get('data', [])
                except RuntimeError:
                    cs = []
                for c in cs:
                    m = c.get('message') or ''
                    if VIEJO in m and str((c.get('from') or {}).get('id')) == str(PAGE):
                        if aplicar:
                            try:
                                graph(c['id'], dict(message=nuevo(m)))
                                resumen['fbc_editados'] += 1
                                log(f'[{pid}] FB comentario editado')
                            except RuntimeError as e:
                                log(f'[{pid}] FB comentario no se pudo editar: {str(e)[:160]}')
                        else:
                            log(f'[{pid}] FB comentario con precio viejo (se editaría)')
            except RuntimeError as e:
                resumen['fb_fallos'] += 1
                log(f'[{pid}] FB error al leer: {str(e)[:200]}')
            time.sleep(0.7)

        # ---------------- Instagram
        if ig:
            try:
                cap = graph(str(ig), dict(fields='caption'), method='GET').get('caption') or ''
                if VIEJO in cap:
                    resumen['ig_con_precio'] += 1
                    log(f'[{pid}] IG: el texto tiene el precio viejo y Meta no deja editarlo por API (id {ig})')
                cs = graph(f'{ig}/comments', dict(fields='id,text,username', limit='50'), method='GET').get('data', [])
                for c in cs:
                    t = c.get('text') or ''
                    if VIEJO in t:
                        if aplicar:
                            try:
                                n = graph(f'{ig}/comments', dict(message=nuevo(t))).get('id')
                                if n:
                                    graph(c['id'], method='DELETE')
                                    resumen['igc_cambiados'] += 1
                                    log(f'[{pid}] IG comentario reemplazado')
                            except RuntimeError as e:
                                resumen['igc_fallos'] += 1
                                log(f'[{pid}] IG comentario no se pudo reemplazar: {str(e)[:160]}')
                        else:
                            log(f'[{pid}] IG comentario con precio viejo (se reemplazaría)')
            except RuntimeError as e:
                log(f'[{pid}] IG error al leer: {str(e)[:200]}')
            time.sleep(0.7)

    log('RESUMEN ' + json.dumps(resumen, ensure_ascii=False))
    with open('contenido/editar-precio-log.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(LOG) + '\n')


if __name__ == '__main__':
    main()
