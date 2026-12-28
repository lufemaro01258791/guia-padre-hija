#!/usr/bin/env python3
"""Imágenes orgánicas de VALOR (sin vender) para Esencia de Hoy: buscan «me gusta», compartidos y seguidores.
Tres plantillas nuevas, sacadas de las referencias de Luis del 28 dic 2026 y adaptadas a la marca:
  T1 pastel   · pradera de acuarela con tarjeta de papel translúcido, mariposas y flores (ref. «Solo una madre…»)
  T2 lista    · lista de 6 con iconos de línea gruesa, para guardar, imprimir y compartir (ref. «No tiempo de pantalla»)
  T3 acuarela · escena propia pintada sobre papel crema con titular manuscrito y palabras en ocre (ref. «El tiempo es más valioso…»)
Todo es original: los textos y las ilustraciones son nuestros; no se copia ninguna imagen ni frase ajena.
Salida: contenido/media/<ID>/post.jpg (1080x1350) y story.jpg (1080x1920).
Uso: python3 build_organico.py <raiz_del_repo> [ID ...]   (sin IDs, genera todas)"""
import os, re, sys, math, shutil, subprocess, tempfile
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = sys.argv[1] if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.path.abspath(os.path.join(AQUI, '..', '..'))
W, H = 1080, 1350
TINTA, OCRE, PAPEL = '#241b19', '#c48a12', '#f6ecd2'

FUENTES = f"""@font-face{{font-family:Lora;font-weight:400;src:url(file://{AQUI}/lora-latin-400-normal.woff2)}}
@font-face{{font-family:Lora;font-weight:700;src:url(file://{AQUI}/lora-latin-700-normal.woff2)}}
@font-face{{font-family:Lora;font-style:italic;font-weight:500;src:url(file://{AQUI}/lora-latin-500-italic.woff2)}}
@font-face{{font-family:Fredoka;font-weight:400;src:url(file://{AQUI}/fredoka-latin-400-normal.woff2)}}
@font-face{{font-family:Fredoka;font-weight:600;src:url(file://{AQUI}/fredoka-latin-600-normal.woff2)}}
@font-face{{font-family:Fredoka;font-weight:700;src:url(file://{AQUI}/fredoka-latin-700-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:400;src:url(file://{AQUI}/kalam-latin-400-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:700;src:url(file://{AQUI}/kalam-latin-700-normal.woff2)}}
@font-face{{font-family:Caveat;font-weight:700;src:url(file://{AQUI}/caveat-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden;-webkit-font-smoothing:antialiased}}
body{{position:relative}}img{{position:absolute;display:block}}"""


# ───────────────────────── utilidades ─────────────────────────
def chrome(html, tmp, nombre='p'):
    ruta = os.path.join(tmp, nombre + '.html'); png = os.path.join(tmp, nombre + '.png')
    open(ruta, 'w', encoding='utf-8').write(html)
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=1', f'--window-size={W},{H}', '--allow-file-access-from-files',
                    '--virtual-time-budget=4000', '--run-all-compositor-stages-before-draw', f'--screenshot={png}', 'file://' + ruta],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return png


def historia(post_jpg, out_jpg, brillo=0.95):
    """Story 1080x1920: la publicación al centro (márgenes seguros) sobre su propio fondo difuminado."""
    im = Image.open(post_jpg).convert('RGB')
    r = max(1080 / im.width, 1920 / im.height)
    bg = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l = (bg.width - 1080) // 2; t = (bg.height - 1920) // 2
    bg = bg.crop((l, t, l + 1080, t + 1920)).filter(ImageFilter.GaussianBlur(46))
    bg = ImageEnhance.Brightness(bg).enhance(brillo)
    bg.paste(im, (0, 285))
    bg.save(out_jpg, quality=92, subsampling=0)


def icono(nombre, tam=64, color=TINTA, grosor=2.2):
    s = open(os.path.join(AQUI, 'iconos', nombre + '.svg'), encoding='utf-8').read()
    interior = re.sub(r'^.*?<svg[^>]*>', '', s, flags=re.S).replace('</svg>', '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{tam}" height="{tam}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{color}" stroke-width="{grosor}" stroke-linecap="round" stroke-linejoin="round">{interior}</svg>')


def ruido(rng, h, w, sigma):
    n = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), sigma)
    return (n - n.mean()) / (n.std() + 1e-6)


def papel_textura(seed, color=(210, 236, 246), h=H, w=W):
    """Papel de acuarela crema (BGR) con manchas y grano."""
    rng = np.random.default_rng(seed)
    base = np.ones((h, w, 3), np.float32) * np.array(color, np.float32)[None, None, :] / 255
    base *= (1 + 0.025 * ruido(rng, h, w, 60)[..., None])
    base *= (1 + 0.012 * ruido(rng, h, w, 2.6)[..., None])
    base *= (1 + 0.006 * ruido(rng, h, w, 0.8)[..., None])
    return np.clip(base, 0, 1)


