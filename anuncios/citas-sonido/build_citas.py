#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Citas en video con letra y sonido (TikTok, Reels, Facebook) al estilo de las referencias de Luis (28 dic 2026):
 - «gancho»: frase grande sobre fondo cálido desenfocado, palabra clave en ámbar.
 - «carta»: carta escrita a mano sobre papel.
 - «nota»: nota de cuaderno con casillas que se marcan una a una.
 - «venta»: imagen de venta (estructura de ESTRUCTURA-CREATIVOS.md) con zoom lento y música.
Cada pieza sale en <salida>/<ID>/: reel.mp4 (1080x1920, con sonido), story.jpg y cover.jpg (último cuadro, sirve para anuncio, WhatsApp y página).
Sonido: original, sintetizado por audio_citas.py (sin música de terceros).
Uso: python3 build_citas.py <carpeta_salida> [ID ...]"""
import html
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

import audio_citas

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
FUENTES = os.path.join(RAIZ, 'anuncios', 'estilo-citas')
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- contenido
# t: segundo en que aparece cada línea. Las frases salen de capítulos y bonos reales de las guías.
PIEZAS = {
    'Z01': dict(tipo='gancho', escena='img/crianza-escena-conversacion.jpg', tono='ambar', audio=('nostalgia', 11),
                lineas=['Una hija no necesita', 'un papá perfecto.', 'Necesita uno que', '<mark>vuelva a hablarle</mark>', 'después de equivocarse.'],
                firma='Esencia de Hoy', tema='Valor · cita · «Una hija no necesita un papá perfecto» (capítulo 3: reparar sin peros)'),
    'Z02': dict(tipo='carta', escena='img/crianza-escena-enojo.jpg', tono='sepia', audio=('nostalgia', 12),
                cabecera='Lo que tu hija quizá<br>no sabe decirte',
                lineas=['Papá:', 'hoy no quiero hablar.', 'Pero quédate cerca.', 'Si me preguntas', '<u>sin regañar</u>,', 'te cuento.'],
                firma='Esencia de Hoy', tema='Identidad · carta · «Hoy no quiero hablar» (capítulo 3)'),
    'Z03': dict(tipo='nota', escena='img/hero-e10.jpg', tono='ambar', audio=('esperanza', 13),
                titulo='Antes de dormir, pregúntate:',
                items=['La escuché sin interrumpir', 'Pedí perdón sin “peros”', 'Jugué 10 minutos a lo que ella eligió', 'Le dije algo bonito'],
                cierre='Con uno solo, ya cuenta.', firma='Esencia de Hoy',
                tema='Valor · nota · lista de la noche (capítulos 3 y 15)'),
    'Z04': dict(tipo='gancho', escena='img/hero-ct.jpg', tono='ambar', audio=('calido', 14),
                lineas=['Antes de aconsejar', 'a tu hija, pregúntale:', '¿quieres que te escuche,', 'que <mark>busquemos juntos</mark>', 'una solución', 'o que te dé un abrazo?'],
                firma='Esencia de Hoy', tema='Valor · pregunta · «¿Quieres que te escuche…?» (capítulo 3)'),
    'Z05': dict(tipo='gancho', escena='img/hero-b20.jpg', tono='azul', audio=('esperanza', 15),
                lineas=['No necesitas', 'más fuerza de voluntad.', 'Necesitas <mark>un minuto</mark>', 'para respirar.'],
                firma='Calma Mental · Esencia de Hoy', tema='Identidad · cita · un minuto para respirar (Calma Mental)'),
    'Z06': dict(tipo='nota', escena='img/hero-b20.jpg', tono='vino', audio=('calido', 16),
                titulo='Pausas de 1 a 2 minutos para hoy',
                items=['Soplar una vela', 'Escuchar tres sonidos', 'Calor de las manos', 'Contar 10 exhalaciones'],
                cierre='Se aprende.<br>De a un minuto.', firma='Calma Mental · Esencia de Hoy',
                tema='Valor · nota · 4 tarjetas reales de Calma Mental'),
    'Z07': dict(tipo='carta', escena='img/hero-e10.jpg', tono='azul', audio=('nostalgia', 17),
                cabecera='Carta para ti,<br>que cargas con todo',
                lineas=['Hoy hiciste', 'lo que pudiste.', 'Y todavía puedes', '<u>parar un minuto</u>', 'para respirar.', 'Eso también', 'es avanzar.'],
                firma='Calma Mental · Esencia de Hoy', tema='Identidad · carta · para quien carga con todo (Calma Mental)'),
    'Z08': dict(tipo='venta', imagen='anuncios/calma-mental/P01/story.jpg', audio=('esperanza', 18), dur=9.0,
                tema='Venta · Calma Mental $9.000 (imagen de venta con música)'),
    'Z09': dict(tipo='venta', imagen='anuncios/citas-sonido/ventas/guia-crianza/story.jpg', audio=('calido', 19), dur=9.0,
                tema='Venta · Guía Criar a mi hija $9.000 · «no quiero hablar»'),
    'Z10': dict(tipo='venta', imagen='anuncios/citas-sonido/ventas/guia-frases/story.jpg', audio=('esperanza', 20), dur=9.0,
                tema='Venta · Guía Criar a mi hija $9.000 · qué decirle cuando se enoja'),
}

# ---------------------------------------------------------------- fondos
TONOS = {  # (color oscuro, color de luz)
    'ambar': ((38, 20, 8), (255, 196, 120)),
    'sepia': ((30, 18, 10), (236, 190, 130)),
    'azul': ((8, 18, 40), (150, 190, 255)),
    'vino': ((40, 14, 16), (255, 170, 130)),
}


def cubrir(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def fondo_calido(escena, tono, semilla):
    """Fondo desenfocado y cálido, con luces suaves (como una foto fuera de foco al atardecer)."""
    oscuro, luz = TONOS[tono]
    rng = np.random.default_rng(semilla)
    im = cubrir(Image.open(os.path.join(RAIZ, escena)).convert('RGB'), W, H)
    im = im.filter(ImageFilter.GaussianBlur(60))
    im = ImageEnhance.Brightness(im).enhance(0.55)
    # Tinte: mezcla con degradado del color oscuro al de luz.
    y = np.linspace(0, 1, H)[:, None, None]
    deg = np.array(oscuro)[None, None, :] * (1 - y) + (np.array(luz) * 0.30)[None, None, :] * y
    deg = np.broadcast_to(deg, (H, W, 3))
    a = np.asarray(im).astype(np.float32) * 0.55 + deg * 0.75
    # Luces redondas desenfocadas.
    capa = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(capa)
    for _ in range(16):
        r = int(rng.integers(45, 130)); cx = int(rng.integers(0, W)); cy = int(rng.integers(150, H))
        k = float(rng.uniform(0.18, 0.42)); col = tuple(int(c * k) for c in luz)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    capa = capa.filter(ImageFilter.GaussianBlur(14))
    a = 255 - (255 - a) * (255 - np.asarray(capa).astype(np.float32)) / 255.0   # mezcla «pantalla»
    # Viñeta y oscurecido arriba y abajo para que el texto blanco se lea.
    yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.55 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    v = np.clip(v, 0.35, 1)[:, :, None]
    a *= v * 0.92
    a += rng.normal(0, 2.2, a.shape)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def papel(w, h, semilla, cuaderno=False):
    rng = np.random.default_rng(semilla)
    base = np.array([247, 236, 214], np.float32)
    a = np.ones((h, w, 3), np.float32) * base
    ruido = rng.normal(0, 3.2, (h, w, 1))
    fino = np.asarray(Image.fromarray(np.clip(128 + rng.normal(0, 40, (h // 6, w // 6)), 0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32)[:, :, None]
    a += ruido + (fino - 128) * 0.05
    yy, xx = np.mgrid[0:h, 0:w]
    borde = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a *= (0.90 + 0.10 * np.clip(borde / 60, 0, 1))[:, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- HTML
def css_base():
    f = f'file://{FUENTES}'
    return f"""
