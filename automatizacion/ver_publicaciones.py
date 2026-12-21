#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muestra lo último que hay publicado (y programado) en la Página de Facebook y en Instagram. No publica nada."""
import os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publicar as P

def hora(t):
    if not t: return '?'
    try:
        if isinstance(t, (int, float)): d = dt.datetime.fromtimestamp(t, dt.timezone.utc)
        else: d = dt.datetime.strptime(t.replace('+0000', '+00:00'), '%Y-%m-%dT%H:%M:%S%z')
        return d.astimezone(P.TZ).strftime('%d/%m %H:%M')
    except Exception:
        return str(t)

def uno(titulo, path, campos, clave_hora):
    print('==', titulo)
    try:
        r = P.graph(path, dict(fields=campos, limit=8), method='GET')
        datos = r.get('data', [])
        if not datos: print('   (nada)')
        for x in datos:
            txt = (x.get('message') or x.get('caption') or '').replace('\n', ' ')[:70]
            print(f'   {hora(x.get(clave_hora))}  {x.get("id")}  {txt}')
    except Exception as e:
        print('   ERROR', str(e)[:200])

uno('Facebook: publicadas (hora Colombia)', f'{P.PAGE}/published_posts', 'id,created_time,message', 'created_time')
uno('Facebook: programadas dentro de Facebook', f'{P.PAGE}/scheduled_posts', 'id,scheduled_publish_time,message', 'scheduled_publish_time')
uno('Instagram: últimas publicaciones', f'{P.IG}/media', 'id,timestamp,caption,media_type', 'timestamp')
