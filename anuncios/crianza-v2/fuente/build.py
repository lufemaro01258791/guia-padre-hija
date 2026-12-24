#!/usr/bin/env python3
"""Genera los 5 creativos (4x5 y 9x16) de la campaña de WhatsApp de la guía.
Usa páginas reales de la guía (carpeta crops/) y la paleta del producto.
Uso: python3 build.py   (necesita google-chrome y Pillow)
"""
import os, subprocess, sys
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.dirname(AQUI)          # anuncios/crianza-v2
W = 1080
FORMATOS = {"4x5": (1350, 70, 70), "9x16": (1920, 260, 340)}  # alto, margen sup., margen inf.

NAVY, GOLD, CREMA, AZUL, SUAVE = "#12295b", "#c99a1b", "#fbf8f1", "#e9effa", "#fcf3da"

BASE_CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;overflow:hidden}}
body{{font-family:'Poppins',sans-serif;-webkit-font-smoothing:antialiased}}
.lienzo{{width:{W}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px}}
h1{{font-family:'Lora',serif;font-weight:700;line-height:1.08;letter-spacing:-0.01em;text-wrap:balance}}
.sub{{font-weight:500;line-height:1.35}}
.pie{{font-weight:600;font-size:30px;letter-spacing:.01em}}
img{{display:block}}
"""

def pagina(h, top, bottom, css, cuerpo):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE_CSS}
.lienzo{{height:{h}px;padding-top:{top}px;padding-bottom:{bottom}px}}
{css}</style></head><body><div class="lienzo">{cuerpo}</div></body></html>"""


def c1(h, top, bottom):  # frases: lo que se dice vs lo que se puede decir (pág. 13, texto de la guía)
    css = f"""
.lienzo{{background:{NAVY};color:{CREMA}}}
h1{{font-size:80px;margin-bottom:24px}}
.sub{{font-size:34px;color:#ecd48f;margin-bottom:42px}}
.tabla{{width:920px;background:{CREMA};border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.45);text-align:left;color:{NAVY}}}
.cab,.fil{{display:grid;grid-template-columns:1fr 1fr;gap:26px;padding:22px 32px}}
.cab{{background:#0b1c45;color:{CREMA};font-weight:700;font-size:30px}}
.fil{{font-size:35px;line-height:1.22;align-items:center}}
.fil:nth-child(odd){{background:{AZUL}}}
.fil b{{font-weight:700}}
.fil span{{font-family:'Lora',serif;font-weight:500;color:#1b3a7d}}
.etiqueta{{margin-top:38px;background:{GOLD};color:{NAVY};font-weight:700;font-size:30px;padding:12px 30px;border-radius:40px}}
.pie{{margin-top:26px;color:#cfd8ee}}
"""
    cuerpo = """
<h1>Cambia una frase y cambia la conversación</h1>
<div class="sub">Lo que solemos decir y lo que puedes probar en su lugar.</div>
<div class="tabla">
<div class="cab"><div>En lugar de…</div><div>Prueba con…</div></div>
<div class="fil"><b>“No llores por eso.”</b><span>“Veo que te dolió. Estoy aquí.”</span></div>
<div class="fil"><b>“No es para tanto.”</b><span>“Cuéntame qué fue lo más difícil para ti.”</span></div>
<div class="fil"><b>“Ya, ya, pasó.”</b><span>“Cuando quieras me cuentas; no tengo prisa.”</span></div>
</div>
<div class="etiqueta">Está en la página 13 de la guía</div>
<div class="pie">Guía para papás que crían a una hija</div>"""
    return pagina(h, top, bottom, css, cuerpo)


def c2(h, top, bottom):  # tarjeta para la nevera (pág. 65, frases de la guía)
    css = f"""
.lienzo{{background:{CREMA};color:{NAVY}}}
h1{{font-size:84px;margin-bottom:22px}}
.sub{{font-size:33px;color:#4b587a;margin-bottom:56px}}
.puerta{{position:relative;width:920px;background:#fff;border:6px solid {GOLD};border-radius:22px;padding:34px 40px 26px;box-shadow:0 18px 44px rgba(18,41,91,.22);text-align:left}}
.puerta p{{font-family:'Lora',serif;font-weight:500;font-size:38px;line-height:1.2;padding:15px 0;border-bottom:2px solid {AZUL}}}
.puerta p:last-of-type{{border-bottom:0}}
.mas{{font-family:'Poppins',sans-serif;font-weight:700;font-size:30px;color:#8a6a10;padding-top:12px}}
.iman{{position:absolute;top:-30px;width:60px;height:60px;border-radius:50%;box-shadow:0 6px 14px rgba(0,0,0,.35)}}
.i1{{left:90px;background:{NAVY}}} .i2{{right:90px;background:{GOLD}}}
.pie{{margin-top:34px;color:{NAVY}}}
"""
    cuerpo = """
<h1>10 frases para cuando no sabes qué decir</h1>
<div class="sub">Una tarjeta lista para imprimir y pegar en la nevera.</div>
<div class="puerta"><div class="iman i1"></div><div class="iman i2"></div>
<p>“Veo que estás muy enojada. Vamos a respirar un momento.”</p>
<p>“Estoy aquí contigo.”</p>
<p>“Puedes estar enojada; no puedes lastimar.”</p>
<p>“Te quiero incluso en los días difíciles.”</p>
<p>“Lo siento, no debí hablarte así.”</p>
<div class="mas">…y 5 frases más en la tarjeta</div></div>
<div class="pie">Página 65 de la guía para papás que crían a una hija</div>"""
    return pagina(h, top, bottom, css, cuerpo)


