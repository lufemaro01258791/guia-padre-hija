# -*- coding: utf-8 -*-
"""Piezas comunes: colores, fuentes, ajuste de texto, notas tipo post-it y pie de marca."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

B = os.path.dirname(os.path.abspath(__file__)) + '/'
GF = '/usr/share/fonts/truetype/google-fonts/ofl/'
PATH = {
    'B': GF + 'bitter/Bitter[wght].ttf',
    'BI': GF + 'bitter/Bitter-Italic[wght].ttf',
    'S': GF + 'sourcesans3/SourceSans3[wght].ttf',
}

NIGHT = (11, 27, 63)
NIGHT2 = (7, 18, 43)
NAVY = (18, 41, 91)
PAPER = (246, 247, 250)
GOLD = (201, 154, 27)
GOLD_D = (143, 106, 14)
BUTTER = (252, 231, 154)
SKY = (207, 226, 246)
INK = (23, 32, 58)
MUTED = (86, 96, 119)
WHITE = (255, 255, 255)

PRODUCT = 'Criar a mi hija siendo padre soltero'   # nombre del producto: solo para cobros y WhatsApp, no se muestra en las piezas
MARCA = 'Guía para papás que crían a una hija'      # lo que se ve en imágenes, carruseles y reels
WA_SHOW = '311 708 2179'

_fc = {}


def font(fam, size, w):
    k = (fam, size, w)
    if k not in _fc:
        f = ImageFont.truetype(PATH[fam], size)
        f.set_variation_by_axes([w])
        _fc[k] = f
    return _fc[k]


def wrap(text, f, maxw):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= maxw:
                cur = t
            else:
                if cur:
                    out.append(cur)
                cur = w
        out.append(cur)
    return out


def bwrap(text, f, maxw):
    """wrap sin palabra huérfana en la última línea"""
    L = wrap(text, f, maxw)
    if len(L) > 1 and len(L[-1].split()) == 1:
        for k in range(1, 16):
            L2 = wrap(text, f, maxw - k * 18)
            if len(L2) == len(L) and len(L2[-1].split()) > 1:
                return L2
    return L


def fit(text, fam, w, maxw, maxh, smax, smin, lh=1.2, maxlines=99):
    for s in range(smax, smin - 1, -2):
        f = font(fam, s, w)
        L = bwrap(text, f, maxw)
        if len(L) * s * lh <= maxh and len(L) <= maxlines:
            return f, L, s
    f = font(fam, smin, w)
    return f, bwrap(text, f, maxw), smin


def draw_lines(d, lines, f, x, y, fill, size, lh=1.2, align='left', maxw=None):
    for ln in lines:
        if align == 'center':
            xx = x - f.getlength(ln) / 2
        else:
            xx = x
        d.text((xx, y), ln, font=f, fill=fill)
        y += size * lh
    return y


def shadowed(layer_rect, blur=16, dy=14, alpha=120, m=60):
    """crea lienzo RGBA con sombra para un rectángulo (w,h)"""
    w, h = layer_rect
    cv = Image.new('RGBA', (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([m, m + dy, m + w, m + dy + h], fill=(0, 0, 0, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    cv.alpha_composite(sh)
    return cv, m


def note(w, body, label=None, bg=BUTTER, rot=0.0, fam='B', wt=800, smax=88, smin=40,
         maxlines=4, sub=None, sub_size=40, pad=46, label_col=None, body_col=NIGHT, tape=True,
         fixed_h=None, lh=1.2, align='left'):
    """Post-it con etiqueta, texto y subtexto opcional. Devuelve capa RGBA rotada."""
    label_col = label_col or (65, 80, 122)
    inner = w - 2 * pad
    lab_h = 0
    if label:
        lab_h = 46
    maxh = (fixed_h - 2 * pad - lab_h) if fixed_h else 10 ** 6
    f, L, s = fit(body, fam, wt, inner, maxh, smax, smin, lh=lh, maxlines=maxlines)
    body_h = len(L) * s * lh
    sub_lines = []
    sub_h = 0
    if sub:
        fs = font('S', sub_size, 500)
        sub_lines = bwrap(sub, fs, inner)
        sub_h = 24 + len(sub_lines) * sub_size * 1.28
    h = fixed_h or int(pad + lab_h + body_h + sub_h + pad - 6)
    cv, m = shadowed((w, h))
    d = ImageDraw.Draw(cv)
    d.rectangle([m, m, m + w, m + h], fill=bg)
    y = m + pad - 4
    if label:
        d.text((m + pad, y), label, font=font('S', 32, 700), fill=label_col)
        y += lab_h
    xx = m + pad if align == 'left' else m + w / 2
    y = draw_lines(d, L, f, xx, y, body_col, s, lh, align=align)
    if sub_lines:
        y += 24
        fs = font('S', sub_size, 500)
        draw_lines(d, sub_lines, fs, m + pad, y, (47, 58, 92), sub_size, 1.28)
    if tape:
        t = Image.new('RGBA', (170, 46), (255, 255, 255, 105))
        t = t.rotate(-3, expand=True, resample=Image.BICUBIC)
        cv.alpha_composite(t, (m + w // 2 - 85, m - 26))
    if rot:
        cv = cv.rotate(rot, expand=True, resample=Image.BICUBIC)
    return cv, h


def paste_c(im, layer, cx, top=None, cy=None):
    x = int(cx - layer.width / 2)
    y = int(top) if top is not None else int(cy - layer.height / 2)
    im.paste(layer, (x, y), layer)
    return y


_cover = None


def cover(width):
    global _cover
    if _cover is None:
        _cover = Image.open(B + 'assets/guia-neutra.png').convert('RGB')
    return _cover.resize((width, int(_cover.height * width / _cover.width)), Image.LANCZOS)


def cover_layer(width):
    c = cover(width).convert('RGBA')
    cv, m = shadowed((c.width, c.height), blur=18, dy=18, alpha=150)
    cv.paste(c, (m, m))
    return cv


def vgrad(W, H, top=NIGHT, bot=NAVY):
    im = Image.new('RGB', (W, H), top)
    px = ImageDraw.Draw(im)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t * 0.55) for i in range(3))
        px.line([(0, y), (W, y)], fill=c)
    return im


def brand_footer(im, y0, sub=None, thumb=True):
    """Barra de marca: portada pequeña + nombre del producto + WhatsApp."""
    W = im.width
    h = 170
    d = ImageDraw.Draw(im)
    d.rectangle([0, y0, W, y0 + h], fill=NIGHT2)
    d.rectangle([0, y0, W, y0 + 5], fill=GOLD)
    x = 60
    if thumb:
        c = cover(96)
        im.paste(c, (60, y0 + 22))
        x = 190
    d.text((x, y0 + 34), MARCA, font=font('B', 38, 700), fill=GOLD)
    d.text((x, y0 + 90), sub or ('Guía de 68 páginas + 5 bonos · WhatsApp ' + WA_SHOW),
           font=font('S', 31, 600), fill=SKY)
    return y0 + h


def tag_line(im, text, y, col=SKY, size=32, wt=600, x=None, center=False):
    d = ImageDraw.Draw(im)
    f = font('S', size, wt)
    if center:
        x = im.width / 2 - f.getlength(text) / 2
    d.text((x if x is not None else 70, y), text, font=f, fill=col)


def check_icon(d, x, y, r=28, fill=GOLD, mark=NAVY):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill)
    d.line([(x + r * 0.55, y + r * 1.02), (x + r * 0.9, y + r * 1.38), (x + r * 1.5, y + r * 0.68)],
           fill=mark, width=7, joint='curve')
