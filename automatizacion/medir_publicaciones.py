#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mide cómo van las publicaciones orgánicas de Facebook e Instagram (vistas, alcance, interacciones).
Solo lectura: no publica, no comenta, no cambia nada. Imprime una tabla en el registro de la ejecución."""
import os, sys, json, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publicar as P

TZ = P.TZ


def hora(t):
    try:
        d = dt.datetime.strptime(t.replace('+0000', '+00:00'), '%Y-%m-%dT%H:%M:%S%z')
        return d.astimezone(TZ).strftime('%Y-%m-%d %H:%M')
    except Exception:
        return str(t)


def intentar(path, params):
    try:
        return P.graph(path, params, method='GET')
    except Exception as e:
        return {'_error': str(e)[:260]}


def metrica(obj_id, nombre):
    r = intentar(f'{obj_id}/insights', {'metric': nombre})
    if '_error' in r:
        return None, r['_error']
    try:
        v = r['data'][0]['values'][0]['value']
        return v, None
    except Exception:
        return None, 'sin datos'


def emit(**kw):
    print('DATO ' + json.dumps(kw, ensure_ascii=False), flush=True)


def facebook():
    print('== FACEBOOK (hora Colombia)')
    pg = intentar(P.PAGE, {'fields': 'name,followers_count,fan_count'})
    print('   Página:', json.dumps(pg, ensure_ascii=False))
    r = intentar(f'{P.PAGE}/published_posts', {
        'fields': 'id,created_time,message,permalink_url,status_type,shares,'
                  'reactions.summary(true).limit(0),comments.summary(true).limit(0)',
        'limit': 40})
    if '_error' in r:
        print('   ERROR', r['_error']); return
    metricas = ['post_media_view', 'post_impressions_unique', 'post_impressions', 'post_clicks',
                'post_video_views', 'post_video_avg_time_watched']
    for x in r.get('data', []):
        fila = dict(red='facebook', id=x['id'], fecha=hora(x.get('created_time')),
                    tipo=x.get('status_type'), texto=(x.get('message') or '').replace('\n', ' ')[:60],
                    reacciones=(x.get('reactions') or {}).get('summary', {}).get('total_count'),
                    comentarios=(x.get('comments') or {}).get('summary', {}).get('total_count'),
                    compartidos=(x.get('shares') or {}).get('count', 0))
        errores = {}
        for m in metricas:
            v, e = metrica(x['id'], m)
            if v is not None: fila[m] = v
            elif e: errores[m] = e[:90]
        if errores and len(errores) == len(metricas): fila['errores'] = errores
        emit(**fila)


def instagram():
    print('== INSTAGRAM (hora Colombia)')
    cu = intentar(P.IG, {'fields': 'username,followers_count,follows_count,media_count'})
    print('   Cuenta:', json.dumps(cu, ensure_ascii=False))
    r = intentar(f'{P.IG}/media', {
        'fields': 'id,timestamp,caption,media_type,media_product_type,permalink,like_count,comments_count',
        'limit': 40})
    if '_error' in r:
        print('   ERROR', r['_error']); return
    for x in r.get('data', []):
        fila = dict(red='instagram', id=x['id'], fecha=hora(x.get('timestamp')), tipo=x.get('media_product_type'),
                    formato=x.get('media_type'), texto=(x.get('caption') or '').replace('\n', ' ')[:60],
                    me_gusta=x.get('like_count'), comentarios=x.get('comments_count'))
        lista = ['views', 'reach', 'saved', 'shares', 'total_interactions']
        if x.get('media_product_type') == 'REELS':
            lista += ['ig_reels_avg_watch_time', 'ig_reels_video_view_total_time']
        errores = {}
        for m in lista:
            v, e = metrica(x['id'], m)
            if v is not None: fila[m] = v
            elif e: errores[m] = e[:90]
        if errores and len(errores) == len(lista): fila['errores'] = errores
        emit(**fila)


if __name__ == '__main__':
    print('Medición solo lectura —', dt.datetime.now(TZ).strftime('%Y-%m-%d %H:%M'), 'hora Colombia')
    facebook()
    instagram()
