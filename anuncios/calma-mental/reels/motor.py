# -*- coding: utf-8 -*-
"""Motor de reels de Calma Mental (9:16, 1080x1920, 30 fps). Dibuja todo con código: fondo nocturno, texto, páginas reales de la guía,
círculo que respira y tarjeta final. El sonido sale de audio_reels.py. Lo usan reels.py (contenido) y render_todo.py."""
import os, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
W, H, FPS = 1080, 1920, 30
BLANCO = (255, 255, 255); AMAR = (242, 183, 5); CLARO = (207, 214, 255); NAVY = (16, 22, 58); TENUE = (154, 163, 214)
LORA_B, LORA, LORA_I = 'lora-latin-700-normal', 'lora-latin-400-normal', 'lora-latin-500-italic'
FUND = 0.3


@functools.lru_cache(maxsize=None)
def F(nombre, size):
    return ImageFont.truetype(os.path.join(AQUI, 'ttf', nombre + '.ttf'), size)


def _fondo():
    import random
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top = np.array([8, 12, 38], np.float32); mid = np.array([26, 34, 84], np.float32); bot = np.array([8, 12, 34], np.float32)
    a = np.where(y < .45, top + (mid - top) * (y / .45), mid + (bot - mid) * ((y - .45) / .55))
    img = np.repeat(a, W, axis=1).astype(np.uint8)
    rnd = random.Random(5)
    for _ in range(90):
        x, yy = rnd.randint(10, W - 10), rnd.randint(10, H - 10); r = rnd.choice([1, 1, 2]); v = rnd.choice([120, 170, 230])
        cv2.circle(img, (x, yy), r, (v, v, v), -1, cv2.LINE_AA)
    return img


FONDO = _fondo()


# ---------- texto
def linea(d, partes, y, size, nombre=LORA_B, sombra=True, maxw=980, x_centro=W / 2):
    """Una línea centrada con partes de colores [(texto, color)]. Si no cabe, baja el tamaño."""
    f = F(nombre, size)
    while sum(d.textlength(t, font=f) for t, _ in partes) > maxw and size > 24:
        size -= 2; f = F(nombre, size)
    w = sum(d.textlength(t, font=f) for t, _ in partes); x = x_centro - w / 2
    for t, c in partes:
        if sombra: d.text((x + 2, y + 3), t, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), t, font=f, fill=tuple(c) + (255,)); x += d.textlength(t, font=f)
    return size


def bloque(d, lineas, y, size, nombre=LORA_B, paso=1.2, sombra=True, maxw=980):
    """Varias líneas [[(texto,color),...], ...] una debajo de otra; devuelve la y final."""
    for ln in lineas:
        if isinstance(ln, tuple): ln = [ln]
        s = linea(d, ln, y, size, nombre, sombra, maxw)
        y += int(max(s, 1) * paso)
    return y


def envolver(d, texto, nombre, size, maxw):
    f = F(nombre, size); out = []; actual = ''
    for p in texto.split():
        prueba = (actual + ' ' + p).strip()
        if d.textlength(prueba, font=f) <= maxw: actual = prueba
        else: out.append(actual); actual = p
    if actual: out.append(actual)
    return out


def capa(fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d); return np.asarray(im)


def sobre(base, ov, alpha=1.0):
    a = (ov[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    return (base.astype(np.float32) * (1 - a) + ov[:, :, :3].astype(np.float32) * a).astype(np.uint8)


def mezcla(a, b, t): return cv2.addWeighted(a, 1 - t, b, t, 0)


def suave(u):
    u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)


# ---------- escenas: cada una es (duración, función(t) -> cuadro RGB uint8)
def esc_texto(dur, bloques, fade=0.4):
    """bloques: lista de (lineas, y, size[, nombre]). Fondo nocturno con texto que aparece suavemente."""
    def f(d):
        for b in bloques:
            lineas, y, size = b[:3]; nombre = b[3] if len(b) > 3 else LORA_B
            bloque(d, lineas, y, size, nombre, sombra=(nombre != LORA))
    ov = capa(f); fin = sobre(FONDO, ov, 1.0)
    return (dur, lambda t: sobre(FONDO, ov, t / fade) if t < fade else fin)


def _pagina_compuesta(ruta, arriba, abajo, alto=1030, ancho_max=800):
    im = Image.open(os.path.join(RAIZ, ruta)).convert('RGB')
    esc = min(alto / im.height, ancho_max / im.width); im = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
    pw, ph = im.size; px, py = (W - pw) // 2, 560 - 0 + (alto - ph) // 2 - 40
    base = Image.fromarray(FONDO).convert('RGBA')
    sombra = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sombra)
    sd.rounded_rectangle((px, py + 22, px + pw, py + ph + 22), radius=26, fill=(0, 0, 0, 150))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(26)))
    mask = Image.new('L', (pw, ph), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw, ph), radius=26, fill=255)
    base.paste(im, (px, py), mask)
    d = ImageDraw.Draw(base)
    bloque(d, arriba, 170, 62, paso=1.18)
    bloque(d, abajo, py + ph + 70, 46, LORA, paso=1.3, sombra=False)
    return np.asarray(base.convert('RGB'))


