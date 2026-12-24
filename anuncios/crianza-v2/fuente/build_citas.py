#!/usr/bin/env python3
"""Tres tarjetas de frase (4x5, 1080x1350) inspiradas en lo que funciona en Facebook:
una sola idea, letra grande, tonos cálidos y firma pequeña. Los textos salen de la guía
(págs. 5, 13 y 54); las fotos son fotogramas del video propio hecho en Flow.

Uso: python3 build_citas.py [q1 q2 q3]   (necesita google-chrome, Pillow y /tmp/flowv/clip_flow.mp4)
"""
import math, os, subprocess, sys
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.dirname(AQUI)
CLIP = os.environ.get("CLIP", "/tmp/flowv/clip_flow.mp4")
W, H = 1080, 1350
NAVY, GOLD, CREMA = "#12295b", "#c99a1b", "#fbf8f1"

BASE = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:'Poppins',sans-serif;-webkit-font-smoothing:antialiased;position:relative}}
"""


def fondo(t, y0, nombre):
    """Fotograma del video -> recorte 4x5 a 1080x1350."""
    png = f"/tmp/_q_{nombre}.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", CLIP, "-frames:v", "1", png], check=True)
    im = Image.open(png).convert("RGB")           # 720x1280
    im = im.crop((0, y0, 720, y0 + 900)).resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    ruta = os.path.join(AQUI, "crops", f"{nombre}_fondo.jpg")
    im.save(ruta, quality=93)
    os.remove(png)
    return ruta


def q1():  # foto + frase en mayúsculas (guía, pág. 13: «no quiero hablar»)
    bg = fondo(4.3, 100, "q1")
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE}
body{{background:#10131c url('file://{bg}') center/cover}}
.vel{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(16,19,28,0) 34%,rgba(16,19,28,.72) 56%,rgba(16,19,28,.93) 100%)}}
.txt{{position:absolute;left:70px;right:70px;bottom:92px;text-align:center;color:#fff}}
.txt p{{font-weight:600;font-size:45px;line-height:1.3;letter-spacing:.055em;text-transform:uppercase;text-wrap:balance;margin-bottom:30px}}
.txt p:last-of-type{{color:#f3dfa6}}
.firma{{font-family:'Lora',serif;font-style:italic;font-size:38px;color:#e8dcc2;letter-spacing:.02em;margin-top:34px}}
</style></head><body><div class="vel"></div>
<div class="txt">
<p>Cuando dice «no quiero hablar», respétalo, pero deja la puerta abierta.</p>
<p>Presionar hace que se cierre más.</p>
<div class="firma">Esencia de Hoy</div></div></body></html>"""


def garabatos():
    """Garabatos propios alrededor del círculo: flores, corazones, moños, peines y brillos."""
    def flor(x, y, s, rot):
        pet = "".join(f'<ellipse cx="0" cy="-17" rx="9" ry="14" transform="rotate({a})" fill="#ffd23f" stroke="{NAVY}" stroke-width="3"/>' for a in range(0, 360, 72))
        return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{pet}<circle r="8" fill="#fff" stroke="{NAVY}" stroke-width="3"/></g>'

    def corazon(x, y, s, rot, col="#ffd23f"):
        return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 14 C-26 -4 -22 -26 -8 -26 C-2 -26 0 -20 0 -18 C0 -20 2 -26 8 -26 C22 -26 26 -4 0 14Z" '
                f'fill="{col}" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/></g>')

    def mono(x, y, s, rot):
        return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L-30 -18 L-30 18Z M0 0 L30 -18 L30 18Z" fill="#ffd23f" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/>'
                f'<circle r="8" fill="#fff" stroke="{NAVY}" stroke-width="3"/></g>')

    def peine(x, y, s, rot):
        dientes = "".join(f'<line x1="{i}" y1="8" x2="{i}" y2="26" stroke="{NAVY}" stroke-width="3" stroke-linecap="round"/>' for i in range(-24, 25, 8))
        return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-30" y="-8" width="60" height="18" rx="7" fill="#fff" stroke="{NAVY}" stroke-width="3"/>{dientes}</g>')

    def brillo(x, y, s, rot):
        return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4Z" fill="#ffd23f" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/></g>')

    def punto(x, y, r):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f"/>'

    cx, cy, R = W / 2, H / 2, 482
    piezas = []
    orden = [("flor", 0), ("brillo", 1), ("corazon", 2), ("peine", 3), ("flor", 4), ("mono", 5), ("corazon", 6), ("brillo", 7),
             ("flor", 8), ("peine", 9), ("mono", 10), ("corazon", 11), ("flor", 12), ("brillo", 13), ("peine", 14), ("mono", 15)]
    n = len(orden)
    for k, (tipo, i) in enumerate(orden):
        a = -math.pi / 2 + 2 * math.pi * k / n + 0.09
        rr = R + (14 if k % 2 else -4)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        rot = (k * 37) % 50 - 25
        s = 1.0 + (k % 3) * 0.12
        if tipo == "flor": piezas.append(flor(x, y, s, rot))
        elif tipo == "corazon": piezas.append(corazon(x, y, s, rot, "#ff6b6b" if k % 4 == 2 else "#ffd23f"))
        elif tipo == "mono": piezas.append(mono(x, y, 0.9 * s, rot))
        elif tipo == "peine": piezas.append(peine(x, y, s, rot + 20))
        else: piezas.append(brillo(x, y, s, rot))
    for k in range(18):
        a = 2 * math.pi * k / 18 + 0.4
        rr = R + 58 + (k % 3) * 8
        piezas.append(punto(cx + rr * math.cos(a), cy + rr * math.sin(a), 4 + (k % 2) * 2))
    return "".join(piezas)