def c3(h, top, bottom):  # pelo y trenza (pág. 26, texto de la guía)
    css = f"""
.lienzo{{background:{SUAVE};color:{NAVY}}}
h1{{font-size:70px;margin-bottom:14px}}
.sub{{font-size:30px;color:#6a5316;margin-bottom:26px}}
.hoja{{background:{CREMA};width:920px;padding:22px 36px 16px;border-radius:16px;box-shadow:0 18px 44px rgba(120,90,10,.28);margin-bottom:18px;text-align:left}}
.hoja h2{{font-family:'Lora',serif;font-weight:700;font-size:36px;margin-bottom:2px}}
.hoja h2:after{{content:'';display:block;width:110px;height:5px;background:{GOLD};margin-top:10px}}
ol{{margin:8px 0 0 0;padding-left:46px;font-size:31px;line-height:1.24;font-weight:500}}
ol li{{padding:5px 0}}
ol li::marker{{font-weight:700;color:#1b3a7d}}
.pie{{margin-top:8px;color:{NAVY}}}
"""
    cuerpo = """
<h1>Peinar sin tirones, paso a paso</h1>
<div class="sub">Tres claves y la trenza de tres en cuatro pasos.</div>
<div class="hoja"><h2>El pelo: de pesadilla a rutina</h2><ol>
<li><b>Empieza por las puntas</b> y sube poco a poco hacia la raíz.</li>
<li><b>Sostén el pelo cerca de la raíz</b> con la otra mano: así el cuero cabelludo no siente el tirón.</li>
<li><b>Pelo largo:</b> una trenza suave antes de dormir evita los nudos de la mañana.</li></ol></div>
<div class="hoja"><h2>La trenza de tres</h2><ol>
<li>Peina bien el cabello y divídelo en tres mechones iguales.</li>
<li>Cruza el mechón derecho por encima del del medio.</li>
<li>Cruza el mechón izquierdo por encima del del medio.</li>
<li>Repite hasta llegar al final y asegura con un elástico.</li></ol></div>
<div class="pie">Capítulo 6 de la guía para papás que crían a una hija</div>"""
    return pagina(h, top, bottom, css, cuerpo)


def c4(h, top, bottom):  # oferta: qué incluye + precio (sin portada: la portada lleva el nombre del producto)
    css = f"""
.lienzo{{background:{NAVY};color:{CREMA}}}
h1{{font-size:72px;margin-bottom:14px}}
.sub{{font-size:34px;color:#ecd48f;margin-bottom:38px}}
.paquete{{width:920px;background:{CREMA};color:{NAVY};border:6px solid {GOLD};border-radius:22px;padding:26px 36px;text-align:left;box-shadow:0 24px 54px rgba(0,0,0,.5)}}
.fila{{display:flex;align-items:center;gap:22px;padding:13px 0;border-bottom:2px solid {AZUL};font-size:36px;font-weight:600;line-height:1.15}}
.fila:last-child{{border-bottom:0}}
.fila i{{flex:none;font-style:normal;background:{GOLD};color:{NAVY};font-weight:800;font-size:24px;border-radius:30px;padding:8px 18px}}
.fila.base{{font-family:'Lora',serif;font-size:40px;font-weight:700}}
.precio{{margin-top:40px;background:{GOLD};color:{NAVY};font-weight:800;font-size:56px;padding:14px 50px;border-radius:60px}}
.pie{{margin-top:22px;color:#cfd8ee;font-size:30px}}
"""
    cuerpo = """
<h1>Guía práctica para papás que crían a una hija</h1>
<div class="sub">68 páginas, 15 capítulos y 5 bonos para imprimir</div>
<div class="paquete">
<div class="fila base">La guía en PDF</div>
<div class="fila"><i>Bono 1</i>Planificador de rutinas</div>
<div class="fila"><i>Bono 2</i>50 frases para conectar</div>
<div class="fila"><i>Bono 3</i>45 actividades padre e hija</div>
<div class="fila"><i>Bono 4</i>Guía de disciplina positiva</div>
<div class="fila"><i>Bono 5</i>Cuaderno de bienestar del padre</div>
</div>
<div class="precio">$24.900 COP</div>
<div class="pie">Descarga al instante · Garantía de 7 días</div>"""
    return pagina(h, top, bottom, css, cuerpo)