@font-face{{font-family:Lora;font-weight:400;src:url({f}/lora-latin-400-normal.woff2)}}
@font-face{{font-family:Lora;font-weight:700;src:url({f}/lora-latin-700-normal.woff2)}}
@font-face{{font-family:Lora;font-style:italic;font-weight:500;src:url({f}/lora-latin-500-italic.woff2)}}
@font-face{{font-family:Poppins;font-weight:300;src:url({f}/poppins-latin-300-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:400;src:url({f}/kalam-latin-400-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:700;src:url({f}/kalam-latin-700-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url({f}/caveat-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000;-webkit-font-smoothing:antialiased}}
body{{position:relative}}
.fondo{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
.solo{{background:transparent!important}}
.solo html,html.solo{{background:transparent}}
.solo .fondo,.solo .adorno{{display:none}}
.solo .hoja{{background:none!important;box-shadow:none!important}}
.l{{visibility:hidden}}
.firma{{position:absolute;left:0;right:0;text-align:center}}
mark{{background:none;color:#FFC247}}
"""


def pagina(p, fondo_png, papel_png):
    tipo = p['tipo']
    firma = html.escape(p.get('firma', 'Esencia de Hoy'))
    if tipo == 'gancho':
        lineas = ''.join(f'<div class="l ln">{t}</div>' for t in p['lineas'])
        cuerpo = f"""
<img class="fondo" src="file://{fondo_png}">
<div class="bloque">{lineas}</div>
<div class="l firma f1"><span class="raya"></span><br>{firma}</div>"""
        css = """
.bloque{position:absolute;left:90px;right:90px;top:430px;height:900px;display:flex;flex-direction:column;justify-content:center;gap:16px;text-align:center}
.ln{font-family:Lora,serif;font-weight:700;font-size:74px;line-height:1.16;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.55)}
.ln mark{color:#FFC247}
.f1{top:1450px;font-family:Poppins,sans-serif;font-weight:300;font-size:36px;letter-spacing:5px;color:#f3e6cf;text-transform:uppercase}
.raya{display:inline-block;width:150px;height:3px;background:#FFC247;margin-bottom:26px}"""
    elif tipo == 'carta':
        lineas = ''.join(f'<div class="l ln">{t}</div>' for t in p['lineas'])
        cuerpo = f"""
<img class="fondo" src="file://{fondo_png}">
<div class="hoja carta"><img class="adorno" src="file://{papel_png}" style="position:absolute;inset:0;width:100%;height:100%;border-radius:8px">
 <div class="cab l">{p['cabecera']}</div>
 <div class="cuerpo">{lineas}</div>
 <div class="l pie">{firma}</div></div>"""
        css = """
.hoja.carta{position:absolute;left:110px;top:300px;width:860px;height:1250px;transform:rotate(-1.4deg);border-radius:8px;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.cab{position:absolute;left:70px;right:70px;top:80px;font-family:Poppins,sans-serif;font-weight:300;font-size:36px;letter-spacing:3px;text-transform:uppercase;color:#7a5a3a;text-align:center;line-height:1.35}
.cuerpo{position:absolute;left:80px;right:70px;top:290px;display:flex;flex-direction:column;gap:24px}
.ln{font-family:Kalam,cursive;font-weight:700;font-size:68px;line-height:1.22;color:#3a2716}
.ln u{text-decoration:underline wavy #b4452d;text-decoration-thickness:4px;text-underline-offset:10px}
.pie{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-family:Caveat,cursive;font-weight:700;font-size:48px;color:#8a6a4a}"""
    else:  # nota
        items = ''
        for i, t in enumerate(p['items']):
            items += f'<div class="it"><div class="cj"></div><span class="l tk" id="tk{i}"><svg viewBox="0 0 60 60" width="86" height="86"><path d="M8 32 L24 48 L53 8" fill="none" stroke="#c0392b" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></span><div class="l tx" id="it{i}">{html.escape(t)}</div></div>'
        cuerpo = f"""
<img class="fondo" src="file://{fondo_png}">
<div class="hoja nota"><div class="adorno" style="position:absolute;inset:0;border-radius:6px;background-image:url(file://{papel_png})"></div>
 <div class="adorno rayas"></div>
 <div class="l ti">{html.escape(p['titulo'])}</div>
 <div class="lista">{items}</div>
 <div class="l ci">{p['cierre']}</div>
 <div class="l pie">{html.escape(p.get('firma', 'Esencia de Hoy'))}</div></div>"""
        css = """
.hoja.nota{position:absolute;left:90px;top:240px;width:900px;height:1380px;transform:rotate(-1.2deg);border-radius:6px;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.rayas{position:absolute;inset:0;border-radius:6px;background:
 linear-gradient(90deg,transparent 108px,#d9534f 108px,#d9534f 111px,transparent 111px),
 repeating-linear-gradient(180deg,transparent 0,transparent 91px,#b7cde0 91px,#b7cde0 93px);background-position:0 70px}
.ti{position:absolute;left:150px;right:50px;top:70px;font-family:Caveat,cursive;font-weight:700;font-size:96px;line-height:1.05;color:#2b2a5a}
.lista{position:absolute;left:150px;right:50px;top:330px}
.it{position:relative;height:184px}
.cj{position:absolute;left:0;top:30px;width:78px;height:78px;border:6px solid #2b2a5a;border-radius:10px}
.tk{position:absolute;left:-1px;top:20px}
.tx{position:absolute;left:112px;right:0;top:12px;font-family:Kalam,cursive;font-weight:400;font-size:58px;line-height:1.14;color:#26234d}
.ci{position:absolute;left:150px;right:50px;top:1085px;font-family:Caveat,cursive;font-weight:700;font-size:80px;line-height:1.02;color:#b4452d}
.pie{position:absolute;left:0;right:0;bottom:34px;text-align:center;font-family:Poppins,sans-serif;font-weight:300;font-size:28px;letter-spacing:4px;color:#7b6a58;text-transform:uppercase}"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css_base()}{css}</style></head><body>{cuerpo}</body></html>'


def capas_de(p):
    """Devuelve la lista de (selector, segundo) en el orden en que aparecen."""
    tipo = p['tipo']
    if tipo == 'gancho':
        n = len(p['lineas'])
        esp = 1.5 if n <= 5 else 1.2
        ts = [0.4 + esp * i for i in range(n)]
        sel = [f'.bloque .l:nth-child({i + 1})' for i in range(n)]
        return list(zip(sel, ts)) + [('.firma', ts[-1] + 1.9)]
    if tipo == 'carta':
        n = len(p['lineas'])
        res = [('.cab', 0.4)]
        esp = 1.4 if n <= 6 else 1.15
        ts = [1.5 + esp * i for i in range(n)]
        res += [(f'.cuerpo .l:nth-child({i + 1})', ts[i]) for i in range(n)]
        res += [('.pie', ts[-1] + 1.8)]
        return res
    res = [('.ti', 0.4)]
    t = 1.6
    for i in range(len(p['items'])):
        res += [(f'#it{i}', t), (f'#tk{i}', t + 1.0)]
        t += 1.9
    res += [('.ci', t + 0.2), ('.pie', t + 1.9)]
    return res


# ---------------------------------------------------------------- render
def render_capas(p, trabajo, id_):
    """Dibuja la base y una capa transparente por línea con Chrome. Devuelve (base.png, [(png, t)])."""
    fondo_png = os.path.join(trabajo, f'{id_}_fondo.png')
    papel_png = os.path.join(trabajo, f'{id_}_papel.png')
    semilla = int(id_[1:])
    fondo_calido(p['escena'], p['tono'], semilla).save(fondo_png)
    if p['tipo'] == 'carta':
        papel(860, 1250, semilla).save(papel_png)
    elif p['tipo'] == 'nota':
        papel(900, 1380, semilla).save(papel_png)
    else:
        papel_png = fondo_png
    ruta = os.path.join(trabajo, f'{id_}.html')
    open(ruta, 'w', encoding='utf-8').write(pagina(p, fondo_png, papel_png))
    capas = capas_de(p)
    out = []
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pag = nav.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        pag.goto('file://' + ruta)
        pag.evaluate('document.fonts.ready')
        pag.wait_for_timeout(400)
        base = os.path.join(trabajo, f'{id_}_base.png')
        pag.screenshot(path=base)                       # base: sin líneas (están ocultas)
        pag.add_style_tag(content='.l{visibility:hidden!important}')
        for k, (sel, t) in enumerate(capas):
            pag.evaluate("""([sel])=>{document.documentElement.classList.add('solo');document.body.classList.add('solo');
              document.querySelectorAll('.l').forEach(e=>e.style.setProperty('visibility','hidden','important'));
              document.querySelectorAll(sel).forEach(e=>e.style.setProperty('visibility','visible','important'));}""", [sel])
            png = os.path.join(trabajo, f'{id_}_capa{k:02d}.png')
            pag.screenshot(path=png, omit_background=True)
            out.append((png, t))
        nav.close()
    return base, out


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-1500:])


def componer_video(base, capas, dur, wav, salida):
    """Une base + capas con aparición suave, zoom muy lento, sonido normalizado."""
    ent = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', base]
    filtros = ['[0:v]format=rgba[b0]']
    ultimo = 'b0'
    for k, (png, t) in enumerate(capas):
        ent += ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', png]
        filtros.append(f'[{k + 1}:v]format=rgba,fade=t=in:st={t:.2f}:d=0.7:alpha=1[c{k}]')
        filtros.append(f'[{ultimo}][c{k}]overlay=0:0:format=auto[b{k + 1}]')
        ultimo = f'b{k + 1}'
    filtros.append(
        f"[{ultimo}]scale=w='trunc({W}*(1+0.0026*t)/2)*2':h=-2:eval=frame:flags=bicubic,crop={W}:{H},"
        f"fade=t=in:st=0:d=0.5,fade=t=out:st={dur - 0.6:.2f}:d=0.6,format=yuv420p[v]")
    ent += ['-i', wav]
    sh(['ffmpeg', '-y', '-loglevel', 'error', *ent, '-filter_complex', ';'.join(filtros), '-map', '[v]', '-map', f'{len(capas) + 1}:a',
        '-af', 'loudnorm=I=-17:TP=-2:LRA=7', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
        '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-t', f'{dur:.2f}', '-movflags', '+faststart', salida])


def video_venta(imagen, dur, wav, salida):
    ent = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.2f}', '-i', os.path.join(RAIZ, imagen), '-i', wav]
    filtro = (f"[0:v]scale={W}:{H},scale=w='trunc({W}*(1+0.0030*t)/2)*2':h=-2:eval=frame:flags=bicubic,crop={W}:{H},"
              f"fade=t=in:st=0:d=0.5,fade=t=out:st={dur - 0.6:.2f}:d=0.6,format=yuv420p[v]")
    sh(['ffmpeg', '-y', '-loglevel', 'error', *ent, '-filter_complex', filtro, '-map', '[v]', '-map', '1:a',
        '-af', 'loudnorm=I=-17:TP=-2:LRA=7', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
        '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-t', f'{dur:.2f}', '-movflags', '+faststart', salida])


def estatica(base, capas, destino):
    """Último cuadro (todo el texto visible), para usar como imagen en anuncios, WhatsApp y la página."""
    im = Image.open(base).convert('RGBA')
    for png, _ in capas:
        im.alpha_composite(Image.open(png).convert('RGBA'))
    im.convert('RGB').save(destino, quality=93)


def main():
    salida = os.path.abspath(sys.argv[1])
    ids = sys.argv[2:] or list(PIEZAS)
    for id_ in ids:
        p = PIEZAS[id_]
        carpeta = os.path.join(salida, id_); os.makedirs(carpeta, exist_ok=True)
        with tempfile.TemporaryDirectory() as trabajo:
            if p['tipo'] == 'venta':
                dur = p['dur']
                wav = audio_citas.audio(dur, [], os.path.join(trabajo, id_), p['audio'][0], p['audio'][1])
                video_venta(p['imagen'], dur, wav, os.path.join(carpeta, 'reel.mp4.parte.mp4'))
                Image.open(os.path.join(RAIZ, p['imagen'])).convert('RGB').save(os.path.join(carpeta, 'story.jpg'), quality=93)
            else:
                base, capas = render_capas(p, trabajo, id_)
                dur = capas[-1][1] + 3.3
                sonidos = [t for sel, t in capas if not sel.startswith('#it') and sel not in ('.pie', '.firma')]
                wav = audio_citas.audio(dur, sonidos, os.path.join(trabajo, id_), p['audio'][0], p['audio'][1])
                componer_video(base, capas, dur, wav, os.path.join(carpeta, 'reel.mp4.parte.mp4'))
                estatica(base, capas, os.path.join(carpeta, 'story.jpg'))
        os.replace(os.path.join(carpeta, 'reel.mp4.parte.mp4'), os.path.join(carpeta, 'reel.mp4'))
        Image.open(os.path.join(carpeta, 'story.jpg')).save(os.path.join(carpeta, 'cover.jpg'), quality=90)
        print('ok', id_, f'{dur:.1f} s', p['tipo'], flush=True)


if __name__ == '__main__':
    main()