# ───────────────────────── T1 · pastel ─────────────────────────
PALETAS = {
    'amanecer': dict(cielo=[(236, 214, 232), (250, 218, 196), (253, 238, 206)], colina=[(205, 190, 222), (214, 203, 208), (206, 208, 160)],
                     pradera=[(228, 222, 160), (196, 192, 118)], flores=[(247, 196, 176), (240, 168, 150), (222, 196, 232), (250, 240, 225), (190, 206, 240), (250, 214, 130)]),
    'lila': dict(cielo=[(214, 206, 238), (240, 214, 226), (252, 230, 208)], colina=[(196, 184, 224), (208, 196, 216), (196, 204, 168)],
                 pradera=[(222, 222, 170), (190, 196, 130)], flores=[(226, 190, 236), (200, 184, 244), (250, 226, 236), (250, 240, 225), (176, 200, 246), (250, 214, 150)]),
    'dorado': dict(cielo=[(250, 214, 176), (252, 226, 190), (254, 242, 216)], colina=[(226, 196, 190), (222, 202, 176), (200, 204, 150)],
                   pradera=[(238, 224, 150), (206, 188, 108)], flores=[(250, 190, 150), (246, 160, 130), (250, 226, 150), (252, 244, 228), (214, 190, 232), (250, 206, 120)]),
    'menta': dict(cielo=[(206, 226, 240), (236, 228, 230), (252, 238, 214)], colina=[(190, 206, 222), (200, 214, 206), (186, 208, 160)],
                  pradera=[(214, 226, 164), (176, 200, 124)], flores=[(250, 200, 190), (240, 176, 170), (220, 204, 240), (252, 246, 234), (176, 208, 244), (250, 220, 140)]),
}


SENDERO = [(.46, 1.015), (.50, .90), (.60, .80), (.74, .71), (.86, .665), (.93, .64)]


def sendero_x(y):
    for (xa, ya), (xb, yb) in zip(SENDERO[:-1], SENDERO[1:]):
        if yb * H <= y <= ya * H:
            t = (ya * H - y) / max(1e-6, (ya - yb) * H)
            return (xa + (xb - xa) * t) * W
    return None