def c5(h, top, bottom):  # regla de los 10 minutos (pág. 54): solo tipografía
    css = f"""
.lienzo{{background:{CREMA};color:{NAVY};align-items:flex-start;text-align:left;padding-left:100px;padding-right:80px}}
.diez{{font-family:'Lora',serif;font-weight:700;font-size:430px;line-height:.84;letter-spacing:-0.04em}}
.min{{font-family:'Lora',serif;font-weight:700;font-style:italic;font-size:110px;color:{GOLD};margin:6px 0 40px 8px}}
.reglas{{list-style:none;font-size:46px;font-weight:600;line-height:1.2;border-left:8px solid {GOLD};padding-left:34px}}
.reglas li{{padding:10px 0}}
.pie{{margin-top:48px;font-size:31px;color:#4b587a;font-weight:600}}
"""
    cuerpo = """
<div class="diez">10</div>
<div class="min">minutos al día</div>
<ul class="reglas"><li>Sin pantallas.</li><li>Ella elige la actividad.</li><li>Sin corregir ni dar lecciones.</li><li>Si no tiene ganas, otro día.</li></ul>
<div class="pie">La regla de los 10 minutos · capítulo 12 de la guía</div>"""
    return pagina(h, top, bottom, css, cuerpo)


def c6(h, top, bottom):  # tarjeta final de los videos (se pega al final del clip)
    css = f"""
.lienzo{{background:{NAVY};color:{CREMA}}}
h1{{font-size:96px;margin-bottom:16px}}
.sub{{font-size:40px;color:#ecd48f;margin-bottom:56px;font-weight:500}}
ul{{list-style:none;font-size:46px;font-weight:600;line-height:1.3;text-align:left;margin-bottom:56px}}
li{{padding:9px 0 9px 66px;position:relative}}
li:before{{content:'';position:absolute;left:0;top:17px;width:40px;height:40px;border-radius:50%;background:{GOLD}}}
li:after{{content:'';position:absolute;left:13px;top:23px;width:12px;height:22px;border:solid {NAVY};border-width:0 5px 5px 0;transform:rotate(45deg)}}
.precio{{background:{GOLD};color:{NAVY};font-weight:800;font-size:70px;padding:18px 62px;border-radius:80px;margin-bottom:34px}}
.pie{{color:#e6ecfa;font-size:42px;font-weight:600}}
"""
    cuerpo = """
<h1>Criar a mi hija</h1>
<div class="sub">Guía práctica para papás que crían a una hija</div>
<ul><li>68 páginas + 5 bonos</li><li>Descarga al instante</li><li>Garantía de 7 días</li></ul>
<div class="precio">$24.900 COP</div>
<div class="pie">Escríbenos por WhatsApp</div>"""
    return pagina(h, top, bottom, css, cuerpo)


CONCEPTOS = {"frases": c1, "nevera": c2, "trenza": c3, "oferta": c4, "diezminutos": c5, "cierre": c6}


def main():
    solo = set(sys.argv[1:])
    os.makedirs(SALIDA, exist_ok=True)
    for nombre, fn in CONCEPTOS.items():
        if solo and nombre not in solo:
            continue
        for fmt, (h, top, bottom) in FORMATOS.items():
            html = os.path.join(AQUI, f"_{nombre}_{fmt}.html")
            png = os.path.join(AQUI, f"_{nombre}_{fmt}.png")
            with open(html, "w", encoding="utf-8") as f:
                f.write(fn(h, top, bottom))
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                            "--hide-scrollbars", "--force-device-scale-factor=1",
                            f"--window-size={W},{h}", f"--screenshot={png}",
                            "--virtual-time-budget=3000", "file://" + html],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            im = Image.open(png).convert("RGB")
            assert im.size == (W, h), im.size
            out = os.path.join(SALIDA, f"CTWA_{nombre}_{fmt}.jpg")
            im.save(out, quality=92, optimize=True, progressive=True)
            os.remove(png); os.remove(html)
            print(out, im.size, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
