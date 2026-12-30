#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aprende de los resultados (solo lectura sobre Meta; no publica ni comenta nada).

1. Toma cada pieza ya publicada en Facebook o Instagram (contenido/estado.json + contenido/calendario.json).
2. Trae sus cifras (alcance, reacciones, comentarios, compartidos, guardados) y las guarda en contenido/resultados/AAAA-MM-DD.json.
3. Suma lo de TikTok si existe contenido/resultados/tiktok.json (lo escribe la sesión de Claude leyendo Buffer).
4. Arma contenido/resultados/informe.md: ranking por molde, tema y objetivo, y qué repetir, cambiar o esperar.

Uso:  python3 automatizacion/aprender.py            (necesita META_PAGE_TOKEN, FB_PAGE_ID e IG_USER_ID; los pone el Action)
      python3 automatizacion/aprender.py --solo-informe   (no llama a Meta: rehace el informe con el último JSON guardado)
"""
import datetime as dt
import json
import os
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RES = RAIZ / 'contenido' / 'resultados'
MIN_ALCANCE = 300          # menos que esto no se concluye nada
MIN_HORAS = 48             # una pieza se compara cuando tenga 48 h
DIAS_ATRAS = 30
sys.path.insert(0, str(Path(__file__).resolve().parent))


def intentar(P, path, params):
    try:
        return P.graph(path, params, method='GET')
    except Exception as e:                                   # noqa: BLE001
        return {'_error': str(e)[:200]}


def insight(P, obj, nombres):
    """Primer valor que Meta entregue de la lista de métricas."""
    for m in nombres:
        r = intentar(P, f'{obj}/insights', {'metric': m})
        try:
            return r['data'][0]['values'][0]['value']
        except Exception:                                    # noqa: BLE001
            continue
    return None


def traer(piezas, estado):
    import publicar as P
    filas = []
    for p in piezas:
        s = estado.get(p['id'], {})
        base = dict(id=p['id'], fecha=p['fecha'], hora=p['hora'], formato=p['formato'], campana=p.get('campana') or 'guia',
                    molde=p.get('molde'), tema=p.get('tema_ref'), objetivo=p.get('objetivo'))
        if s.get('facebook'):
            o = s['facebook']
            r = intentar(P, o, {'fields': 'reactions.summary(true).limit(0),comments.summary(true).limit(0),shares'})
            if '_error' not in r:
                filas.append(dict(base, red='facebook',
                                  alcance=insight(P, o, ['post_impressions_unique', 'post_media_view']),
                                  reacciones=(r.get('reactions') or {}).get('summary', {}).get('total_count', 0),
                                  comentarios=(r.get('comments') or {}).get('summary', {}).get('total_count', 0),
                                  compartidos=(r.get('shares') or {}).get('count', 0), guardados=0))
        if s.get('instagram'):
            o = s['instagram']
            r = intentar(P, o, {'fields': 'like_count,comments_count'})
            if '_error' not in r:
                filas.append(dict(base, red='instagram',
                                  alcance=insight(P, o, ['reach', 'views']),
                                  reacciones=r.get('like_count', 0), comentarios=r.get('comments_count', 0),
                                  compartidos=insight(P, o, ['shares']) or 0, guardados=insight(P, o, ['saved']) or 0))
    return filas


def tasa(f):
    a = f.get('alcance') or 0
    inter = (f.get('reacciones') or 0) + (f.get('comentarios') or 0) * 3 + (f.get('compartidos') or 0) * 5 + (f.get('guardados') or 0) * 4
    return round(100.0 * inter / a, 2) if a else None


def por_mil(f, k):
    a = f.get('alcance') or 0
    return round(1000.0 * (f.get(k) or 0) / a, 1) if a else None


def maduras(filas, ahora):
    ok = []
    for f in filas:
        try:
            t = dt.datetime.fromisoformat(f"{f['fecha']}T{f['hora']}:00")
        except Exception:                                    # noqa: BLE001
            continue
        horas = (ahora - t).total_seconds() / 3600
        f['horas'] = round(horas)
        f['tasa'] = tasa(f)
        if horas >= MIN_HORAS and (f.get('alcance') or 0) >= MIN_ALCANCE:
            ok.append(f)
    return ok


def grupo(filas, clave):
    g = {}
    for f in filas:
        g.setdefault(f.get(clave) or 'sin dato', []).append(f)
    return g


def informe(filas, ahora):
    ref = [f for f in filas if f.get('campana') == 'referencias']
    mad = maduras(list(filas), ahora)
    mad_ref = [f for f in mad if f.get('campana') == 'referencias']
    L = [f'# Informe de resultados ({ahora.strftime("%Y-%m-%d %H:%M")} hora Colombia)', '',
         'Lo escribe `automatizacion/aprender.py`. Una pieza cuenta cuando tiene 48 horas y 300 de alcance; antes no se concluye nada.',
         'La tasa suma reacciones x1, comentarios x3, guardados x4 y compartidos x5, dividido por el alcance (en %).', '']
    L.append(f'Piezas medidas: {len(filas)} filas (referencias: {len(ref)}). Con datos suficientes: {len(mad)} (referencias: {len(mad_ref)}).')
    L.append('')
    if not mad_ref:
        L += ['## Referencias', '', 'Todavía ninguna pieza de referencias tiene 48 horas y 300 de alcance. No se cambia nada: se espera.', '']
    else:
        mediana = statistics.median([f['tasa'] for f in mad_ref if f['tasa'] is not None] or [0])
        L += ['## Referencias: por pieza', '', '| Pieza | Red | Molde | Tema | Objetivo | Alcance | Tasa % | Coment. por mil | Compart. por mil | Guard. por mil |', '|---|---|---|---|---|---|---|---|---|---|']
        for f in sorted(mad_ref, key=lambda x: -(x['tasa'] or 0)):
            L.append(f"| {f['id']} | {f['red']} | {f.get('molde')} | {f.get('tema')} | {f.get('objetivo')} | {f.get('alcance')} | {f['tasa']} | {por_mil(f, 'comentarios')} | {por_mil(f, 'compartidos')} | {por_mil(f, 'guardados')} |")
        L += ['', f'Mediana de la tasa en referencias: {mediana} %.', '']
        for clave, titulo in (('molde', 'por molde'), ('tema', 'por tema'), ('objetivo', 'por objetivo')):
            L += [f'## Referencias {titulo}', '', '| Grupo | Piezas distintas | Tasa media % | Veredicto |', '|---|---|---|---|']
            for k, v in sorted(grupo(mad_ref, clave).items(), key=lambda kv: -statistics.mean([x['tasa'] or 0 for x in kv[1]])):
                m = statistics.mean([x['tasa'] or 0 for x in v])
                n = len({x['id'] for x in v})
                veredicto = 'repetir con otro ángulo' if mediana and m >= 2 * mediana else ('bajar o cambiar' if mediana and m <= 0.5 * mediana else 'seguir probando')
                if n < 2:
                    veredicto = 'una sola pieza: falta otra para decidir'
                L.append(f'| {k} | {n} | {m:.2f} | {veredicto} |')
            L.append('')
    resto = [f for f in mad if f.get('campana') != 'referencias']
    if resto:
        L += ['## Otras campañas (con datos suficientes)', '', '| Campaña | Piezas | Tasa media % |', '|---|---|---|']
        for k, v in grupo(resto, 'campana').items():
            L.append(f"| {k} | {len(v)} | {statistics.mean([x['tasa'] or 0 for x in v]):.2f} |")
        L.append('')
    L += ['## Reglas que aplica la sesión de Claude al leer esto', '',
          '- Si un molde o tema duplica la mediana en dos piezas: el próximo lote lleva más de eso (otro ángulo, no copia).',
          '- Si queda por debajo de la mitad en dos piezas: se baja o se cambia.',
          '- TikTok se suma en `contenido/resultados/tiktok.json` (vistas, segundos vistos, reacciones, comentarios, compartidos).',
          '- No se declara ganador con una sola pieza.', '']
    return '\n'.join(L)


def tiktok():
    ruta = RES / 'tiktok.json'
    if not ruta.exists():
        return []
    try:
        return json.loads(ruta.read_text(encoding='utf-8')).get('piezas', [])
    except Exception:                                        # noqa: BLE001
        return []


def main():
    import zoneinfo
    tz = zoneinfo.ZoneInfo('America/Bogota')
    ahora = dt.datetime.now(tz).replace(tzinfo=None)
    RES.mkdir(parents=True, exist_ok=True)
    if '--solo-informe' in sys.argv:
        ultimos = sorted(RES.glob('20*.json'))
        filas = json.loads(ultimos[-1].read_text(encoding='utf-8'))['filas'] if ultimos else []
    else:
        cal = json.loads((RAIZ / 'contenido/calendario.json').read_text(encoding='utf-8'))
        est = json.loads((RAIZ / 'contenido/estado.json').read_text(encoding='utf-8'))
        desde = (ahora - dt.timedelta(days=DIAS_ATRAS)).strftime('%Y-%m-%d')
        piezas = [p for p in cal if p['fecha'] >= desde and (est.get(p['id'], {}).get('facebook') or est.get(p['id'], {}).get('instagram'))]
        filas = traer(piezas, est)
        (RES / f'{ahora.strftime("%Y-%m-%d")}.json').write_text(json.dumps({'hecho': ahora.isoformat(timespec='minutes'), 'filas': filas}, ensure_ascii=False, indent=1), encoding='utf-8')
    for viejo in sorted(RES.glob('20*.json'))[:-21]:          # se guardan los últimos 21 días
        viejo.unlink()
    filas = filas + [dict(f, red='tiktok') for f in tiktok()]
    (RES / 'informe.md').write_text(informe(filas, ahora), encoding='utf-8')
    print('Informe listo:', len(filas), 'filas')


if __name__ == '__main__':
    main()
