#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Piezas de «referencias» para Esencia de Hoy: frases con una sola idea sobre una escena dibujada con código.
Lee contenido/referencias/piezas.json y, por cada pieza, deja en <salida>/<ID>/:
  post.jpg  1080x1350 (Facebook e Instagram, la parte central de la historia)
  story.jpg 1080x1920 (historia, WhatsApp, anuncio vertical)
  cover.jpg (igual que story.jpg)
  reel.mp4  1080x1920 con aparición de las líneas y sonido original (TikTok; también sirve de reel)
Uso: python3 build_referencias.py <carpeta_salida> [ID ...]
Todo es original: escenas en SVG propio, fuentes con licencia abierta, sonido sintetizado (sin música de terceros)."""
import json
import os
import sys
import tempfile

from PIL import Image
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(RAIZ, 'anuncios', 'citas-sonido'))
import escenas                      # noqa: E402
import escenas_lote2                # noqa: E402
import escenas_lote3                # noqa: E402
import escenas_lote3b               # noqa: E402
import escenas_lote4                # noqa: E402
escenas.ESCENAS.update(escenas_lote2.ESCENAS_NUEVAS)
escenas.ESCENAS.update(escenas_lote3.ESCENAS_NUEVAS)
escenas.ESCENAS.update(escenas_lote3b.ESCENAS_NUEVAS3B)
escenas.ESCENAS.update(escenas_lote4.ESCENAS_NUEVAS4)
import audio_citas                  # noqa: E402
import build_citas as BC            # noqa: E402  (reutiliza la composición de video con capas)

W, H = 1080, 1920
FUENTES = os.path.join(AQUI, 'fuentes')
FUENTES2 = os.path.join(RAIZ, 'anuncios', 'estilo-citas')
PIEZAS = os.path.join(RAIZ, 'contenido', 'referencias', 'piezas.json')


def css_base():
    a, b = f'file://{FUENTES}', f'file://{FUENTES2}'
    return f"""
