# -*- coding: utf-8 -*-
"""Imágenes sueltas (4:5 y 9:16) y carruseles (1080x1350) en JPEG."""
import os
from PIL import Image, ImageDraw
from common import *
import content as C

W, H = 1080, 1350


# ------------------------------------------------------------------ imagen suelta
def _pair_layout(im, top, bottom, says, reply, lab1, lab2, rot1=-1.6, rot2=1.3, cx=540):
    """Dos notas (ella dice / tú puedes decir) ajustadas al espacio disponible."""
    avail = bottom - top
    for smax in (100, 92, 84, 76, 68, 60, 54):
        n1, h1 = note(900, says, label=lab1, bg=BUTTER, rot=rot1, smax=smax, smin=smax - 6 if smax > 54 else 40,
                      maxlines=4, wt=800)
        n2, h2 = note(900, reply, label=lab2, bg=SKY, rot=rot2, smax=max(smax - 22, 44), smin=40, maxlines=7, wt=700)
        total = n1.height + n2.height - 150
        if total <= avail:
            break
    y1 = top + max(0, (avail - total) // 2)
    paste_c(im, n1, cx, top=y1)
    paste_c(im, n2, cx + 6, top=y1 + n1.height - 110)
    return y1 + total


def image_frase(p, W=1080, H=1350, story=False):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    fy = H - 170 - (270 if story else 0)
    top0 = 250 if story else 92
    tag_line(im, C.LABEL_FRASES if 'lab1' not in p else 'Para papás de hijas', top0, size=38, wt=700, col=SKY, x=90)
    d.rectangle([90, top0 + 52, 90 + 90, top0 + 58], fill=GOLD)
    lab1 = p.get('lab1', 'Ella dice')
    lab2 = p.get('lab2', 'Tú puedes decir')
    reply = p['reply']
    end = _pair_layout(im, top0 + 100, fy - 90, p['says'], reply, lab1, lab2)
    brand_footer(im, fy)
    tag_line(im, 'De la guía · ' + p['fuente'], fy - 66, size=29, wt=600, col=(160, 180, 215), x=90)
    return im


def image_cita(p, W=1080, H=1350, story=False):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    fy = H - 170 - (270 if story else 0)
    top0 = 250 if story else 92
    tag_line(im, p['label'], top0, size=38, wt=700, col=SKY, x=90)
    d.rectangle([90, top0 + 52, 90 + 90, top0 + 58], fill=GOLD)
    avail = fy - (top0 + 120) - 100
    for smax in (96, 88, 80, 72, 64):
        n, h = note(900, p['title'], bg=BUTTER, rot=-1.2, smax=smax, smin=smax - 6, maxlines=7, wt=800,
                    sub=p.get('body'), sub_size=40, pad=52)
        if n.height <= avail:
            break
    paste_c(im, n, 540, top=top0 + 120 + max(0, (avail - n.height) // 2))
    brand_footer(im, fy)
    tag_line(im, 'De la guía · ' + p['fuente'], fy - 66, size=29, wt=600, col=(160, 180, 215), x=90)
    return im


# ------------------------------------------------------------------ carrusel
def _chrome(im, idx, n, fuente, dark):
    d = ImageDraw.Draw(im)
    y = H - 86
    col = (160, 180, 215) if dark else MUTED
    ft = font('S', 28, 600)
    txt = PRODUCT + ' · ' + fuente
    if ft.getlength(txt) > 800:
        txt = fuente
    if ft.getlength(txt) > 800:
        ft = font('S', 25, 600)
    d.text((70, y), txt, font=ft, fill=col)
    t = f'{idx}/{n}'
    f = font('S', 30, 700)
    d.text((W - 70 - f.getlength(t), y), t, font=f, fill=col)


def _numeral(d, n, pre, y0, size=280):
    fn = font('B', size, 800)
    bb = d.textbbox((0, 0), n, font=fn)
    y = y0
    if pre:
        d.text((90, y), pre, font=font('S', 50, 700), fill=GOLD_D)
        y += 64
    d.text((86, y - bb[1]), n, font=fn, fill=GOLD)
    return y + (bb[3] - bb[1])


def _num_h(d, n, pre, size=280):
    bb = d.textbbox((0, 0), n, font=font('B', size, 800))
    return (bb[3] - bb[1]) + (64 if pre else 0)


def s_cover(sl, p, idx, n):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    tag_line(im, sl['kicker'], 96, size=34, wt=700, col=GOLD, x=90)
    has_note = bool(sl.get('cover_note'))
    f, L, s = fit(sl['t'], 'B', 800, 900, 560 if has_note else 640, 124, 64, lh=1.1)
    fs = font('S', 46, 400)
    sub = bwrap(sl['sub'], fs, 900)
    th = len(L) * s * 1.1 + 36 + len(sub) * 58
    y = 190 if has_note else max(190, (H - 170 - th) / 2 - 70)
    y = draw_lines(d, L, f, 90, y, WHITE, s, 1.1)
    y += 36
    for ln in sub:
        d.text((90, y), ln, font=fs, fill=SKY)
        y += 58
    f2 = font('S', 38, 700)
    t = 'Desliza ›'
    py = H - 170 - 150
    d.rounded_rectangle([W - 90 - 270, py, W - 90, py + 90], radius=45, fill=GOLD)
    d.text((W - 90 - 135 - f2.getlength(t) / 2, py + 21), t, font=f2, fill=NIGHT)
    if not has_note:
        cl = cover_layer(340).rotate(7, expand=True, resample=Image.BICUBIC)
        im.paste(cl, (60, H - 170 - 400), cl)
    if has_note:
        nt, nh = note(600, sl['cover_note'], bg=BUTTER, rot=-3, smax=76, smin=56, maxlines=2, wt=800, label='Ella pregunta')
        paste_c(im, nt, 400, top=min(max(y + 40, 760), H - 170 - nt.height - 10))
    brand_footer(im, H - 170)
    return im


def s_steps(sl, p, idx, n):
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.text((90, 84), p['_short'], font=font('S', 32, 700), fill=GOLD_D)
    pre = sl.get('pre')
    f, L, s = fit(sl['t'], 'B', 800, 900, 340, 100, 58, lh=1.12)
    fb, BL, bs = fit(sl['body'], 'S', 400, 900, 220, 54, 44, lh=1.28)
    say = None
    if sl.get('say'):
        say, sh = note(900, sl['say'], label='Así suena', bg=SKY, rot=-0.8, smax=58, smin=40, maxlines=5, wt=700, fam='BI', tape=False)
    h = _num_h(d, sl['n'], pre) + 34 + len(L) * s * 1.12 + 24 + len(BL) * bs * 1.28 + ((34 + say.height - 80) if say else 0)
    y = max(160, (H - 60 - h) / 2 - 10)
    y = _numeral(d, sl['n'], pre, y) + 34
    y = draw_lines(d, L, f, 90, y, NAVY, s, 1.12) + 24
    y = draw_lines(d, BL, fb, 90, y, INK, bs, 1.28)
    if say:
        paste_c(im, say, 540, top=y + 14)
    _chrome(im, idx, n, p['fuente'], dark=False)
    return im


def s_big(sl, p, idx, n):
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.text((90, 84), p['_short'], font=font('S', 32, 700), fill=GOLD_D)
    f, L, s = fit(sl['t'], 'B', 800, 900, 420, 104, 60, lh=1.12)
    h = _num_h(d, sl['n'], None, 300) + 40 + len(L) * s * 1.12 + 40 + 84
    y = max(160, (H - 60 - h) / 2 - 10)
    y = _numeral(d, sl['n'], None, y, 300) + 40
    y = draw_lines(d, L, f, 90, y, NAVY, s, 1.12) + 36
    chip = sl['chip']
    fc = font('S', 44, 700)
    cw = int(fc.getlength(chip)) + 76
    d.rounded_rectangle([90, y, 90 + cw, y + 84], radius=42, fill=BUTTER)
    d.text((90 + 38, y + 16), chip, font=fc, fill=NIGHT)
    _chrome(im, idx, n, p['fuente'], dark=False)
    return im


def s_list(sl, p, idx, n):
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.text((90, 84), p['_short'], font=font('S', 32, 700), fill=GOLD_D)
    f, L, s = fit(sl['t'], 'B', 800, 900, 200, 76, 52, lh=1.14)
    y = draw_lines(d, L, f, 90, 150, NAVY, s, 1.14)
    y += 40
    items = sl['items']
    avail = H - 150 - y
    for sz in (52, 50, 48, 46, 44, 42, 40, 38, 36):
        fi = font('S', sz, 600)
        wrapped = [bwrap(t.replace(' → cap. ', '\u00a0→\u00a0cap.\u00a0'), fi, 790) for t in items]
        total = sum(len(w) * sz * 1.22 for w in wrapped)
        gap = (avail - total) / len(items)
        if gap >= 34:
            break
    gap = max(26, min(gap, 74 if len(items) > 3 else 110))
    for w in wrapped:
        check_icon(d, 90, int(y + 2), r=27)
        yy = y
        for ln in w:
            d.text((172, yy), ln, font=fi, fill=INK)
            yy += sz * 1.22
        y = yy + gap
    _chrome(im, idx, n, p['fuente'], dark=False)
    return im


def s_pair(sl, p, idx, n):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    tag_line(im, p['_short'], 96, size=34, wt=700, col=GOLD, x=90)
    end = _pair_layout(im, 190, H - 130, sl['says'], sl['reply'], 'Ella pregunta' if '¿' in sl['says'] else 'Ella dice', 'Tú puedes decir')
    _chrome(im, idx, n, p['fuente'], dark=True)
    return im


def s_quote(sl, p, idx, n):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    tag_line(im, p['_short'], 96, size=34, wt=700, col=GOLD, x=90)
    for smax in (92, 84, 76, 68, 60):
        nt, _ = note(900, sl['t'], label=sl.get('label'), bg=BUTTER, rot=-1.4, smax=smax, smin=smax - 6, maxlines=8, wt=800, pad=56)
        if nt.height < 900:
            break
    paste_c(im, nt, 540, cy=H / 2 - 20)
    _chrome(im, idx, n, p['fuente'], dark=True)
    return im


def s_cta(sl, p, idx, n):
    im = vgrad(W, H)
    d = ImageDraw.Draw(im)
    f, L, s = fit(sl['t'], 'B', 800, 900, 240, 74, 50, lh=1.14)
    y = draw_lines(d, L, f, 90, 110, WHITE, s, 1.14)
    fs = font('S', 42, 400)
    for ln in bwrap(sl['sub'], fs, 900):
        d.text((90, y + 12), ln, font=fs, fill=SKY)
        y += 54
    by = H - 300
    top = int(y + 60)
    avail_h = by - 50 - top
    cw = int(min(420, avail_h / 1.418))
    cv = cover_layer(cw)
    cy = top + (avail_h - cv.height + 120) // 2
    im.paste(cv, (90 - 60, cy - 60), cv)
    x2 = 90 + cw + 60
    bl = ['Guía de 68 páginas', '5 bonos para imprimir', 'Garantía de 7 días' if sl.get('offer') else 'Descarga al instante']
    fb = font('S', 40, 700)
    yy = cy + 20
    for b in bl:
        check_icon(d, x2, yy + 2, r=22)
        d.text((x2 + 60, yy), b, font=fb, fill=WHITE)
        yy += 80
    if sl.get('offer'):
        pf = font('B', 80, 800)
        d.text((x2, yy + 16), C.PRICE_TXT, font=pf, fill=GOLD)
        d.text((x2, yy + 110), 'COP · pago único', font=font('S', 34, 700), fill=SKY)
    d.rounded_rectangle([90, by, W - 90, by + 124], radius=62, fill=GOLD)
    t1 = 'Escribe GUÍA por WhatsApp'
    f1 = font('B', 48, 800)
    d.text((W / 2 - f1.getlength(t1) / 2, by + 16), t1, font=f1, fill=NIGHT)
    t2 = C.WA_SHOW
    f2 = font('S', 38, 700)
    d.text((W / 2 - f2.getlength(t2) / 2, by + 76), t2, font=f2, fill=NIGHT)
    f3 = font('S', 38, 600)
    t3 = 'o toca el link de la bio'
    d.text((W / 2 - f3.getlength(t3) / 2, by + 124 + 22), t3, font=f3, fill=SKY)
    _chrome(im, idx, n, p['fuente'], dark=True)
    return im


SL = dict(cover=s_cover, steps=s_steps, big=s_big, list=s_list, pair=s_pair, quote=s_quote, cta=s_cta)


def short_name(p):
    return p.get('kicker_short') or (p['slides'][0]['t'] if len(p['slides'][0]['t']) < 38 else p['slides'][0]['kicker'])


def carousel(p):
    p = dict(p)
    p['_short'] = p['slides'][0]['kicker']
    n = len(p['slides'])
    return [SL[sl['k']](sl, p, i + 1, n) for i, sl in enumerate(p['slides'])]


def save_jpg(im, path, q=90):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.convert('RGB').save(path, 'JPEG', quality=q, optimize=True, progressive=False, subsampling=0)


if __name__ == '__main__':
    import sys
    out = '/tmp/prueba_contenido/'
    ids = sys.argv[1:]
    for p in C.P:
        if ids and p['id'] not in ids:
            continue
        if p['kind'] == 'image':
            fn = image_frase if p['tpl'] == 'frase' else image_cita
            save_jpg(fn(p), out + p['id'] + '/post.jpg')
            save_jpg(fn(p, 1080, 1920, story=True), out + p['id'] + '/story.jpg')
        elif p['kind'] == 'carousel':
            for i, im in enumerate(carousel(p)):
                save_jpg(im, out + p['id'] + f'/slide-{i + 1}.jpg')
    print('ok')
