#!/usr/bin/env python3
"""Imágenes para el agente de WhatsApp (y para reusar en contenido orgánico, anuncios y la página).
Cada tarjeta responde UNA duda frecuente. Todas las cifras salen de la guía y de la página de venta:
68 páginas, 15 capítulos, 5 bonos (9+7+7+8+8 = 39 páginas), 107 páginas en total, plan de 30 días,
$24.900 COP, precio especial por WhatsApp $17.900, garantía de 7 días.
No nombran el título completo del producto: la guía se llama «Criar a mi hija».

Uso: python3 build_bot.py   (necesita google-chrome y Pillow)
Salida: anuncios/crianza-v2/bot/BOT_*.jpg  (1080x1350)
"""
import os, subprocess
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
SALIDA = os.path.join(os.path.dirname(AQUI), "bot")
os.makedirs(SALIDA, exist_ok=True)
W, H = 1080, 1350
NAVY, GOLD, CREMA = "#12295b", "#c99a1b", "#fbf8f1"

BASE = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:'Poppins',sans-serif;-webkit-font-smoothing:antialiased;background:{NAVY};color:#fff;position:relative}}
.marca{{position:absolute;left:0;right:0;bottom:46px;text-align:center;font-family:'Lora',serif;font-style:italic;font-size:32px;color:#e8dcc2}}
h1{{font-family:'Lora',serif;font-weight:700;line-height:1.12;text-wrap:balance}}
.sub{{color:#f3dfa6;font-weight:500;line-height:1.35}}
.panel{{background:{CREMA};color:{NAVY};border:5px solid {GOLD};border-radius:34px;box-shadow:0 24px 50px rgba(0,0,0,.28)}}
.pie{{position:absolute;left:0;right:0;bottom:112px;text-align:center;font-weight:600;font-size:32px;color:#d7defa}}
"""


def pagina(cuerpo, extra=""):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{BASE}{extra}</style></head><body>{cuerpo}<div class="marca">Esencia de Hoy</div></body></html>"""


# 1. Qué trae la guía --------------------------------------------------------------------------
def incluye():
    filas = [
        ("68", "páginas · 15 capítulos", "Frases listas y qué hacer en cada etapa"),
        ("5", "bonos para imprimir", "39 páginas para llenar a mano"),
        ("30", "días de plan", "Un paso pequeño por día"),
        ("107", "páginas en total", "Un solo pago de $24.900 COP"),
    ]
    html = "".join(f'<div class="f"><div class="n">{n}</div><div class="t"><b>{a}</b><span>{b}</span></div></div>' for n, a, b in filas)
    css = """
h1{position:absolute;left:70px;right:70px;top:78px;text-align:center;font-size:62px}
.sub{position:absolute;left:70px;right:70px;top:238px;text-align:center;font-size:34px}
.panel{position:absolute;left:60px;right:60px;top:318px;padding:14px 38px}
.f{display:flex;align-items:center;gap:30px;padding:42px 0;border-bottom:2px solid #e6e9f4}
.f:last-child{border-bottom:0}
.n{flex:0 0 190px;font-family:'Lora',serif;font-weight:700;font-size:112px;line-height:1;color:%s;text-align:right}
.t b{display:block;font-size:42px;line-height:1.12;margin-bottom:8px}
.t span{display:block;font-size:32px;line-height:1.28;color:#3d4f7c;font-weight:500}
""" % GOLD
    return pagina('<h1>Qué trae la guía «Criar a mi hija»</h1><p class="sub">Para papás que crían a una hija</p>'
                  f'<div class="panel">{html}</div><div class="pie">Descarga al instante · Garantía de 7 días</div>', css)


# 2. Cómo pagas y la recibes ------------------------------------------------------------------
def pago():
    pasos = [
        ("Toca el botón de pago", "Te lleva a Wompi, la pasarela de Bancolombia."),
        ("Paga en Wompi", "Con los medios que veas disponibles. Dice «Pago a ESENCIA DE HOY»: es nuestra tienda."),
        ("Toca «Volver al comercio»", "Cuando salga «Pago aprobado»."),
        ("Descarga todo", "La guía y los 5 bonos, con un botón."),
    ]
    html = "".join(f'<div class="p"><div class="c">{i}</div><div class="t"><b>{a}</b><span>{b}</span></div></div>' for i, (a, b) in enumerate(pasos, 1))
    css = """
h1{position:absolute;left:70px;right:70px;top:78px;text-align:center;font-size:62px}
.sub{position:absolute;left:70px;right:70px;top:176px;text-align:center;font-size:34px}
.panel{position:absolute;left:60px;right:60px;top:262px;padding:20px 40px}
.p{display:flex;gap:28px;align-items:flex-start;padding:36px 0;border-bottom:2px solid #e6e9f4}
.p:last-child{border-bottom:0}
.c{flex:0 0 74px;height:74px;border-radius:50%%;background:%s;color:%s;font-weight:700;font-size:42px;display:flex;align-items:center;justify-content:center;margin-top:4px}
.t b{display:block;font-size:43px;line-height:1.12;margin-bottom:8px}
.t span{display:block;font-size:32px;line-height:1.28;color:#3d4f7c;font-weight:500}
""" % (GOLD, NAVY)
    return pagina('<h1>Cómo pagas y recibes la guía</h1><p class="sub">Todo desde el celular, en pesos colombianos</p>'
                  f'<div class="panel">{html}</div><div class="pie">Pago único · Sin suscripción · Descarga al instante</div>', css)


# 3. Garantía ---------------------------------------------------------------------------------
def garantia():
    pasos = [("Escríbenos por este WhatsApp", "Dentro de los 7 días de tu compra."),
             ("Cuéntanos qué pasó", "Nos ayuda a mejorar la guía."),
             ("Una persona te ayuda", "Con la devolución, con tu comprobante de Wompi.")]
    html = "".join(f'<div class="p"><div class="c">{i}</div><div class="t"><b>{a}</b><span>{b}</span></div></div>' for i, (a, b) in enumerate(pasos, 1))
    escudo = (f'<svg viewBox="0 0 120 140" width="170" height="198"><path d="M60 6 L108 24 V68 C108 100 88 122 60 134 C32 122 12 100 12 68 V24 Z" fill="{GOLD}" stroke="#f3dfa6" stroke-width="5"/>'
              f'<path d="M38 70 L54 87 L84 52" fill="none" stroke="{NAVY}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    css = """
.sh{position:absolute;left:0;right:0;top:74px;text-align:center}
h1{position:absolute;left:70px;right:70px;top:300px;text-align:center;font-size:70px}
.sub{position:absolute;left:90px;right:90px;top:396px;text-align:center;font-size:35px}
.panel{position:absolute;left:60px;right:60px;top:560px;padding:24px 40px}
.p{display:flex;gap:28px;align-items:flex-start;padding:34px 0;border-bottom:2px solid #e6e9f4}
.p:last-child{border-bottom:0}
.c{flex:0 0 70px;height:70px;border-radius:50%%;background:%s;color:%s;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center;margin-top:3px}
.t b{display:block;font-size:42px;line-height:1.12;margin-bottom:7px}
.t span{display:block;font-size:32px;line-height:1.26;color:#3d4f7c;font-weight:500}
""" % (GOLD, NAVY)
    return pagina(f'<div class="sh">{escudo}</div><h1>Garantía de 7 días</h1>'
                  '<p class="sub">Si no es lo que esperabas, te devolvemos tu dinero.</p>'
                  f'<div class="panel">{html}</div>', css)


# 4. ¿Por dónde empiezo? (mapa) ---------------------------------------------------------------
def mapa():
    filas = [("Se cierra y dice «no quiero hablar»", "p. 11"), ("Mañanas y noches sin pelea", "p. 15"),
             ("Peinado, higiene y ropa", "p. 24"), ("Poner límites sin gritar", "p. 45"),
             ("10 minutos al día sin pantallas", "p. 53"), ("Tu red de apoyo y tu cuidado", "p. 59")]
    html = "".join(f'<div class="r"><span>{a}</span><i>{b}</i></div>' for a, b in filas)
    css = """
h1{position:absolute;left:70px;right:70px;top:78px;text-align:center;font-size:66px}
.sub{position:absolute;left:70px;right:70px;top:176px;text-align:center;font-size:34px}
.panel{position:absolute;left:60px;right:60px;top:262px;padding:14px 38px}
.r{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:42px 0;border-bottom:2px solid #e6e9f4;font-weight:600;font-size:40px;line-height:1.2}
.r:last-child{border-bottom:0}
.r i{flex:0 0 auto;font-style:normal;background:%s;color:%s;border-radius:999px;padding:8px 26px;font-size:35px;font-weight:700}
""" % (GOLD, NAVY)
    return pagina('<h1>¿Por dónde empiezo?</h1><p class="sub">Abre la página que necesites</p>'
                  f'<div class="panel">{html}</div><div class="pie">La guía tiene 68 páginas y 15 capítulos</div>', css)


# 5. Los 5 bonos ------------------------------------------------------------------------------
def bonos():
    b = [("Planificador de rutinas", "9 p.", ""), ("50 frases para conectar", "7 p.", ""),
         ("45 actividades padre e hija", "7 p.", ""), ("Guía de disciplina positiva", "8 p.", ""),
         ("Cuaderno de bienestar del padre", "8 p.", "")]
    html = "".join(f'<div class="b"><div class="k">Bono {i}</div><div class="t"><b>{a}</b></div><div class="pg">{p}</div></div>' for i, (a, p, c) in enumerate(b, 1))
    css = """
h1{position:absolute;left:70px;right:70px;top:78px;text-align:center;font-size:64px}
.sub{position:absolute;left:70px;right:70px;top:176px;text-align:center;font-size:34px}
.panel{position:absolute;left:60px;right:60px;top:262px;padding:12px 34px}
.b{display:flex;align-items:center;gap:22px;padding:46px 0;border-bottom:2px solid #e6e9f4}
.b:last-child{border-bottom:0}
.k{flex:0 0 auto;background:%s;color:%s;border-radius:999px;padding:9px 22px;font-size:29px;font-weight:700}
.t{flex:1}
.t b{display:block;font-size:37px;line-height:1.15}
.t span{display:block;font-size:26px;line-height:1.25;color:#3d4f7c;font-weight:500}
.pg{flex:0 0 auto;font-weight:700;font-size:32px;color:#6a5310}
""" % (GOLD, NAVY)
    return pagina('<h1>5 bonos para imprimir</h1><p class="sub">39 páginas para llenar a mano</p>'
                  f'<div class="panel">{html}</div><div class="pie">Vienen incluidos en el mismo pago</div>', css)


# 6. Precio especial por WhatsApp --------------------------------------------------------------
def especial():
    css = """
h1{position:absolute;left:40px;right:40px;top:120px;text-align:center;font-size:60px;white-space:nowrap}
.sub{position:absolute;left:90px;right:90px;top:222px;text-align:center;font-size:35px}
.precio{position:absolute;left:150px;right:150px;top:330px;background:%s;color:%s;border-radius:999px;text-align:center;font-weight:700;font-size:118px;padding:34px 0 38px;line-height:1}
.precio small{font-size:46px;margin-left:12px}
.nota{position:absolute;left:70px;right:70px;top:610px;text-align:center;font-size:33px;font-weight:600;color:#d7defa}
.panel{position:absolute;left:60px;right:60px;top:700px;padding:20px 44px}
.panel li{list-style:none;display:flex;align-items:center;gap:22px;padding:22px 0;border-bottom:2px solid #e6e9f4;font-weight:600;font-size:38px;line-height:1.2}
.panel li:last-child{border-bottom:0}
.panel svg{flex:0 0 auto}
""" % (GOLD, NAVY)
    chk = f'<svg width="46" height="46" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{GOLD}"/><path d="M6.5 12.5l4 4 7-8" fill="none" stroke="{NAVY}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    li = "".join(f"<li>{chk}<span>{t}</span></li>" for t in ["La misma guía: 68 páginas y 15 capítulos", "Los mismos 5 bonos para imprimir", "La misma garantía de 7 días", "Descarga al instante"])
    return pagina('<h1>Precio especial por WhatsApp</h1><p class="sub">Para quien el precio normal le queda difícil</p>'
                  '<div class="precio">$17.900<small>COP</small></div><div class="nota">Pago único · El precio normal es $24.900</div>'
                  f'<div class="panel"><ul>{li}</ul></div>', css)


# 7. Ya pagué y no puedo descargar -------------------------------------------------------------
def descarga():
    pasos = [("Ábrelo en el navegador", "Desde Facebook o Instagram: toca ⋮ y «Abrir en el navegador»."),
             ("Toca «Descargar todo»", "Baja un ZIP con la guía y los 5 bonos."),
             ("Abre el ZIP", "Archivos, Descargas, toca el .zip. En Android, Extraer."),
             ("¿Cerraste la página?", "Pega el número de tu comprobante de Wompi en «Recuperar mi descarga».")]
    html = "".join(f'<div class="p"><div class="c">{i}</div><div class="t"><b>{a}</b><span>{b}</span></div></div>' for i, (a, b) in enumerate(pasos, 1))
    css = """
h1{position:absolute;left:60px;right:60px;top:70px;text-align:center;font-size:58px}
.sub{position:absolute;left:70px;right:70px;top:226px;text-align:center;font-size:33px}
.panel{position:absolute;left:60px;right:60px;top:300px;padding:14px 38px}
.p{display:flex;gap:26px;align-items:flex-start;padding:30px 0;border-bottom:2px solid #e6e9f4}
.p:last-child{border-bottom:0}
.c{flex:0 0 66px;height:66px;border-radius:50%%;background:%s;color:%s;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center;margin-top:3px}
.t b{display:block;font-size:40px;line-height:1.12;margin-bottom:7px}
.t span{display:block;font-size:31px;line-height:1.27;color:#3d4f7c;font-weight:500}
""" % (GOLD, NAVY)
    return pagina('<h1>¿Ya pagaste y no puedes descargar?</h1><p class="sub">Tu compra no se pierde. Prueba así:</p>'
                  f'<div class="panel">{html}</div><div class="pie">Si sigue sin abrir, escríbenos con tu comprobante</div>', css)


# 8. Una página por dentro ---------------------------------------------------------------------
def pagina_real():
    src = os.path.join(RAIZ, "img", "crianza-pag-conexion.jpg")          # 583x827, página 14 de la guía
    im = Image.open(src).convert("RGB").crop((0, 0, 583, 770))            # sin el pie de página con el título largo
    recorte = os.path.join(SALIDA, "_pag14.jpg")
    im.save(recorte, quality=95)
    css = """
h1{position:absolute;left:70px;right:70px;top:70px;text-align:center;font-size:60px}
.sub{position:absolute;left:70px;right:70px;top:170px;text-align:center;font-size:33px}
.pg{position:absolute;left:50%%;top:250px;transform:translateX(-50%%) rotate(-1.2deg);width:700px;border:6px solid %s;border-radius:18px;box-shadow:0 26px 56px rgba(0,0,0,.4);overflow:hidden;background:#fff}
.pg img{display:block;width:100%%}
.pie{bottom:112px}
""" % GOLD
    return pagina('<h1>Así es una página por dentro</h1><p class="sub">Página 14 de la guía: frases que puedes usar hoy</p>'
                  f'<div class="pg"><img src="file://{recorte}"></div><div class="pie">La guía completa tiene 68 páginas</div>', css)


TARJETAS = {
    "BOT_01_que_trae_la_guia": incluye, "BOT_02_como_pagas_y_recibes": pago, "BOT_03_garantia_7_dias": garantia,
    "BOT_04_por_donde_empiezo": mapa, "BOT_05_cinco_bonos": bonos, "BOT_06_precio_especial_whatsapp": especial,
    "BOT_07_no_puedo_descargar": descarga, "BOT_08_pagina_por_dentro": pagina_real,
}

if __name__ == "__main__":
    for nombre, fn in TARJETAS.items():
        html_path = f"/tmp/_{nombre}.html"
        open(html_path, "w", encoding="utf-8").write(fn())
        png = f"/tmp/_{nombre}.png"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={W},{H}", "--force-device-scale-factor=1", f"--screenshot={png}",
                        "--virtual-time-budget=4000", f"file://{html_path}"], check=True, capture_output=True)
        Image.open(png).convert("RGB").save(os.path.join(SALIDA, nombre + ".jpg"), quality=92)
        print(nombre)
    ruta = os.path.join(SALIDA, "_pag14.jpg")
    if os.path.exists(ruta):
        os.remove(ruta)
