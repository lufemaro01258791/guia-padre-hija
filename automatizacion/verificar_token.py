#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprueba que el token de Meta (META_PAGE_TOKEN) sigue sirviendo, sin mostrarlo nunca.

Revisa:
  - que Meta lo acepta y a qué Página y cuenta de Instagram da acceso;
  - cuándo vence (si Meta lo dice) y qué permisos tiene;
  - que estén los permisos para publicar y para responder comentarios.
Sale con error (la ejecución se ve en rojo y GitHub avisa por correo) si el token no sirve,
si le faltan permisos de publicar o si vence en menos de 7 días.

Uso: python automatizacion/verificar_token.py
"""
import os, sys, time, datetime as dt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publicar as P

DIAS_AVISO = 7
PERMISOS_PUBLICAR = {
    'pages_manage_posts': 'publicar en Facebook',
    'instagram_content_publish': 'publicar en Instagram',
}
PERMISOS_COMENTARIOS = {
    'pages_read_user_engagement': 'leer comentarios de Facebook',
    'pages_manage_engagement': 'responder comentarios de Facebook',
    'instagram_manage_comments': 'leer y responder comentarios de Instagram',
}


def main():
    if not (P.TOKEN and P.PAGE and P.IG):
        print('FALLA: faltan los secretos META_PAGE_TOKEN, FB_PAGE_ID o IG_USER_ID en GitHub.')
        sys.exit(1)
    fallas, avisos = [], []

    try:
        pag = P.graph(P.PAGE, dict(fields='name,id'), method='GET')
        print(f'OK  Facebook: el token entra a la Página «{pag.get("name")}» ({pag.get("id")}).')
    except Exception as e:
        fallas.append(f'Facebook: {str(e)[:300]}')
    try:
        ig = P.graph(P.IG, dict(fields='username,id'), method='GET')
        print(f'OK  Instagram: el token entra a la cuenta @{ig.get("username")} ({ig.get("id")}).')
    except Exception as e:
        fallas.append(f'Instagram: {str(e)[:300]}')

    # Vencimiento y permisos, si Meta deja consultarlos con este mismo token.
    info = None
    try:
        r = P.http('GET', f'{P.GRAPH_HOST}/{P.GV}/debug_token?' +
                   P.urllib.parse.urlencode(dict(input_token=P.TOKEN, access_token=P.TOKEN)))
        info = r.get('data') or {}
    except Exception as e:
        print('INFO  Meta no deja ver el vencimiento con este token:', str(e)[:160])
    if info:
        if info.get('is_valid') is False:
            fallas.append('Meta dice que el token ya no es válido.')
        exp = info.get('expires_at', 0)
        if not exp:
            print('OK  Vencimiento: este token no vence.')
        else:
            dias = (exp - time.time()) / 86400
            fecha = dt.datetime.fromtimestamp(exp, P.TZ).strftime('%d/%m/%Y')
            if dias < DIAS_AVISO:
                fallas.append(f'El token vence el {fecha} (en {dias:.1f} días). Hay que renovarlo.')
            else:
                print(f'OK  Vencimiento: vence el {fecha} (faltan {dias:.0f} días).')
        acceso = info.get('data_access_expires_at', 0)
        if acceso:
            dias = (acceso - time.time()) / 86400
            fecha = dt.datetime.fromtimestamp(acceso, P.TZ).strftime('%d/%m/%Y')
            print(f'INFO  Acceso a datos de la app hasta el {fecha} (faltan {dias:.0f} días).')
        scopes = set(info.get('scopes') or [])
        if scopes:
            for k, v in PERMISOS_PUBLICAR.items():
                if k in scopes:
                    print(f'OK  Permiso para {v}.')
                else:
                    fallas.append(f'Falta el permiso {k} ({v}).')
            for k, v in PERMISOS_COMENTARIOS.items():
                if k in scopes:
                    print(f'OK  Permiso para {v}.')
                else:
                    avisos.append(f'Falta el permiso {k} ({v}).')

    for a in avisos:
        print('AVISO', a)
    if fallas:
        for f in fallas:
            print('FALLA', f)
        sys.exit(1)
    print('Todo en orden: el token sirve para publicar.')


if __name__ == '__main__':
    main()