def fondo_pastel(seed, pal):
    rng = np.random.default_rng(seed)
    p = PALETAS[pal]
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top, mid, hor = [np.array(c[::-1], np.float32) for c in p['cielo']]
    t = np.clip(yy / 0.6, 0, 1)
    cielo = np.where(t < 0.5, top + (mid - top) * (t / 0.5), mid + (hor - mid) * ((t - 0.5) / 0.5))
    img = np.repeat(cielo, W, axis=1).astype(np.float32)
    # lavados de acuarela en el cielo
    for _ in range(16):
        capa = np.zeros((H, W), np.float32)
        cx, cy = rng.integers(0, W), rng.integers(0, int(H * 0.5))
        cv2.ellipse(capa, (int(cx), int(cy)), (int(rng.integers(120, 380)), int(rng.integers(30, 110))), float(rng.integers(-12, 12)), 0, 360, 1.0, -1)
        capa = cv2.GaussianBlur(capa, (0, 0), 48) * float(rng.uniform(.25, .5))
        col = np.array(p['cielo'][int(rng.integers(0, 3))][::-1], np.float32) * float(rng.uniform(.93, 1.04))
        img = img * (1 - capa[..., None]) + col[None, None, :] * capa[..., None]
    # colinas
    xs = np.arange(W, dtype=np.float32)
    for k, (base, amp) in enumerate([(0.545, 38), (0.585, 30), (0.625, 22)]):
        f1, f2, f3 = rng.uniform(.002, .004), rng.uniform(.005, .009), rng.uniform(.011, .017)
        borde = H * base + amp * np.sin(xs * f1 * 2 * math.pi + rng.uniform(0, 6)) + amp * .5 * np.sin(xs * f2 * 2 * math.pi + rng.uniform(0, 6)) + amp * .2 * np.sin(xs * f3 * 2 * math.pi)
        masc = (np.arange(H, dtype=np.float32)[:, None] > borde[None, :]).astype(np.float32)
        masc = cv2.GaussianBlur(masc, (0, 0), 1.6)
        col = np.array(p['colina'][k][::-1], np.float32)
        grad = (1 - 0.14 * np.clip((np.arange(H, dtype=np.float32)[:, None] - H * base) / 200, 0, 1))
        capa = np.ones((H, W, 3), np.float32) * col[None, None, :] * grad[..., None]
        al = masc * (0.92 if k else 0.78)
        img = img * (1 - al[..., None]) + capa * al[..., None]
        # velo de bruma entre colinas
        bruma = np.clip(1 - np.abs(np.arange(H, dtype=np.float32)[:, None] - H * (base + .03)) / 90, 0, 1) * 0.16
        img = img * (1 - bruma[..., None]) + np.array((236, 240, 252), np.float32)[None, None, :] * bruma[..., None]
    # pradera
    y0 = int(H * 0.625)
    prad = np.zeros_like(img)
    pt = np.clip((np.arange(H, dtype=np.float32) - y0) / (H - y0), 0, 1)[:, None, None]
    c0 = np.array(p['pradera'][0][::-1], np.float32); c1 = np.array(p['pradera'][1][::-1], np.float32)
    prad[:] = c0 + (c1 - c0) * pt
    prad *= (1 + 0.05 * ruido(rng, H, W, 26)[..., None])
    masc = np.zeros((H, W), np.float32); masc[y0:, :] = 1
    borde = y0 + 6 * np.sin(xs * .012) + 4 * np.sin(xs * .031)
    masc = (np.arange(H, dtype=np.float32)[:, None] > borde[None, :]).astype(np.float32)
    masc = cv2.GaussianBlur(masc, (0, 0), 2.0)
    img = img * (1 - masc[..., None]) + prad * masc[..., None]
    # sendero de arena
    pts = [(x * W, y * H) for x, y in SENDERO]
    sen = np.zeros((H, W), np.float32)
    for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
        ancho_a = max(8, (ya - H * .62) * .22); ancho_b = max(6, (yb - H * .62) * .22)
        poli = np.array([[xa - ancho_a, ya], [xa + ancho_a, ya], [xb + ancho_b, yb], [xb - ancho_b, yb]], np.int32)
        cv2.fillPoly(sen, [poli], 1.0)
    sen = cv2.GaussianBlur(sen, (0, 0), 5) * 0.88
    arena = np.array((178, 214, 238), np.float32)
    img = img * (1 - sen[..., None]) + arena[None, None, :] * sen[..., None]
    # flores de la pradera (más grandes y densas abajo y a los lados)
    capa = np.zeros((H, W, 3), np.float32); mc = np.zeros((H, W), np.float32)
    for _ in range(1050):
        y = y0 + (H - y0) * rng.random() ** 0.8
        x = rng.random() * W
        sx = sendero_x(y)
        if sx is not None and abs(x - sx) < (y - H * .60) * .20 + 6:
            continue
        esc = (y - y0) / (H - y0)
        r = 3.0 + 15 * esc ** 1.7
        col = np.array(p['flores'][int(rng.integers(0, len(p['flores'])))][::-1], np.float32)
        if rng.random() < .12 and esc > .45:      # tallo
            cv2.line(capa, (int(x), int(y)), (int(x + rng.integers(-4, 5)), int(y + 16 + 50 * esc)), (118, 150, 110), 1 + int(esc * 2), cv2.LINE_AA)
            cv2.line(mc, (int(x), int(y)), (int(x), int(y + 16 + 50 * esc)), 0.7, 1 + int(esc * 2), cv2.LINE_AA)
        n_pet = 5
        for k in range(n_pet):
            a = k * 2 * math.pi / n_pet + rng.uniform(0, .5)
            cv2.circle(capa, (int(x + math.cos(a) * r * .75), int(y + math.sin(a) * r * .75)), max(1, int(r * .62)), col.tolist(), -1, cv2.LINE_AA)
            cv2.circle(mc, (int(x + math.cos(a) * r * .75), int(y + math.sin(a) * r * .75)), max(1, int(r * .62)), 0.92, -1, cv2.LINE_AA)
        cv2.circle(capa, (int(x), int(y)), max(1, int(r * .32)), (90, 170, 230), -1, cv2.LINE_AA)
        cv2.circle(mc, (int(x), int(y)), max(1, int(r * .32)), 1.0, -1, cv2.LINE_AA)
    capa = cv2.GaussianBlur(capa, (0, 0), 0.9); mc = cv2.GaussianBlur(mc, (0, 0), 0.9)
    img = img * (1 - mc[..., None]) + capa * mc[..., None]
    # papel de acuarela
    img = img / 255.0
    img *= (1 + 0.010 * ruido(rng, H, W, 2.6)[..., None]) * (1 + 0.006 * ruido(rng, H, W, 0.8)[..., None])
    img = np.clip(img * 1.0 + 0.012, 0, 1)
    return (img * 255).astype(np.uint8)


def flor_svg(x, y, r, col, rot=0, centro='#f2c15a'):
    pet = ''.join(f'<ellipse cx="0" cy="{-r*.9:.1f}" rx="{r*.58:.1f}" ry="{r*.95:.1f}" transform="rotate({k*72})"/>' for k in range(5))
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})"><g fill="{col}" fill-opacity=".93" stroke="#b58c78" stroke-width="1.1">{pet}</g>'
            f'<circle r="{r*.34:.1f}" fill="{centro}" stroke="#c28a2a" stroke-width="1"/><circle r="{r*.12:.1f}" fill="#f9e7a8"/></g>')


def hoja_svg(x, y, ang, esc=1.0, col='#b9c79e'):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({esc:.2f})"><path d="M0 0 C 12 -13 34 -11 46 0 C 34 11 12 13 0 0 Z" fill="{col}" fill-opacity=".95" stroke="#8c9c76" stroke-width="1.2"/>'
            f'<path d="M2 0 L40 0" stroke="#8c9c76" stroke-width="1" fill="none"/></g>')