def _zoom(cuadro, z):
    h = int(H / z); w = int(W / z); y0 = int((H - h) * 0.45); x0 = (W - w) // 2
    return cv2.resize(cuadro[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_LINEAR)


def esc_pagina(dur, ruta, arriba, abajo, z0=1.0, z1=1.05, fade=0.4):
    """Una página real de la guía sobre el fondo nocturno, con texto arriba y abajo y un acercamiento lento."""
    comp = _pagina_compuesta(ruta, arriba, abajo)
    def f(t):
        fr = _zoom(comp, z0 + (z1 - z0) * (t / dur))
        return mezcla(FONDO, fr, t / fade) if t < fade else fr
    return (dur, f)


def esc_imagen(dur, ruta, z0=1.0, z1=1.04, fade=0.3):
    """Imagen vertical ya hecha (por ejemplo la de venta) a pantalla completa con un acercamiento lento."""
    im = cv2.cvtColor(cv2.imread(os.path.join(RAIZ, ruta)), cv2.COLOR_BGR2RGB)
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA) if im.shape[:2] != (H, W) else im
    def f(t):
        fr = _zoom(im, z0 + (z1 - z0) * (t / dur))
        return mezcla(FONDO, fr, t / fade) if t < fade else fr
    return (dur, f)


def esc_pasos(dur, titulo, pasos):
    """Los pasos del ejercicio van apareciendo uno por uno y se quedan (los anteriores un poco más tenues)."""
    por = dur / len(pasos); capas = []
    for i, p in enumerate(pasos):
        def f(d, i=i, p=p):
            ys = 520 + i * 310
            d.ellipse((110, ys, 110 + 110, ys + 110), fill=AMAR + (255,))
            n = str(i + 1); ff = F(LORA_B, 66); d.text((165 - d.textlength(n, font=ff) / 2, ys + 18), n, font=ff, fill=NAVY + (255,))
            lns = envolver(d, p, LORA_B, 58, 700); yy = ys + 55 - len(lns) * 34
            for ln in lns:
                d.text((262, yy + 3), ln, font=F(LORA_B, 58), fill=(0, 0, 0, 120)); d.text((260, yy), ln, font=F(LORA_B, 58), fill=BLANCO + (255,)); yy += 72
        capas.append(capa(f))
    cab = capa(lambda d: bloque(d, [[(titulo, AMAR)]], 250, 64, LORA_I, sombra=False))
    def fn(t):
        k = min(int(t / por), len(pasos) - 1); fr = sobre(FONDO, cab, min(1, t / 0.4))
        for i in range(k + 1):
            a = min(1, (t - i * por) / 0.4) * (1.0 if i == k else 0.55); fr = sobre(fr, capas[i], a)
        return fr
    return (dur, fn)


def esc_numeros(dur, cabecera, filas, pie=None):
    """Filas (número grande, texto) que aparecen una tras otra: «10 ejercicios…», «24 tarjetas…»."""
    ov = []
    for i, (n, tx) in enumerate(filas):
        def f(d, i=i, n=n, tx=tx):
            y = 640 + i * 205
            ff = F(LORA_B, 128); w = d.textlength(n, font=ff); d.text((300 - w + 2, y + 3), n, font=ff, fill=(0, 0, 0, 150)); d.text((300 - w, y), n, font=ff, fill=AMAR + (255,))
            lns = envolver(d, tx, LORA, 46, 690); yy = y + 62 - (len(lns) - 1) * 28
            for ln in lns: d.text((345, yy), ln, font=F(LORA, 46), fill=BLANCO + (255,)); yy += 56
        ov.append(capa(f))
    cab = capa(lambda d: (bloque(d, cabecera, 330, 72), pie and linea(d, [(pie, CLARO)], 1560, 40, LORA, sombra=False, maxw=1000)))
    paso = (dur - 0.6) / (len(filas) + 0.5)
    def fn(t):
        fr = sobre(FONDO, cab, min(1, t / 0.4))
        for i in range(len(filas)):
            a = min(1, max(0, (t - 0.5 - i * paso) / 0.4))
            if a > 0: fr = sobre(fr, ov[i], a)
        return fr
    return (dur, fn)