@font-face{{font-family:Playfair;font-weight:400;src:url({a}/playfair-display-latin-400-normal.woff2)}}
@font-face{{font-family:Playfair;font-weight:700;src:url({a}/playfair-display-latin-700-normal.woff2)}}
@font-face{{font-family:Playfair;font-style:italic;font-weight:400;src:url({a}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Playfair;font-style:italic;font-weight:700;src:url({a}/playfair-display-latin-700-italic.woff2)}}
@font-face{{font-family:Montserrat;font-weight:700;src:url({a}/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:800;src:url({a}/montserrat-latin-800-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({b}/caveat-latin-700-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:300;src:url({b}/poppins-latin-300-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000;-webkit-font-smoothing:antialiased}}
body{{position:relative}}
.escena{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
.solo,.solo body{{background:transparent!important}}
.solo .escena{{display:none}}
.l{{visibility:hidden}}
.txt{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
.bloque{{position:absolute;display:flex;flex-direction:column}}
.firma{{position:absolute;left:0;right:0;text-align:center;font-family:Poppins,sans-serif;font-weight:300;font-size:30px;letter-spacing:7px;text-transform:uppercase}}
"""


# Cada plantilla: CSS propio + dónde va la firma.
PLANTILLAS = {
    'legado': """
.bloque{left:80px;right:80px;top:380px;align-items:center;text-align:center;gap:4px}
.ln{font-family:Playfair,serif;font-weight:700;font-size:68px;line-height:1.2;color:#4a2b10;text-shadow:0 2px 0 rgba(255,244,210,.4)}
.ln em{font-style:italic;color:#b3261e}
.firma{top:1584px;color:#4a2b10}
.firma span{background:rgba(255,243,205,.82);padding:9px 26px 9px 33px;border-radius:40px}""",
    'manuscrita': """
.bloque{left:80px;right:80px;top:370px;align-items:center;text-align:center;gap:0}
.ln{font-family:Caveat,cursive;font-weight:700;font-size:96px;line-height:1.08;color:#fff;text-shadow:0 4px 22px rgba(0,0,0,.55)}
.ln b{font-weight:700;color:#ffd27a}
.firma{top:1590px;color:#f6e8c8}""",
    'cita_fina': """
.bloque{left:90px;right:90px;top:360px;align-items:center;text-align:center;gap:2px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:72px;line-height:1.24;color:#f3f6fb;text-shadow:0 3px 18px rgba(0,0,0,.5)}
.ln b{font-weight:700}
.ln em{font-style:italic;color:#ffe8a8}
.firma{top:1566px;font-family:Montserrat,sans-serif;font-weight:700;font-size:24px;letter-spacing:9px;color:#aebbc8}""",
    'impacto': """
.bloque{left:80px;right:80px;top:1118px;align-items:center;text-align:center;gap:0}
.ln{font-family:Montserrat,sans-serif;font-weight:800;font-size:58px;line-height:1.2;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.7)}
.ln mark{background:none;color:#ffcf5a}
.firma{top:1588px;color:#d9c49a}""",
    'tiza': """
.bloque{left:90px;right:90px;top:430px;align-items:center;text-align:center;gap:0;filter:url(#tiza)}
.ln{font-family:Caveat,cursive;font-weight:700;font-size:104px;line-height:1.1;color:#f6f1e4}
.ln u{text-decoration:none;border-bottom:8px solid #f6f1e4;padding-bottom:0;display:inline-block;line-height:.95}
.firma{top:1540px;text-align:right;right:110px;left:auto;font-family:Caveat,cursive;font-weight:700;font-size:58px;letter-spacing:1px;text-transform:none;color:#e6dcc6}""",
    'resaltador': """
.bloque{left:120px;right:100px;top:680px;align-items:flex-start;text-align:left;gap:2px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:70px;line-height:1.46;color:#2b2622}
.ln mark{background:linear-gradient(transparent 8%,#ffe34d 8%,#ffe34d 92%,transparent 92%);padding:0 12px;margin:0 -12px;color:inherit}
.firma{top:1290px;text-align:right;right:110px;left:auto;font-family:Playfair,serif;font-style:italic;font-weight:400;font-size:40px;letter-spacing:8px;text-transform:none;color:#4a423a}""",
    'calido_grande': """
.bloque{left:80px;right:80px;top:380px;align-items:center;text-align:center;gap:4px}
.ln{font-family:Playfair,serif;font-weight:700;font-size:66px;line-height:1.22;color:#fff6e6;text-shadow:0 3px 22px rgba(0,0,0,.45)}
.ln em{font-style:italic;color:#ffc866}
.firma{top:1572px;color:#f6dcb4}""",
    'pared_grande': """
.bloque{left:100px;right:90px;top:395px;align-items:flex-start;text-align:left;gap:0}
.ln{font-family:Montserrat,sans-serif;font-weight:800;font-size:60px;line-height:1.2;color:#4a1d10;text-shadow:0 1px 0 rgba(255,236,196,.55)}
.ln em{font-style:normal;color:#a3300f}
.firma{top:850px;left:100px;right:auto;text-align:left;font-family:Poppins,sans-serif;font-weight:300;font-size:34px;letter-spacing:2px;text-transform:none;color:#6b3a22}""",
    'marco_acuarela': """
.bloque{left:190px;right:190px;top:0;height:1920px;justify-content:center;align-items:center;text-align:center;gap:0;padding-bottom:30px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:60px;line-height:1.3;color:#1f1517}
.ln:first-child{font-size:48px;color:#4a3a3a;margin-bottom:30px}
.ln em{font-style:italic;color:#8c2f3a}
.firma{top:1452px;font-family:Poppins,sans-serif;font-weight:300;font-size:28px;letter-spacing:7px;color:#6b5646}""",
    'manuscrita_baja': """
.escena::after{content:'';position:absolute;left:0;top:285px;width:1080px;height:1350px;background:linear-gradient(rgba(0,0,0,0) 42%,rgba(8,4,2,.78) 100%)}
.bloque{left:80px;right:80px;top:1180px;align-items:flex-start;text-align:left;gap:0}
.ln{font-family:Caveat,cursive;font-weight:700;font-size:92px;line-height:1.02;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.65)}
.ln b{font-weight:700;color:#ffd23f}
.firma{top:1566px;left:auto;right:80px;text-align:right;font-family:Caveat,cursive;font-weight:700;font-size:44px;letter-spacing:1px;text-transform:none;color:#e7d6b4}""",
    'deseo_blanco': """
.bloque{left:70px;right:70px;top:430px;align-items:center;text-align:center;gap:6px}
.ln{font-family:Montserrat,sans-serif;font-weight:800;font-size:58px;line-height:1.22;color:#141414}
.ln i{font-style:normal;color:#17639a}
.firma{top:1640px;color:#4b5b66}""",
    'bicolor': """
.bloque{left:150px;right:110px;top:560px;align-items:flex-start;text-align:left;gap:0}
.ln{font-family:Caveat,cursive;font-weight:700;font-size:104px;line-height:1.04;color:#15120e}
.ln b{font-weight:700;color:#e8336d}
.ln svg{display:inline-block;vertical-align:-4px;margin-left:10px}
.firma{top:1500px;left:auto;right:150px;text-align:right;font-family:Caveat,cursive;font-weight:700;font-size:50px;letter-spacing:1px;text-transform:none;color:#8f8f8a}""",
    'banca': """
.bloque{left:80px;right:80px;top:350px;align-items:center;text-align:center;gap:2px}
.ln{font-family:Playfair,serif;font-weight:700;font-size:62px;line-height:1.22;color:#2a1c14}
.ln em{font-weight:400;font-style:italic;font-size:56px;color:#6b4e3d}
.firma{top:1648px;font-family:Montserrat,sans-serif;font-weight:700;font-size:26px;letter-spacing:8px;color:#5a4636;text-shadow:0 2px 10px rgba(247,240,223,.9)}""",
    'manuscrita_cielo': """
.bloque{left:150px;right:80px;top:470px;align-items:flex-start;text-align:left;gap:0}
.ln{font-family:Caveat,cursive;font-weight:700;font-size:100px;line-height:1.04;color:#14100a;text-shadow:0 0 14px rgba(255,248,220,.35)}
.ln:nth-child(2){padding-left:60px}.ln:nth-child(3){padding-left:130px}
.firma{top:1660px;left:auto;right:70px;text-align:right;font-family:Caveat,cursive;font-weight:700;font-size:48px;letter-spacing:1px;text-transform:none;color:#f4e6c4;text-shadow:0 2px 12px rgba(0,0,0,.7)}""",
    'bloque_negro': """
.bloque{left:90px;right:90px;top:330px;align-items:flex-start;text-align:left;gap:2px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:64px;line-height:1.22;color:#fff}
.firma{top:742px;left:auto;right:90px;text-align:right;font-family:Playfair,serif;font-style:italic;font-weight:400;font-size:44px;letter-spacing:2px;text-transform:none;color:#fff}""",
    'noche_serif': """
.bloque{left:80px;right:80px;top:400px;align-items:center;text-align:center;gap:6px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:64px;line-height:1.24;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.ln:first-child{font-size:50px;color:#d8d4cc;margin-bottom:14px}
.ln em{font-style:italic;color:#ffd98a}
.firma{top:1330px;left:auto;right:90px;text-align:right;font-family:Poppins,sans-serif;font-weight:300;font-size:26px;letter-spacing:6px;color:#9d9488}""",
    'panel': """
.bloque{left:170px;right:170px;top:0;height:1920px;justify-content:center;align-items:center;text-align:center;gap:0;padding-top:10px}
.ln{font-family:Poppins,sans-serif;font-weight:300;font-size:62px;line-height:1.28;color:#2f2828}
.comilla{display:block;font-family:Playfair,serif;font-weight:700;font-size:210px;line-height:.8;height:120px;color:#c9825f}
.firma{top:1560px;font-family:Poppins,sans-serif;font-weight:300;font-size:26px;letter-spacing:6px;color:#8b8480}""",
    'boceto': """
.bloque{left:200px;right:200px;top:0;height:1920px;justify-content:center;align-items:center;text-align:center;gap:0;padding-top:30px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:64px;line-height:1.3;color:#2d2a26}
.ln em{font-style:italic;font-weight:700;color:#8a4a2a}
.firma{top:1190px;font-family:Poppins,sans-serif;font-weight:300;font-size:26px;letter-spacing:6px;color:#8a8378}""",
    'cajas': """
.bloque{left:70px;right:70px;top:360px;align-items:flex-start;text-align:left;gap:16px}
.ln{font-family:Montserrat,sans-serif;font-weight:700;font-size:46px;line-height:1.2;color:#27431f;background:rgba(255,255,255,.9);padding:14px 32px;border-radius:44px;box-shadow:0 6px 18px rgba(30,60,30,.18)}
.ln:last-child{background:#f7d44c;color:#3b2a08}
.firma{top:1060px;left:auto;right:80px;text-align:right;font-family:Poppins,sans-serif;font-weight:300;font-size:26px;letter-spacing:6px;color:#2f4a2b}""",
    'tinta_roja': """
.bloque{left:110px;right:90px;top:400px;align-items:flex-start;text-align:left;gap:2px}
.ln{font-family:Playfair,serif;font-weight:700;font-size:72px;line-height:1.24;color:#1c1a18}
.ln b{color:#d4262c}
.firma{top:930px;left:auto;right:110px;text-align:right;font-family:Playfair,serif;font-style:italic;font-weight:400;font-size:40px;letter-spacing:6px;text-transform:none;color:#4a423a}""",
    'blanco_negrita': """
.escena::after{content:'';position:absolute;left:0;top:0;width:1080px;height:1000px;background:linear-gradient(rgba(10,6,20,.45),rgba(10,6,20,0))}
.bloque{left:80px;right:80px;top:390px;align-items:center;text-align:center;gap:4px}
.ln{font-family:Montserrat,sans-serif;font-weight:800;font-size:62px;line-height:1.22;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.55)}
.firma{top:860px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.7)}""",
    'titulo_dorado': """
.bloque{left:80px;right:80px;top:380px;align-items:center;text-align:center;gap:6px}
.ln{font-family:Playfair,serif;font-weight:700;font-size:80px;line-height:1.16;color:#fff;text-shadow:0 4px 22px rgba(90,30,10,.55)}
.ln:last-child{font-weight:400;font-style:italic;font-size:54px;margin-top:22px;color:#fff3d0}
.firma{top:900px;color:#fff3d0;text-shadow:0 2px 12px rgba(90,30,10,.6)}""",
    'cielo_cursiva': """
.bloque{left:90px;right:90px;top:500px;align-items:flex-start;text-align:left;gap:2px}
.ln{font-family:Playfair,serif;font-style:italic;font-weight:400;font-size:60px;line-height:1.28;color:#fff;text-shadow:0 3px 18px rgba(30,10,50,.6)}
.ln em{font-style:italic;font-weight:700;color:#ffd98a}
.firma{top:1000px;left:auto;right:90px;text-align:right;color:#ffe9c2;text-shadow:0 2px 12px rgba(30,10,50,.7)}""",
    'pergamino': """
.bloque{left:110px;right:80px;top:340px;align-items:flex-start;text-align:left;gap:0}
.ln{font-family:Playfair,serif;font-weight:700;font-size:58px;line-height:1.36;color:#3a2a1a}
.ln:nth-child(4){margin-top:44px}
.ln mark{background:linear-gradient(transparent 10%,#ffe34d 10%,#ffe34d 92%,transparent 92%);padding:0 12px;margin:0 -12px;color:inherit}
.firma{top:960px;left:auto;right:100px;text-align:right;font-family:Playfair,serif;font-style:italic;font-weight:400;font-size:38px;letter-spacing:6px;text-transform:none;color:#6a4a2a}""",
    'noche_perritos': """
.bloque{left:80px;right:80px;top:404px;align-items:center;text-align:center;gap:4px}
.ln{font-family:Playfair,serif;font-weight:400;font-size:58px;line-height:1.24;color:#fff4e0;text-shadow:0 2px 16px rgba(5,5,30,.8),0 0 4px rgba(5,5,30,.6)}
.ln:first-child{font-size:50px;color:#dcd6ec}
.ln em{font-style:italic;font-weight:700;color:#ffd98a}
.firma{top:800px;font-family:Caveat,cursive;font-weight:700;font-size:58px;letter-spacing:1px;text-transform:none;color:#ffcf8e;text-shadow:0 2px 12px rgba(5,5,30,.8)}""",
    'debate': """
.caja{position:absolute;left:60px;right:60px;top:1000px;background:#000;padding:46px 40px 46px;text-align:center;font-family:Montserrat,sans-serif;font-weight:800;font-size:58px;line-height:1.2;color:#fff;text-transform:uppercase}
.caja .am{color:#ffe11a}
.caja svg{display:inline-block;vertical-align:-6px;margin-right:12px}
.ops{position:absolute;left:60px;right:60px;top:1428px;display:flex;gap:18px;justify-content:center}
.ops span{background:#ffe11a;color:#000;font-family:Montserrat,sans-serif;font-weight:800;font-size:44px;padding:14px 38px;border-radius:14px}
.firma{top:1565px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.8)}""",
}

TRIANGULO = ('<svg width="58" height="52" viewBox="0 0 58 52"><path d="M29 3 L55 49 H3 Z" fill="#ffe11a" stroke="#ffe11a" stroke-width="4" stroke-linejoin="round"/>'
             '<rect x="26" y="19" width="6" height="16" fill="#000"/><rect x="26" y="39" width="6" height="6" fill="#000"/></svg>')


def escena_html(p):
    e = p['escena']
    if e.startswith('foto:'):
        ruta = os.path.join(RAIZ, e[5:])
        return (f'<div class="escena"><img src="file://{ruta}" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover;filter:blur(44px) brightness(.42)">'
                f'<img src="file://{ruta}" style="position:absolute;left:0;top:285px;width:{W}px;height:1350px;object-fit:cover">'
                f'<div style="position:absolute;left:0;top:285px;width:{W}px;height:1350px;background:linear-gradient(rgba(0,0,0,0) 35%,rgba(0,0,0,.55))"></div></div>')
    return f'<div class="escena">{escenas.ESCENAS[e]()}</div>'


def pagina(p):
    pl = p['plantilla']
    firma = p.get('firma', 'Esencia de Hoy')
    tiza = ('<svg width="0" height="0" style="position:absolute"><filter id="tiza"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="2" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.5"/></filter></svg>') if pl == 'tiza' else ''
    if pl == 'debate':
        am = p['lineas'][0]
        cuerpo = (f'<div class="l caja">{TRIANGULO}{am}</div>'
                  f'<div class="l ops">' + ''.join(f'<span>{o}</span>' for o in p['opciones']) + '</div>')
    else:
        cuerpo = '<div class="bloque">' + ''.join(f'<div class="l ln">{t}</div>' for t in p['lineas']) + '</div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css_base()}{PLANTILLAS[pl]}</style></head><body>'
            f'{tiza}{escena_html(p)}<div class="txt">{cuerpo}<div class="l firma"><span>{firma}</span></div></div></body></html>')


def tiempos(p):
    """(selector, segundo) de cada capa, en orden de aparición."""
    if p['plantilla'] == 'debate':
        return [('.caja', 0.5), ('.ops', 3.6), ('.firma', 5.6)]
    n = len(p['lineas'])
    esp = float(p.get('espacio', 1.45 if n <= 4 else 1.25))
    res = [(f'.bloque .l:nth-child({i + 1})', 0.5 + esp * i) for i in range(n)]
    return res + [('.firma', 0.5 + esp * (n - 1) + 1.7)]


def render(p, trabajo):
    ruta = os.path.join(trabajo, p['id'] + '.html')
    open(ruta, 'w', encoding='utf-8').write(pagina(p))
    capas, out = tiempos(p), []
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pag = nav.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        pag.goto('file://' + ruta)
        pag.evaluate('document.fonts.ready')
        pag.wait_for_timeout(500)
        base = os.path.join(trabajo, p['id'] + '_base.png')
        pag.screenshot(path=base)
        for k, (sel, t) in enumerate(capas):
            pag.evaluate("""([sel])=>{document.documentElement.classList.add('solo');
              document.querySelectorAll('.l').forEach(e=>e.style.setProperty('visibility','hidden','important'));
              document.querySelectorAll(sel).forEach(e=>e.style.setProperty('visibility','visible','important'));}""", [sel])
            png = os.path.join(trabajo, f'{p["id"]}_capa{k:02d}.png')
            pag.screenshot(path=png, omit_background=True)
            out.append((png, t))
        nav.close()
    return base, out


def main():
    salida = os.path.abspath(sys.argv[1])
    todas = json.load(open(PIEZAS, encoding='utf-8'))
    ids = sys.argv[2:] or [x['id'] for x in todas]
    for p in todas:
        if p['id'] not in ids:
            continue
        carpeta = os.path.join(salida, p['id'])
        os.makedirs(carpeta, exist_ok=True)
        if p['plantilla'] == 'baraja':
            import build_baraja
            with tempfile.TemporaryDirectory() as trabajo:
                dur = build_baraja.render(p, carpeta, trabajo, audio_citas)
            print('ok', p['id'], f'{dur:.1f} s', 'baraja', flush=True)
            continue
        with tempfile.TemporaryDirectory() as trabajo:
            base, capas = render(p, trabajo)
            dur = capas[-1][1] + 3.4
            sonidos = [t for sel, t in capas if sel != '.firma']
            modo, semilla = p.get('audio', ['nostalgia', 40])
            wav = audio_citas.audio(dur, sonidos, os.path.join(trabajo, p['id']), modo, semilla)
            BC.componer_video(base, capas, dur, wav, os.path.join(carpeta, 'reel.mp4.parte.mp4'))
            BC.estatica(base, capas, os.path.join(carpeta, 'story.jpg'))
        os.replace(os.path.join(carpeta, 'reel.mp4.parte.mp4'), os.path.join(carpeta, 'reel.mp4'))
        st = Image.open(os.path.join(carpeta, 'story.jpg')).convert('RGB')
        st.crop((0, 285, W, 285 + 1350)).save(os.path.join(carpeta, 'post.jpg'), quality=92)
        st.save(os.path.join(carpeta, 'cover.jpg'), quality=90)
        print('ok', p['id'], f'{dur:.1f} s', p['plantilla'], flush=True)


if __name__ == '__main__':
    main()
