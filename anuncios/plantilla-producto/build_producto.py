#!/usr/bin/env python3
"""Imagen de VENTA de un producto con la estructura de Luis (27 dic 2026):
 1) foto/ilustración clara del producto  2) título que toca un dolor o da una solución  3) características y lo que incluye
 4) precio claro  5) WhatsApp  6) llamado a la acción  7) aviso corto cuando el tema es de bienestar.
Uso: python3 build_producto.py productos/calma-mental.json <carpeta_salida>
Genera post.jpg (1080x1350) y story.jpg (1080x1920, con márgenes seguros para TikTok/Reels/Stories)."""
import json, os, subprocess, sys, html
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__))
cfg=json.load(open(sys.argv[1])); SAL=sys.argv[2]
RAIZ=os.path.abspath(os.path.join(AQUI,'..','..'))
FUENTES=os.path.join(RAIZ,'fonts')
def e(t): return html.escape(t,quote=True)
CHECK='<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#FFC247"/><path d="M6.5 12.5l3.8 3.8 7.2-7.6" fill="none" stroke="#0D2B35" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHAT='<svg viewBox="0 0 32 32"><path d="M16 3C8.8 3 3 8.6 3 15.5c0 2.5.8 4.8 2.1 6.7L3.6 28.5l6.5-1.7c1.8 1 3.8 1.5 5.9 1.5 7.2 0 13-5.6 13-12.8S23.200 3 16 3z" fill="#fff"/><path d="M11.500 10.500c.5 3.800 3.500 7.600 7.800 9 1-.1 2.200-.9 2.300-1.800-.8-.7-1.700-1.200-2.600-1.700-.6.600-1.200 1-1.800.7-1.400-.7-2.700-2-3.300-3.400-.2-.6.300-1.100.8-1.700-.4-1-.9-1.900-1.600-2.700-.7 0-1.600.800-1.600 1.600z" fill="#1FAE5B"/></svg>'
def pagina(W,H,story):
    pt,pb=(150,250) if story else (40,34)
    vis_h=560 if story else 420
    inc=''.join(f'<li>{CHECK}<span>{e(t)}</span></li>' for t in cfg['incluye'])
    cond=''.join(f'<li>{CHECK}<span>{e(t)}</span></li>' for t in cfg['condiciones'])
    aviso=f'<p class="aviso">{e(cfg["aviso"])}</p>' if cfg.get('aviso') else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:P;font-weight:700;src:url(file://{FUENTES}/poppins-latin-700-normal.woff2)}}
@font-face{{font-family:P;font-weight:800;src:url(file://{FUENTES}/poppins-latin-800-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:P,sans-serif;color:#fff;background:radial-gradient(90% 40% at 90% 0%,rgba(255,176,46,.22),transparent 60%),linear-gradient(180deg,#0D2B35 0%,#113842 100%);padding:{pt}px 48px {pb}px;display:flex;flex-direction:column;gap:{22 if story else 16}px;-webkit-font-smoothing:antialiased}}
.marca{{font-weight:700;font-size:23px;letter-spacing:.09em;text-transform:uppercase;color:#FFC247}}
h1{{font-weight:800;font-size:{76 if story else 72}px;line-height:1.04;letter-spacing:-.02em;text-wrap:balance}}h1 mark{{background:none;color:#FFC247}}
.sub{{text-wrap:balance;font-weight:700;font-size:{36 if story else 34}px;line-height:1.2;color:#D4E6E5}}
.vis{{height:{vis_h}px;border-radius:28px;overflow:hidden;border:2px solid rgba(255,255,255,.16);box-shadow:0 18px 44px rgba(0,0,0,.35);flex:none}}
.vis img{{width:100%;height:100%;object-fit:cover;object-position:{cfg.get('encuadre','50% 50%')};display:block}}
.inc small{{display:block;font-weight:800;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:#FFC247;margin-bottom:8px}}
ul{{list-style:none}}.inc ul{{display:grid;grid-template-columns:1fr 1fr;gap:10px 22px}}
li{{text-wrap:balance;display:flex;gap:12px;align-items:flex-start;font-weight:700;font-size:{30 if story else 27}px;line-height:1.2}}li svg{{width:32px;height:32px;flex:none;margin-top:1px}}
.precio{{background:#FFF8EA;color:#0D2B35;border-radius:30px;padding:20px 26px;display:grid;grid-template-columns:auto 1fr;gap:26px;align-items:center;flex:none}}
.tag{{display:inline-block;background:#D6402A;color:#fff;border-radius:999px;padding:5px 16px;font-weight:800;font-size:21px;letter-spacing:.05em;text-transform:uppercase}}
.big{{font-weight:800;font-size:{104 if story else 100}px;line-height:1;letter-spacing:-.03em;margin-top:6px}}.big small{{font-size:32px;margin-left:8px;color:#4a5a60}}
.antes{{font-weight:700;font-size:26px;color:#4a5a60;margin-top:2px}}
.precio ul{{display:grid;gap:8px}}.precio li{{font-size:{29 if story else 26}px;color:#0D2B35}}.precio li svg circle{{fill:#FFC247}}
.cta{{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex:none}}
.cta div{{border-radius:24px;padding:14px 20px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:{31 if story else 28}px;line-height:1.12;min-height:{96 if story else 92}px}}
.c1{{background:#FFC247;color:#2A1600}}.c2{{background:#1FAE5B;color:#fff}}.c2 svg{{width:50px;height:50px;flex:none}}.c2 small{{display:block;font-weight:700;font-size:21px;opacity:.95}}
.aviso{{font-weight:700;font-size:20px;color:#9FBFC0;text-align:center;flex:none}}
.esp{{flex:1}}
</style></head><body>
<p class="marca">{e(cfg['marca'])}</p>
<h1>{cfg['titulo_html']}</h1>
<p class="sub">{e(cfg['subtitulo'])}</p>
<div class="vis"><img src="file://{os.path.join(RAIZ,cfg['imagen'])}"></div>
<div class="inc"><small>Lo que incluye</small><ul>{inc}</ul></div>
<div class="esp"></div>
<div class="precio"><div><span class="tag">{e(cfg['etiqueta_precio'])}</span><p class="big">{e(cfg['precio'])}<small>COP</small></p><p class="antes">antes <s>{e(cfg['antes'])}</s></p></div><ul>{cond}</ul></div>
<div class="cta"><div class="c1">{e(cfg['cta'])}</div><div class="c2">{CHAT}<span><small>Escríbenos</small>{e(cfg['whatsapp'])}</span></div></div>
{aviso}
</body></html>'''
os.makedirs(SAL,exist_ok=True)
for nombre,W,H,story in (('post',1080,1350,False),('story',1080,1920,True)):
    p=os.path.join('/tmp',f'producto_{cfg["id"]}_{nombre}.html'); open(p,'w').write(pagina(W,H,story))
    png=p.replace('.html','.png')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--allow-file-access-from-files','--virtual-time-budget=4000',f'--screenshot={png}','file://'+p],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(os.path.join(SAL,f'{nombre}.jpg'),quality=92,subsampling=0)
print('ok',SAL)
