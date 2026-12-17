# -*- coding: utf-8 -*-
"""Reels 9:16 (1080x1920) con texto animado, hechos con PIL + ffmpeg. Sin audio útil (pista silenciosa AAC)."""
import os, subprocess, sys
from PIL import Image, ImageDraw
from common import *
import content as C

W, H, FPS = 1080, 1920, 30
SAFE_BOTTOM = 1500   # la interfaz de IG/FB tapa lo que está más abajo


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


class Item:
    def __init__(self, layer, x, y, t0, t1=None, fin=0.5, fout=0.35, rise=44):
        self.rgb = layer.convert('RGB')
        self.a = layer.getchannel('A')
        self.x, self.y, self.t0, self.t1, self.fin, self.fout, self.rise = x, y, t0, t1, fin, fout, rise
        self.cache = {}

    def mask(self, k):
        if k not in self.cache:
            self.cache[k] = self.a if k >= 20 else self.a.point(lambda v, k=k: v * k // 20)
        return self.cache[k]

    def draw(self, im, t):
        if t < self.t0:
            return
        if self.t1 is not None and t >= self.t1 + self.fout:
            return
        p = ease((t - self.t0) / self.fin)
        a = p
        if self.t1 is not None and t > self.t1:
            a = min(a, 1 - (t - self.t1) / self.fout)
        k = int(round(a * 20))
        if k <= 0:
            return
        dy = int((1 - p) * self.rise)
        im.paste(self.rgb, (int(self.x), int(self.y) + dy), self.mask(k))


def text_layer(text, fam, wt, maxw, maxh, smax, smin, fill, align='center', lh=1.15):
    f, L, s = fit(text, fam, wt, maxw, maxh, smax, smin, lh=lh)
    h = int(len(L) * s * lh + 12)
    lay = Image.new('RGBA', (maxw, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y = 0
    for ln in L:
        x = (maxw - f.getlength(ln)) / 2 if align == 'center' else 0
        d.text((x, y), ln, font=f, fill=fill)
        y += s * lh
    return lay


def read_time(txt):
    return len(txt.split()) / 2.6 + 1.6


def at(layer, cx=None, x=None, y=None, cy=None):
    xx = x if x is not None else cx - layer.width / 2
    yy = y if y is not None else cy - layer.height / 2
    return xx, yy


def step_card(n, head, detail, bg, w=940, hmax=None, hs=46, ds=35):
    pad = 34
    cr = 46
    tx = pad + 2 * cr + 28
    inner = w - tx - pad
    fh, HL, hsz = fit(head, 'B', 800, inner, 200, hs, 34, lh=1.15, maxlines=2)
    dl, dsz, fd = [], 0, None
    if detail:
        fd, dl, dsz = fit(detail, 'S', 500, inner, 160, ds, 26, lh=1.25, maxlines=3)
    h = int(pad + len(HL) * hsz * 1.15 + (14 + len(dl) * dsz * 1.25 if dl else 0) + pad - 4)
    h = max(h, 2 * cr + 2 * pad - 20)
    cv, m = shadowed((w, h), blur=12, dy=10, alpha=100, m=40)
    d = ImageDraw.Draw(cv)
    d.rectangle([m, m, m + w, m + h], fill=bg)
    cx, cy = m + pad + cr, m + h / 2
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=NIGHT)
    fn = font('B', 52, 800)
    d.text((cx - fn.getlength(str(n)) / 2, cy - 36), str(n), font=fn, fill=GOLD)
    y = m + pad - 6
    y = draw_lines(d, HL, fh, m + tx, y, NIGHT, hsz, 1.15)
    if dl:
        draw_lines(d, dl, fd, m + tx, y + 10, (40, 52, 88), dsz, 1.25)
    return cv, h


def end_card(items, t0, offer=False):
    hdr = text_layer('Todo esto está en la guía' if not offer else 'Una guía para abrir cuando la necesites', 'B', 800, 920, 160, 62, 46, WHITE)
    items.append(Item(hdr, *at(hdr, cx=540, y=300), t0))
    cv = cover_layer(470)
    items.append(Item(cv, *at(cv, cx=540, y=410), t0 + 0.25, rise=60))
    y = 410 + cv.height - 60 + 14
    t1 = text_layer(PRODUCT, 'B', 800, 900, 120, 52, 40, GOLD)
    items.append(Item(t1, *at(t1, cx=540, y=y), t0 + 0.5))
    y += t1.height + 4
    sub = 'Guía de 68 páginas + 5 bonos' + (f' · {C.PRICE_TXT} COP' if offer else '')
    t2 = text_layer(sub, 'S', 700, 920, 60, 42, 34, SKY)
    items.append(Item(t2, *at(t2, cx=540, y=y), t0 + 0.6))
    y += t2.height + 18
    pill = Image.new('RGBA', (880, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(pill)
    d.rounded_rectangle([0, 0, 880, 128], radius=64, fill=GOLD)
    f1 = font('B', 48, 800)
    a = 'Escribe GUÍA por WhatsApp'
    d.text((440 - f1.getlength(a) / 2, 14), a, font=f1, fill=NIGHT)
    f2 = font('S', 40, 700)
    d.text((440 - f2.getlength(C.WA_SHOW) / 2, 74), C.WA_SHOW, font=f2, fill=NIGHT)
    items.append(Item(pill, *at(pill, cx=540, y=y), t0 + 0.8))
    y += 128 + 14
    t3 = text_layer('o toca el link de la bio', 'S', 600, 900, 50, 36, 30, SKY)
    items.append(Item(t3, *at(t3, cx=540, y=y), t0 + 1.0))
    return y + t3.height


def build(p):
    items = []
    tag = text_layer(PRODUCT, 'S', 700, 900, 50, 34, 28, GOLD, align='left')
    tpl = p['tpl']
    offer = bool(p.get('offer'))
    cover_t = 3.0
    if tpl == 'frase':
        hook = text_layer(p['hook'], 'B', 800, 900, 240, 80, 54, WHITE)
        items.append(Item(hook, *at(hook, cx=540, y=330), 0.2, 5.0))
        n1, h1 = note(900, p['says'], label=p.get('lab1', 'Ella dice'), bg=BUTTER, rot=-1.8, smax=104, smin=70, maxlines=3, wt=800)
        items.append(Item(n1, *at(n1, cx=540, cy=900), 0.9, 5.0))
        q = text_layer('¿Qué le respondes?', 'B', 800, 900, 100, 60, 48, GOLD)
        items.append(Item(q, *at(q, cx=540, y=1290), 3.1, 5.0))
        # escena 2
        n1b, _ = note(780, p['says'], label=p.get('lab1', 'Ella dice'), bg=BUTTER, rot=-1.6, smax=64, smin=44, maxlines=2, wt=800, pad=36)
        n2, _ = note(920, p['reply'], label='Tú puedes decir', bg=SKY, rot=1.2, smax=70, smin=44, maxlines=8, wt=700)
        tot = n1b.height + n2.height - 70
        y2 = max(300, 880 - tot / 2 - 40)
        items.append(Item(n1b, *at(n1b, cx=540, y=y2), 5.6))
        items.append(Item(n2, *at(n2, cx=540, y=y2 + n1b.height - 70), 6.1))
        hold = read_time(p['reply'])
        src = text_layer('De la guía · ' + p['fuente'], 'S', 600, 900, 50, 32, 26, (160, 180, 215))
        items.append(Item(src, *at(src, cx=540, y=min(y2 + tot + 24, 1460)), 6.1 + hold * 0.55))
        t_end = 6.1 + hold + 1.2
        cover_t = 4.0
    elif tpl == 'pasos':
        title = text_layer(p['hook'], 'B', 800, 900, 330, 84, 50, WHITE, align='left')
        items.append(Item(title, *at(title, x=90, y=300), 0.2))
        y0 = 300 + title.height + 36
        steps = p['steps']
        avail = SAFE_BOTTOM - y0 - (130 if p.get('closing') else 0)
        cards = None
        for hs, ds in ((60, 42), (56, 40), (52, 38), (48, 36), (44, 34), (40, 32), (36, 30)):
            cs = [step_card(i + 1, h, d_, BUTTER if i % 2 == 0 else SKY, hs=hs, ds=ds) for i, (h, d_) in enumerate(steps)]
            tot = sum(c[1] for c in cs) + 22 * (len(cs) - 1)
            if tot <= avail:
                cards = cs
                break
        cards = cards or cs
        t = 1.5
        y = y0
        spare = avail - (sum(c[1] for c in cards) + 22 * (len(cards) - 1))
        gap = 22 + max(0, min(34, spare / max(1, len(cards))))
        for i, ((cv, h), (hd, dt)) in enumerate(zip(cards, steps)):
            items.append(Item(cv, 90 - 40, y - 40, t, rise=50))
            y += h + gap
            t += 0.9 + len((hd + ' ' + dt).split()) / 3.6
        if p.get('closing'):
            cl = text_layer(p['closing'], 'B', 800, 900, 120, 46, 36, GOLD)
            items.append(Item(cl, *at(cl, cx=540, y=min(y + 6, 1440)), t))
            t += 2.0
        t_end = t + 1.4
        cover_t = 2.6
    elif tpl == 'cambio':
        hk = text_layer(p['hook'], 'B', 800, 900, 200, 96, 60, WHITE)
        items.append(Item(hk, *at(hk, cx=540, cy=820), 0.2, 2.2))
        t = 2.5
        for i, (a, b) in enumerate(p['pairs']):
            na, _ = note(900, a, label='En lugar de', bg=BUTTER, rot=-1.5, smax=84, smin=48, maxlines=3, wt=800)
            tot = na.height + 40 + 330
            ya = max(300, 880 - tot / 2 - 60)
            items.append(Item(na, *at(na, cx=540, y=ya), t, t + 5.1))
            sl = Image.new('RGBA', (na.width, na.height), (0, 0, 0, 0))
            d = ImageDraw.Draw(sl)
            d.line([(70, na.height - 80), (na.width - 70, 80)], fill=(214, 69, 65, 235), width=12)
            items.append(Item(sl, *at(sl, cx=540, y=ya), t + 1.1, t + 5.1, fin=0.25))
            nb, _ = note(900, b, label='Prueba', bg=SKY, rot=1.3, smax=76, smin=46, maxlines=4, wt=700)
            items.append(Item(nb, *at(nb, cx=540, y=ya + na.height + 40), t + 2.0, t + 5.1))
            t += 5.6
        t_end = t + 0.2
        cover_t = 4.6
    elif tpl == 'oferta':
        hk = text_layer(p['hook'], 'B', 800, 900, 520, 78, 52, WHITE)
        items.append(Item(hk, *at(hk, cx=540, y=400), 0.2, 4.9))
        t = 5.3
        y = 880 - len(p['bullets']) * 140 / 2
        for b in p['bullets']:
            row = Image.new('RGBA', (900, 120), (0, 0, 0, 0))
            d = ImageDraw.Draw(row)
            check_icon(d, 0, 20, r=38)
            d.text((110, 24), b, font=font('S', 58, 700), fill=WHITE)
            items.append(Item(row, 90, y, t))
            y += 140
            t += 1.5
        t_end = t + 1.4
        cover_t = 7.0
    for it in items:
        if it.t1 is None:
            it.t1 = t_end
    # etiqueta de producto fija y tarjeta final
    items.append(Item(tag, 90, 235, 0.0, t_end, fin=0.3, rise=0))
    end_card(items, t_end + 0.35, offer=offer)
    dur = t_end + 0.35 + 4.0
    # quitar la etiqueta fija al final (la tarjeta final ya trae el producto)
    return items, dur, cover_t


def render(p, outdir, with_video=True):
    items, dur, cover_t = build(p)
    bg = vgrad(W, H)
    os.makedirs(outdir, exist_ok=True)
    # portada (JPEG)
    im = bg.copy()
    for it in items:
        it.draw(im, cover_t)
    im.save(outdir + '/cover.jpg', 'JPEG', quality=90)
    if not with_video:
        return dur
    out = outdir + '/reel.mp4'
    n = int(dur * FPS)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-g', '60', '-keyint_min', '60', '-sc_threshold', '0', '-flags', '+cgop', '-movflags', '+faststart',
           '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '2', '-shortest', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        fr = bg.copy()
        for it in items:
            it.draw(fr, t)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close()
    pr.wait()
    return dur


if __name__ == '__main__':
    out = '/tmp/prueba_contenido/'
    ids = sys.argv[1:]
    for p in C.P:
        if p['kind'] != 'reel' or (ids and p['id'] not in ids):
            continue
        d = render(p, out + p['id'])
        print(p['id'], round(d, 1), 's')