def q2():  # círculo con garabatos (guía, pág. 13: «dónde hablan los niños»)
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE}
body{{background:#fff}}
svg{{position:absolute;inset:0}}
.aro{{position:absolute;left:{W/2-415}px;top:{H/2-415}px;width:830px;height:830px;border:9px solid {NAVY};border-radius:50%;
display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 92px}}
h1{{font-weight:700;font-size:56px;line-height:1.14;color:#101010;text-wrap:balance;margin-bottom:24px}}
.cuerpo{{font-weight:400;font-size:41px;line-height:1.32;color:#262626;text-wrap:balance}}
.firma{{margin-top:34px;font-weight:700;font-size:33px;color:#101010}}
.firma b{{color:#e5262e}}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{garabatos()}</svg>
<div class="aro">
<h1>Las conversaciones importantes rara vez salen cara a cara.</h1>
<div class="cuerpo">Salen lado a lado: en el carro, caminando, lavando platos o antes de dormir con la luz apagada.</div>
<div class="firma">Esencia de Hoy <b>♥</b></div></div></body></html>"""


def q3():  # foto del abrazo + caja crema (guía, págs. 5 y 54)
    bg = fondo(7.9, 180, "q3")
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE}
body{{background:#3a2a1f url('file://{bg}') center/cover}}
.caja{{position:absolute;left:56px;right:56px;bottom:64px;background:{CREMA};border-radius:44px;padding:50px 56px 40px;
box-shadow:0 24px 60px rgba(30,18,8,.35)}}
.caja p{{font-weight:600;font-size:47px;line-height:1.26;color:{NAVY};text-wrap:balance}}
.firma{{margin-top:24px;text-align:right;font-family:'Lora',serif;font-style:italic;font-size:36px;color:#8a6a12}}
</style></head><body>
<div class="caja"><p>No hace falta ser un papá perfecto. Hacen falta frases a la mano y diez minutos al día.</p>
<div class="firma">Esencia de Hoy</div></div></body></html>"""


CITAS = {"q1": ("CITA_noquierohablar_4x5", q1), "q2": ("CITA_ladoalado_4x5", q2), "q3": ("CITA_perfecto_4x5", q3)}


def main():
    solo = set(sys.argv[1:])
    os.makedirs(os.path.join(AQUI, "crops"), exist_ok=True)
    for clave, (nombre, fn) in CITAS.items():
        if solo and clave not in solo:
            continue
        html = os.path.join(AQUI, f"_{clave}.html")
        png = os.path.join(AQUI, f"_{clave}.png")
        open(html, "w", encoding="utf-8").write(fn())
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", f"--window-size={W},{H}", f"--screenshot={png}",
                        "--virtual-time-budget=3000", "file://" + html],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(png).convert("RGB")
        assert im.size == (W, H), im.size
        out = os.path.join(SALIDA, f"{nombre}.jpg")
        im.save(out, quality=92, optimize=True, progressive=True)
        os.remove(png); os.remove(html)
        print(out, im.size, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