def bezier(p0, p1, p2, p3, t):
    u = 1 - t
    x = u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0]
    y = u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]
    dx = 3*u*u*(p1[0]-p0[0]) + 6*u*t*(p2[0]-p1[0]) + 3*t*t*(p3[0]-p2[0])
    dy = 3*u*u*(p1[1]-p0[1]) + 6*u*t*(p2[1]-p1[1]) + 3*t*t*(p3[1]-p2[1])
    return x, y, math.degrees(math.atan2(dy, dx))


def rama_svg(p0, p1, p2, p3, flores, seed, hojas=7):
    rng = np.random.default_rng(seed)
    s = f'<path d="M{p0[0]},{p0[1]} C{p1[0]},{p1[1]} {p2[0]},{p2[1]} {p3[0]},{p3[1]}" fill="none" stroke="#b49a72" stroke-width="3.2" stroke-linecap="round"/>'
    for i in range(hojas):
        t = (i + 1) / (hojas + 1)
        x, y, a = bezier(p0, p1, p2, p3, t)
        s += hoja_svg(x, y, a + (50 if i % 2 else -50), float(rng.uniform(.7, 1.15)))
    for (t, r, col) in flores:
        x, y, a = bezier(p0, p1, p2, p3, t)
        s += flor_svg(x, y, r, col, float(rng.uniform(0, 70)))
    for t in (.28, .52, .74):
        x, y, a = bezier(p0, p1, p2, p3, t)
        s += f'<circle cx="{x+9:.1f}" cy="{y-9:.1f}" r="5.5" fill="#f3d9a6" stroke="#c4a073" stroke-width="1"/>'
    return s


def mariposa_svg(x, y, esc, rot, c1, c2, uid):
    ala = ('<path d="M0 -3 C -26 -62 -86 -58 -74 -12 C -70 8 -30 8 0 -1 Z"/>'
           '<path d="M0 2 C -30 8 -62 22 -50 54 C -40 72 -8 44 0 8 Z"/>')
    venas = ('<path d="M-2 -4 C -24 -30 -50 -40 -66 -30 M-2 -2 C -30 -12 -54 -14 -70 -8 M-2 6 C -20 22 -38 36 -46 48" fill="none" stroke="#a67c6d" stroke-width="1.1" opacity=".75"/>')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({esc})">'
            f'<defs><linearGradient id="gm{uid}" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<g fill="url(#gm{uid})" stroke="#a67c6d" stroke-width="1.8" stroke-linejoin="round" fill-opacity=".95">{ala}</g>{venas}'
            f'<g transform="scale(-1,1)"><g fill="url(#gm{uid})" stroke="#a67c6d" stroke-width="1.8" stroke-linejoin="round" fill-opacity=".95">{ala}</g>{venas}</g>'
            f'<ellipse cx="0" cy="8" rx="4.6" ry="30" fill="#8a665a"/><path d="M0 -22 C -6 -40 -16 -46 -22 -44 M0 -22 C 6 -40 16 -46 22 -44" fill="none" stroke="#8a665a" stroke-width="1.8" stroke-linecap="round"/></g>')


def figuras_svg(x, y, esc):
    return (f'<g transform="translate({x},{y}) scale({esc})" opacity=".92"><ellipse cx="18" cy="2" rx="46" ry="6" fill="#8a7a50" opacity=".25"/>'
            '<path d="M-14 -78 L14 -78 L24 -6 L-24 -6 Z" fill="#b98f92"/><rect x="-9" y="-6" width="6" height="20" rx="3" fill="#7a5a4a"/><rect x="3" y="-6" width="6" height="20" rx="3" fill="#7a5a4a"/>'
            '<circle cx="0" cy="-92" r="13" fill="#e8c1a4"/><path d="M-14 -94 C -14 -112 14 -112 14 -92 C 10 -100 -6 -104 -14 -94 Z" fill="#6b4a3a"/>'
            '<path d="M14 -70 L40 -42" stroke="#e8c1a4" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M32 -56 L50 -56 L56 -6 L26 -6 Z" fill="#d4a98c"/><rect x="33" y="-6" width="5" height="14" rx="2.5" fill="#7a5a4a"/><rect x="44" y="-6" width="5" height="14" rx="2.5" fill="#7a5a4a"/>'
            '<circle cx="41" cy="-66" r="10" fill="#e8c1a4"/><path d="M31 -68 C 31 -82 51 -82 51 -66 C 46 -74 36 -74 31 -68 Z" fill="#6b4a3a"/></g>')


def ave_svg(x, y, esc):
    return f'<path transform="translate({x},{y}) scale({esc})" d="M0 0 q12 -12 24 0 q12 -12 24 0" fill="none" stroke="#9a7f6c" stroke-width="3.2" stroke-linecap="round"/>'


