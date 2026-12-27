#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma tienda/index.html a partir de tienda/productos.json y tienda/plantilla.html.

Uso:
  python3 tienda/construir.py                 # reconstruye la tienda
  python3 tienda/construir.py --foco kit      # cambia el producto destacado y reconstruye
"""
import html
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RUTA_JSON = os.path.join(AQUI, 'productos.json')
RUTA_PLANTILLA = os.path.join(AQUI, 'plantilla.html')
RUTA_SALIDA = os.path.join(AQUI, 'index.html')
RUTA_FOCO = os.path.join(AQUI, '..', 'contenido', 'foco.json')
BASE_PUBLICA = 'https://lufemaro01258791.github.io/guia-padre-hija/tienda/'


def precio_cop(n):
    return '$' + f'{int(n):,}'.replace(',', '.')


def esc(s):
    return html.escape(str(s), quote=True)


def validar(datos):
    ids = [p['id'] for p in datos['productos']]
    if len(ids) != len(set(ids)):
        sys.exit('Error: hay ids repetidos en productos.json')
    for p in datos['productos']:
        if not re.fullmatch(r'[a-z0-9_-]{1,30}', p['id']):
            sys.exit(f"Error: id no válido: {p['id']!r} (solo minúsculas, números, guion y guion bajo)")
        if p['estado'] not in ('activo', 'pronto'):
            sys.exit(f"Error: estado no válido en {p['id']}: {p['estado']!r}")
        if p['estado'] == 'activo':
            for campo in ('nombre', 'gancho', 'descripcion', 'precio', 'url', 'comprar', 'campana'):
                if campo not in p:
                    sys.exit(f"Error: a {p['id']} le falta el campo {campo}")
            if not isinstance(p['precio'], int) or p['precio'] <= 0:
                sys.exit(f"Error: precio no válido en {p['id']}")
            if not p['url'].endswith('/'):
                sys.exit(f"Error: la url de {p['id']} debe terminar en /")
        img = p.get('imagen')
        if img and not os.path.exists(os.path.join(AQUI, img)):
            sys.exit(f"Error: no existe la imagen {img} de {p['id']}")
    activos = [p['id'] for p in datos['productos'] if p['estado'] == 'activo']
    if datos['foco'] not in activos:
        sys.exit(f"Error: el foco {datos['foco']!r} debe ser un producto activo ({', '.join(activos)})")


def tarjeta(p, foco):
    activo = p['estado'] == 'activo'
    clases = 'prod' + ('' if activo else ' pronto') + (' destacado' if p['id'] == foco else '')
    if p.get('imagen'):
        dims = f' width="{int(p.get("ancho", 640))}" height="{int(p.get("alto", 906))}"'
        portada = f'<img src="{esc(p["imagen"])}"{dims} alt="{esc(p.get("alt", p["nombre"]))}" loading="lazy">'
    else:
        portada = f'<div class="ph">{esc(p["nombre"])}</div>'
    if activo:
        img = f'<a class="img" data-ir="ver" href="{esc(p["url"])}" tabindex="-1" aria-hidden="true">{portada}</a>'
    else:
        img = f'<div class="img">{portada}</div>'
    incluye = ''
    if p.get('incluye'):
        incluye = '<ul class="incl">' + ''.join(f'<li>{esc(x)}</li>' for x in p['incluye']) + '</ul>'
    if activo:
        pie = (f'<div class="foot"><div class="precio">{precio_cop(p["precio"])}<small>COP · pago único</small></div>'
               f'<a class="btn" data-ir="ver" href="{esc(p["url"])}">{esc(p.get("boton", "Ver detalles"))}</a></div>'
               f'<a class="directo" data-ir="directo" href="{esc(p["comprar"])}">Ir directo al pago →</a>')
    else:
        pie = '<div class="foot"><div class="precio">Próximamente</div><span class="btn">Muy pronto</span></div>'
    return (f'    <article class="{clases}" data-p="{esc(p["id"])}" data-camp="{esc(p.get("campana", p["id"]))}">\n'
            f'      <span class="badge">Destacado</span>\n'
            f'      {img}\n'
            f'      <div class="body">\n'
            f'        <p class="tag">{esc(p.get("etiqueta", ""))}</p>\n'
            f'        <h3>{esc(p["nombre"])}</h3>\n'
            f'        <p class="hook">{esc(p["gancho"])}</p>\n'
            f'        <p class="desc">{esc(p["descripcion"])}</p>\n'
            f'        {incluye}\n'
            f'        {pie}\n'
            f'      </div>\n'
            f'    </article>')


def main():
    args = sys.argv[1:]
    with open(RUTA_JSON, encoding='utf-8') as f:
        datos = json.load(f)
    if '--foco' in args:
        i = args.index('--foco')
        if i + 1 >= len(args):
            sys.exit('Falta el id después de --foco')
        datos['foco'] = args[i + 1]
    validar(datos)
    if '--foco' in args:
        with open(RUTA_JSON, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
            f.write('\n')

    foco = datos['foco']
    ventanas = []
    if os.path.exists(RUTA_FOCO):
        with open(RUTA_FOCO, encoding='utf-8') as f:
            ventanas = [[v['producto'], v['desde'], v['hasta']] for v in json.load(f).get('ventanas', [])]
        activos_ids = {p['id'] for p in datos['productos'] if p['estado'] == 'activo'}
        for v in ventanas:
            if v[0] not in activos_ids:
                sys.exit(f"Error: la ventana de foco usa {v[0]!r}, que no es un producto activo")
    orden = sorted(datos['productos'], key=lambda p: (p['id'] != foco, p['estado'] != 'activo'))
    tarjetas = '\n\n'.join(tarjeta(p, foco) for p in orden)
    opciones = '\n'.join(
        f'            <option value="{esc(p["id"])}" data-url="{esc(p["url"])}">{esc(p["nombre"])}</option>'
        for p in datos['productos'] if p['estado'] == 'activo')
    principal = next(p for p in datos['productos'] if p['id'] == foco)
    og = BASE_PUBLICA + principal['imagen'] if principal.get('imagen') else BASE_PUBLICA + 'img/postres.jpg'

    # Portadas del inicio: las tres primeras de productos activos (la destacada va al frente).
    portadas = '\n'.join(
        f'        <img src="{esc(p["imagen"])}" width="{int(p.get("ancho", 640))}" height="{int(p.get("alto", 906))}" alt="" decoding="async">'
        for p in [x for x in orden if x['estado'] == 'activo' and x.get('imagen')][:3])

    with open(RUTA_PLANTILLA, encoding='utf-8') as f:
        t = f.read()
    t = (t.replace('{{TARJETAS}}', tarjetas)
          .replace('{{PORTADAS}}', portadas)
          .replace('{{OPCIONES}}', opciones)
          .replace('{{FOCO}}', esc(foco))
          .replace('{{VENTANAS}}', esc(json.dumps(ventanas, separators=(',', ':'))))
          .replace('{{WHATSAPP}}', esc(datos['whatsapp']))
          .replace('{{OG_IMAGE}}', esc(og)))
    sobran = re.findall(r'\{\{[A-Z_]+\}\}', t)
    if sobran:
        sys.exit(f'Error: quedaron marcas sin reemplazar: {sobran}')
    with open(RUTA_SALIDA, 'w', encoding='utf-8') as f:
        f.write(t)
    activos = sum(1 for p in datos['productos'] if p['estado'] == 'activo')
    print(f'Tienda armada: {len(datos["productos"])} productos ({activos} activos), destacado: {foco}')


if __name__ == '__main__':
    main()