# ---------- círculo que guía el ejercicio
CX, CY, REG = 540, 1000, 540
_yy, _xx = np.mgrid[0:2 * REG, 0:2 * REG].astype(np.float32); DIST = np.hypot(_xx - REG, _yy - REG)
PALETAS = {'frio': ((130, 145, 255), (244, 244, 255), (150, 165, 246)), 'calido': ((255, 190, 110), (255, 246, 226), (250, 190, 110))}


def circulo(base, R, paleta='frio'):
    halo, c0, c1 = [np.array(c, np.float32) for c in PALETAS[paleta]]
    out = base.copy(); y0, x0 = CY - REG, CX - REG
    reg = out[y0:y0 + 2 * REG, x0:x0 + 2 * REG].astype(np.float32)
    g = np.clip(np.exp(-((DIST - R) / 55.0) ** 2), 0, 1) * (DIST > R) * 0.5
    reg = reg * (1 - g[..., None]) + halo * g[..., None]
    disc = np.clip((R - DIST) / 2.0 + 0.5, 0, 1); k = np.clip(DIST / max(R, 1), 0, 1)[..., None]
    reg = reg * (1 - disc[..., None]) + (c0 * (1 - k) + c1 * k) * disc[..., None]
    out[y0:y0 + 2 * REG, x0:x0 + 2 * REG] = np.clip(reg, 0, 255).astype(np.uint8); return out


def esc_guiado(segs, pie=None, paleta='frio', aviso=True):
    """segs: lista de dict(dur, r0, r1, titulo, sub, num=None|int|'cuenta', aire='sube'|'baja'|None, cuenco=Hz|None).
    Devuelve (duración, función, eventos de sonido con tiempos relativos a la escena)."""
    ini = []; a = 0
    for s in segs: ini.append(a); a += s['dur']
    total = a; cache = {}
    def texto(k, n):
        if (k, n) in cache: return cache[(k, n)]
        s = segs[k]
        def f(d):
            linea(d, [(s['titulo'], BLANCO)], 360, 118, maxw=960)
            if s.get('sub'): linea(d, [(s['sub'], CLARO)], 505, 52, LORA, sombra=False, maxw=960)
            if n is not None:
                ff = F(LORA_B, 190); tx = str(n); d.text((CX - d.textlength(tx, font=ff) / 2, CY - 122), tx, font=ff, fill=NAVY + (255,))
            if pie: linea(d, [(pie, CLARO)], 1450, 42, LORA, sombra=False, maxw=1000)
            if aviso: linea(d, [('Si te mareas, para y respira normal.', TENUE)], 1590, 32, LORA, sombra=False, maxw=1000)
        cache[(k, n)] = capa(f); return cache[(k, n)]
    def fn(t):
        k = max(j for j in range(len(segs)) if ini[j] <= t); s = segs[k]; tl = t - ini[k]
        R = s['r0'] + (s['r1'] - s['r0']) * suave(tl / s['dur'])
        n = s.get('num'); n = (min(int(tl) + 1, 99) if n == 'cuenta' else n)
        fr = circulo(FONDO, R, paleta); return sobre(fr, texto(k, n), min(1, tl / 0.3))
    ev = [dict(t=ini[k], dur=s['dur'], aire=s.get('aire'), cuenco=s.get('cuenco')) for k, s in enumerate(segs)]
    return (total, fn, ev)


# ---------- armado y render
def armar(escenas):
    """escenas: lista de tuplas (dur, fn[, eventos]). Devuelve (lista, tiempos de inicio, eventos de sonido absolutos, total)."""
    ini = []; a = 0.0; ev = []
    for e in escenas:
        ini.append(a)
        if len(e) > 2:
            for x in e[2]: ev.append(dict(x, t=x['t'] + a))
        a += e[0]
    return ini, ev, a


def render(escenas, salida, crf=23):
    ini, ev, total = armar(escenas); n = int(round(total * FPS)); tmp = salida + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', str(crf), '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-g', '30', '-movflags', '+faststart', tmp],
                         stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; k = max(j for j in range(len(escenas)) if ini[j] <= t)
        fr = escenas[k][1](t - ini[k])
        if k + 1 < len(escenas) and t > ini[k + 1] - FUND:
            u = (t - (ini[k + 1] - FUND)) / FUND; fr = mezcla(fr, escenas[k + 1][1](0.0), min(1, u))
        if t < 0.4: fr = (fr.astype(np.float32) * (t / 0.4)).astype(np.uint8)
        if t > total - 0.5: fr = (fr.astype(np.float32) * max(0.0, (total - t) / 0.5)).astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); assert p.returncode == 0
    os.replace(tmp, salida); return total, ev