def html_pastel(d, tmp, seed):
    pal = d.get('paleta', 'amanecer')
    bg = fondo_pastel(seed, pal)
    cv2.imwrite(os.path.join(tmp, 'bg.png'), bg)
    fl = PALETAS[pal]['flores']
    f = lambda i: '#%02x%02x%02x' % fl[i % len(fl)]
    # ornamentos
    orn = ave_svg(130, 120, 1.1) + ave_svg(205, 90, .8) + ave_svg(310, 150, .7) + ave_svg(860, 70, .65)
    orn += rama_svg((820, 210), (880, 150), (960, 170), (1010, 270), [(.97, 26, f(0)), (.62, 17, f(2)), (.35, 14, f(3))], seed + 1, 6)
    orn += rama_svg((1012, 252), (1040, 330), (1036, 420), (990, 520), [(.95, 22, f(5)), (.55, 15, f(1))], seed + 2, 5)
    orn += rama_svg((150, 1010), (118, 1090), (170, 1160), (260, 1190), [(.98, 22, f(4)), (.6, 16, f(0)), (.3, 14, f(3))], seed + 3, 6)
    orn += rama_svg((300, 1125), (350, 1100), (430, 1110), (540, 1170), [(.95, 20, f(2)), (.5, 14, f(5))], seed + 4, 5)
    orn += mariposa_svg(880, 285, 1.0, 14, '#f6d6d4', '#f1e3f2', 'a') + mariposa_svg(985, 118, .55, 24, '#f6e2c6', '#f4d6dc', 'b')
    orn += mariposa_svg(205, 1190, .95, -18, '#f6d6d4', '#e6dcf4', 'c') + mariposa_svg(95, 690, .38, 22, '#f6d2c0', '#f8ead4', 'd')
    fig = figuras_svg(d.get('fx', 842), d.get('fy', 1118), d.get('fe', .78))
    parrafos = ''.join(f'<p>{p}</p>' for p in d['texto'])
    return f"""<!doctype html><meta charset="utf-8"><style>{FUENTES}
body{{background:#f3dcc8}}
.bg{{left:0;top:0;width:{W}px;height:{H}px}}
.card{{position:absolute;left:132px;top:196px;width:816px;height:{d.get('alto',800)}px;border-radius:40px;background:linear-gradient(160deg,rgba(255,254,249,.86),rgba(255,248,238,.70));
 border:3px solid rgba(255,255,255,.92);box-shadow:0 22px 56px rgba(122,84,92,.30),inset 0 0 0 2px rgba(214,190,176,.45);display:flex;flex-direction:column;justify-content:center;align-items:center;padding:60px 60px 58px}}
.card:before{{content:"";position:absolute;left:-3px;top:-3px;width:118px;height:118px;border-top-left-radius:40px;background:linear-gradient(135deg,#fffdf8 0 44%,#eadbcb 52%,rgba(0,0,0,0) 53%);filter:drop-shadow(5px 5px 6px rgba(120,86,74,.34))}}
.card:after{{content:"";position:absolute;right:-3px;bottom:-3px;width:110px;height:110px;border-bottom-right-radius:40px;background:linear-gradient(315deg,#fffdf8 0 40%,#e9d9c8 50%,rgba(0,0,0,0) 51%);filter:drop-shadow(-4px -4px 6px rgba(120,86,74,.26))}}
.card p{{font-family:Lora;font-weight:400;font-size:{d.get('fs',66)}px;line-height:1.26;color:{TINTA};text-align:center;text-wrap:balance}}
.card p+p{{margin-top:46px}}
.card em{{font-style:italic;font-weight:500;color:#9b5f0f}}
.firma{{position:absolute;left:0;right:0;bottom:46px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:30px;color:#8a6a5c;letter-spacing:.4px}}
svg.o{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}</style>
<img class="bg" src="bg.png"><svg class="o" viewBox="0 0 {W} {H}">{fig}</svg>
<div class="card">{parrafos}<div class="firma">— Esencia de Hoy —</div></div>
<svg class="o" viewBox="0 0 {W} {H}">{orn}</svg>"""


# ───────────────────────── T2 · lista ─────────────────────────
FONDOS_ICONO = ['#fde3cf', '#fbefc4', '#e6def5', '#dcebd2', '#fcd9d9', '#d9e9f3']


def html_lista(d, tmp, seed):
    celdas = ''
    for i, (ic, t, s) in enumerate(d['items']):
        celdas += (f'<div class="c"><div class="ck"></div><div class="ic" style="background:{FONDOS_ICONO[i % 6]}">{icono(ic, 74, TINTA, 2.1)}</div>'
                   f'<div class="tx"><b>{t}</b><span>{s}</span></div></div>')
    t1, t2 = d['titulo']
    f1, f2 = d.get('f1', 96), d.get('f2', 140)
    y_ul = 54 + (f1 + f2) * 0.98 + 30
    y_sub = y_ul + 26
    gtop = y_sub + 74
    ch = (H - 34 - 72 - 24 - gtop - 2 * 18) / 3
    return f"""<!doctype html><meta charset="utf-8"><style>{FUENTES}
body{{background:#fbf5e5}}
.fx{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
h1{{position:absolute;left:0;right:0;top:54px;text-align:center;font-family:Fredoka;font-weight:700;color:#1c1714;text-transform:uppercase;line-height:.98}}
h1 .a{{display:block;font-size:{f1}px;letter-spacing:1px}}
h1 .b{{display:block;font-size:{f2}px;letter-spacing:1px;position:relative}}
.sub{{position:absolute;left:0;right:0;top:{y_sub:.0f}px;text-align:center;font-family:Fredoka;font-weight:600;font-size:36px;color:#8a5a0c}}
.g{{position:absolute;left:46px;right:46px;top:{gtop:.0f}px;display:grid;grid-template-columns:1fr 1fr;gap:18px 18px}}
.c{{position:relative;height:{ch:.0f}px;border:5px solid #1c1714;border-radius:34px;background:#fffdf6;display:flex;align-items:center;padding:0 22px 0 24px;gap:20px}}
.ck{{position:absolute;right:18px;top:16px;width:32px;height:32px;border:4.5px solid #1c1714;border-radius:9px;background:#fff}}
.ic{{flex:0 0 128px;height:128px;border-radius:50%;border:4px solid #1c1714;display:flex;align-items:center;justify-content:center}}
.ic svg{{width:78px;height:78px}}
.tx{{display:flex;flex-direction:column;gap:8px;padding-top:6px;padding-right:30px}}
.tx b{{font-family:Fredoka;font-weight:600;font-size:{d.get('fb',41)}px;line-height:1.05;color:#1c1714}}
.tx span{{font-family:Fredoka;font-weight:400;font-size:{d.get('fs',27)}px;line-height:1.1;color:#5d4b3d}}
.pie{{position:absolute;left:46px;right:46px;bottom:34px;height:72px;display:flex;align-items:center;justify-content:space-between;font-family:Fredoka;font-weight:600;font-size:34px;color:#1c1714}}
.pie .l{{display:flex;align-items:center;gap:14px}}
.pie .l svg{{width:40px;height:40px}}
.pie .m{{font-family:Lora;font-style:italic;font-weight:500;font-size:31px;color:#7a5a4a}}</style>
<svg class="fx" viewBox="0 0 {W} {H}"><circle cx="40" cy="30" r="190" fill="#f7e3a6" opacity=".55"/><circle cx="1050" cy="20" r="170" fill="#f9d6c0" opacity=".5"/><circle cx="1040" cy="1340" r="200" fill="#e3dcf2" opacity=".55"/>
<path d="M{W*.2:.0f} {y_ul:.0f} q{W*.3:.0f} 22 {W*.6:.0f} 0" stroke="{OCRE}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".95"/></svg>
<h1><span class="a">{t1}</span><span class="b">{t2}</span></h1>
<div class="sub">{d.get('sub','')}</div>
<div class="g">{celdas}</div>
<div class="pie"><div class="l">{icono('bookmark', 40, TINTA, 2.6)}Guárdalo{icono('share-2', 40, TINTA, 2.6)}Compártelo</div><div class="m">Esencia de Hoy</div></div>"""


# ───────────────────────── T3 · acuarela ─────────────────────────
def pintar(ruta, w, h, cy, rng, cx=.5):
    """Convierte una escena propia en una pintura de acuarela (BGR uint8, w x h).
    El efecto se aplica a la resolución original y después se amplía, para que las caras no se deshagan."""
    a = cv2.imread(os.path.join(RAIZ, ruta))
    ah, aw = a.shape[:2]
    s = max(w / aw, h / ah)
    cw, ch = min(aw, round(w / s)), min(ah, round(h / s))
    x0 = int((aw - cw) * cx); y0 = int((ah - ch) * cy)
    nat = a[y0:y0 + ch, x0:x0 + cw].copy()
    m = cv2.pyrMeanShiftFiltering(nat, 7, 17)
    m = cv2.bilateralFilter(m, 7, 35, 7)
    hsv = cv2.cvtColor(m, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.16, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * 1.04 + 8, 0, 255)
    m = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    up = cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC)
    org = cv2.resize(nat, (w, h), interpolation=cv2.INTER_CUBIC)
    up = cv2.GaussianBlur(up, (0, 0), 0.8)
    f = up.astype(np.float32) / 255
    g = cv2.GaussianBlur(cv2.cvtColor(org, cv2.COLOR_BGR2GRAY), (0, 0), 1.6)
    ed = cv2.Canny(g, 22, 66)
    ed = cv2.GaussianBlur(ed, (0, 0), 1.1).astype(np.float32) / 255
    f = np.clip(f * (1 + 0.05 * ruido(rng, h, w, 34)[..., None]), 0, 1)                  # pigmento desigual
    gr = cv2.GaussianBlur(cv2.cvtColor((f * 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 2.4).astype(np.float32)
    lap = np.abs(cv2.Laplacian(gr, cv2.CV_32F, ksize=3)); lap = cv2.GaussianBlur(lap, (0, 0), 1.4); lap = np.clip(lap / (lap.max() + 1e-6) * 3, 0, 1)
    f = f * (1 - 0.16 * lap[..., None])                                                  # pigmento acumulado en los bordes
    f = f * (1 - 0.30 * ed[..., None]) + np.array([.10, .15, .24])[None, None, :] * 0.30 * ed[..., None]   # línea de tinta
    f = np.clip(f * (1 + 0.016 * ruido(rng, h, w, 1.1)[..., None]), 0, 1)
    return (f * 255).astype(np.uint8)


def html_acuarela(d, tmp, seed):
    rng = np.random.default_rng(seed)
    mx = d.get('margen', 64)                      # margen lateral de la pintura
    y_p = d.get('ypin', 340)
    pw, ph = W - 2 * mx, (1206 if d.get('pie') else 1262) - y_p
    y_p = d.get('ypin', 340)
    pin = pintar(d['escena'], pw, ph, d.get('cy', .3), rng, d.get('cx', .5))
    # borde de acuarela mojada: el color se disuelve en el papel con un contorno irregular y suave
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    dist = np.minimum(np.minimum(xx, pw - 1 - xx), np.minimum(yy, ph - 1 - yy))
    n1 = ruido(rng, ph, pw, 22); n2 = ruido(rng, ph, pw, 8)
    alfa = np.clip((dist + 11 * n1 + 2.5 * n2 - 12) / 46, 0, 1)
    alfa = cv2.GaussianBlur(alfa, (0, 0), 1.6)
    # el borde de la pintura se oscurece un poco (pigmento que se acumula al secar)
    oscuro = np.clip(1 - np.abs(alfa - 0.55) * 2.2, 0, 1) * 0.10
    pin = (pin.astype(np.float32) * (1 - oscuro[..., None])).astype(np.uint8)
    rgba = np.dstack([cv2.cvtColor(pin, cv2.COLOR_BGR2RGB), (alfa * 255).astype(np.uint8)])
    Image.fromarray(rgba, 'RGBA').save(os.path.join(tmp, 'pin.png'))
    # papel y manchas amarillas de acuarela en las esquinas
    pap = papel_textura(seed + 5, (206, 232, 246))
    for (cx, cy, r, col, al) in [(40, 40, 230, (60, 190, 245), .55), (1050, 30, 210, (70, 200, 248), .5), (1030, 1300, 150, (80, 205, 248), .30), (40, 1320, 120, (90, 205, 246), .26)]:
        capa = np.zeros((H, W), np.float32); cv2.circle(capa, (cx, cy), r, 1.0, -1)
        capa = cv2.GaussianBlur(capa, (0, 0), 40) * ruido_pos(rng, H, W) * al
        pap = pap * (1 - capa[..., None]) + (np.array(col, np.float32) / 255)[None, None, :] * capa[..., None]
    cv2.imwrite(os.path.join(tmp, 'papel.jpg'), (np.clip(pap, 0, 1) * 255).astype(np.uint8))
    tit = d['titulo']
    pie = d.get('pie')
    pie_html = f'<div class="pie">{pie}</div>' if pie else ''
    return f"""<!doctype html><meta charset="utf-8"><style>{FUENTES}
body{{background:{PAPEL}}}
.pa{{left:0;top:0;width:{W}px;height:{H}px}}
.pin{{left:{mx}px;top:{y_p}px;width:{pw}px;height:{ph}px}}
h1{{position:absolute;left:44px;right:44px;top:{d.get('ttop',60)}px;text-align:center;font-family:Kalam;font-weight:700;font-size:{d.get('fs',76)}px;line-height:1.1;color:#1a1410;text-transform:uppercase;text-wrap:balance}}
h1 b{{color:{OCRE};font-weight:700}}
.pie{{position:absolute;left:60px;right:60px;bottom:{d.get('pieb',78)}px;text-align:center;font-family:Kalam;font-weight:700;font-size:44px;color:{OCRE}}}
.marca{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:31px;color:#7a5a4a}}</style>
<img class="pa" src="papel.jpg"><img class="pin" src="pin.png">
<h1>{tit}</h1>{pie_html}<div class="marca">Esencia de Hoy</div>"""


def ruido_pos(rng, h, w):
    n = ruido(rng, h, w, 38)
    return np.clip(1 + 0.55 * n, 0.2, 1.8)


# ───────────────────────── piezas ─────────────────────────
PIEZAS = {
    # T1 pastel
    'V01': dict(t='pastel', paleta='amanecer', alto=800, fs=70, texto=['Nadie nace sabiendo criar.', 'Se aprende con cada error, cada abrazo y cada <em>«lo intento de nuevo»</em>.']),
    'V02': dict(t='pastel', paleta='lila', alto=740, fs=70, texto=['Hay días en que criar es puro <em>cansancio</em>…', 'y noches en que un <em>«te quiero»</em> lo compensa todo.']),
    'V03': dict(t='pastel', paleta='dorado', alto=860, fs=64, texto=['Que el año que viene haya más <em>abrazos</em> que prisas,', 'más <em>risas</em> que pantallas', 'y más <em>tardes juntos</em>.']),
    'V04': dict(t='pastel', paleta='menta', alto=690, fs=78, texto=['Criar es amar a alguien mientras todavía estás <em>aprendiendo</em> cómo se hace.']),
    # T2 lista
    'V05': dict(t='lista', titulo=('COSAS QUE PASAN EN', 'CASAS CON NIÑOS'), f1=70, f2=84, ul=296, sub='¿A cuántas les pones check?', subtop=326, gtop=420, ch=262, fb=38, fs=26, items=[
        ('toy-brick', 'Pisar un juguete a oscuras', 'Siempre el más pequeño'), ('coffee', 'Un café que se enfría tres veces', 'Y se toma frío igual'),
        ('clock', '«Cinco minutitos más»', 'Nunca son cinco'), ('volume-x', 'Pedir silencio…', 'y escuchar aún más ruido'),
        ('footprints', 'Buscar un zapato 10 minutos', 'Estaba en la sala'), ('smartphone', '40 fotos de la misma risa', 'Y ninguna se borra')]),
    'V06': dict(t='lista', fb=43, fs=29, titulo=('ANTES DE LA', 'PANTALLA…'), f1=96, f2=150, ul=330, sub='Ideas para probar en casa', gtop=436, items=[
        ('bed-double', 'Cama hecha', 'Empieza el día con orden'), ('pencil', 'Tarea lista', 'Primero lo importante'),
        ('book-open', '10 minutos de lectura', 'Un cuento o un capítulo'), ('palette', 'Algo creativo', 'Dibujar, armar, inventar'),
        ('brush-cleaning', 'Ayudar en casa', 'Un quehacer pequeño'), ('bike', 'Salir a jugar', 'Aire libre y movimiento')]),
    'V07': dict(t='lista', fb=43, fs=29, titulo=('EN ESTA', 'CASA…'), f1=100, f2=170, ul=336, sub='Reglas que valen más que un cartel', subtop=372, gtop=444, items=[
        ('handshake', 'Se pide perdón', 'Los grandes también'), ('ear', 'Se escucha sin gritar', 'Primero se entiende'),
        ('heart', 'Se dice gracias', 'Por lo grande y lo pequeño'), ('puzzle', 'Equivocarse está permitido', 'Así se aprende'),
        ('hand-helping', 'Se ayuda', 'Entre todos pesa menos'), ('hand-heart', 'Se abraza', 'Sin motivo también')]),
    'V08': dict(t='lista', fb=43, fs=29, titulo=('ANTES DE', 'DORMIR…'), f1=96, f2=160, ul=336, sub='Una rutina corta que se recuerda', subtop=374, gtop=446, items=[
        ('shirt', 'Pijama lista', 'Cómoda y calentita'), ('toothbrush', 'Dientes limpios', 'Dos minutos, sin prisa'),
        ('book-open', 'Un cuento', 'O dos, si se puede'), ('sparkles', 'Tres cosas buenas', 'Del día que termina'),
        ('lamp', 'Luz bajita', 'Para que llegue el sueño'), ('hand-heart', 'Un abrazo largo', 'El mejor cierre')]),
    # T3 acuarela
    'V09': dict(t='acuarela', ypin=340, escena='img/hero-b20.jpg', cy=.05, titulo='Los hijos no piden un <b>tiempo</b> perfecto.<br>Piden <b>tiempo</b>.', fs=78),
    'V10': dict(t='acuarela', ypin=340, escena='img/crianza-escena-conversacion.jpg', cy=.35, titulo='Escuchar sin interrumpir también es una forma de <b>abrazar</b>.', fs=74),
    'V11': dict(t='acuarela', ypin=300, escena='img/crianza-escena-actividad.jpg', cy=.3, titulo='Las mejores tardes no se planean: <b>se juegan</b>.', fs=80),
    'V12': dict(t='acuarela', ypin=372, escena='img/crianza-escena-enojo.jpg', cy=.4, titulo='Detrás de cada berrinche hay una <b>emoción</b> que aún no tiene palabras.', fs=72),
    'V13': dict(t='acuarela', ypin=330, escena='img/hero-ct.jpg', cy=.25, titulo='Si pudieras volver a <b>un solo momento</b> de tu infancia, ¿cuál sería?', fs=72, pie='Cuéntalo en los comentarios'),
    'V14': dict(t='acuarela', ypin=340, escena='img/hero-e10.jpg', cy=.35, titulo='¿Qué frase repetían tus papás que <b>todavía recuerdas</b>?', fs=76, pie='Escríbela en los comentarios'),
}
GEN = {'pastel': html_pastel, 'lista': html_lista, 'acuarela': html_acuarela}


def hacer(pid):
    d = PIEZAS[pid]
    seed = int(pid[1:]) * 17 + 3
    out = os.path.join(RAIZ, 'contenido', 'media', pid)
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        html = GEN[d['t']](d, tmp, seed)
        png = chrome(html, tmp)
        Image.open(png).convert('RGB').save(os.path.join(out, 'post.jpg'), quality=92, subsampling=0)
    historia(os.path.join(out, 'post.jpg'), os.path.join(out, 'story.jpg'), 0.97 if d['t'] != 'acuarela' else 0.9)
    print('ok', pid)


if __name__ == '__main__':
    ids = [a for a in sys.argv[1:] if a in PIEZAS] or list(PIEZAS)
    for i in ids:
        hacer(i)
