#!/usr/bin/env python3
"""Cita emocional de Navidad (estilo referencias FB 24 dic): fondo cálido con luces, foto tipo polaroid, nota con lista.
Salida: post.jpg 1080x1350 y story.jpg 1080x1920.  Uso: python3 build_nav.py <carpeta_salida>"""
import os, subprocess, sys, random
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); SAL=sys.argv[1] if len(sys.argv)>1 else AQUI
random.seed(24)
def bokeh(W,H,n=26):
    s=[]
    for i in range(n):
        r=random.randint(26,95); x=random.randint(-30,W-30); y=random.randint(-20,H-40)
        a=random.choice([.10,.14,.18,.24]); c=random.choice(['255,205,120','255,170,90','255,225,170','240,120,70'])
        s.append(f'<i style="left:{x}px;top:{y}px;width:{2*r}px;height:{2*r}px;background:radial-gradient(circle,rgba({c},{a*1.8}) 0%,rgba({c},{a}) 55%,rgba({c},0) 72%)"></i>')
    return ''.join(s)
def luces(W):
    import math
    bulbs=[];path=f'M-20,40 Q{W/4},150 {W/2},60 T{W+20},50'
    for k in range(15):
        t=k/14; x=-10+t*(W+20); y=58+math.sin(t*math.pi*3.2)*26+ (t*8)
        col=['#ffd27a','#ff7a59','#fff0c9','#ffb347','#ff5f6d'][k%5]
        bulbs.append(f'<circle cx="{x:.0f}" cy="{y+16:.0f}" r="22" fill="{col}" opacity=".28"/><circle cx="{x:.0f}" cy="{y+16:.0f}" r="9" fill="{col}"/>')
    return f'<svg class="luces" width="{W}" height="140" viewBox="0 0 {W} 140"><path d="{path}" stroke="#2a1a12" stroke-width="3" fill="none" opacity=".8"/>{"".join(bulbs)}</svg>'
def html(W,H,story):
    top=250 if story else 80
    pol_top=top+(300 if story else 252)
    note_top=pol_top+(120 if story else 84)
    sub_top=pol_top+(790 if not story else 770)
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{{font-family:Caveat;font-weight:700;src:url(caveat-latin-700-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:700;src:url(kalam-latin-700-normal.woff2)}}
@font-face{{font-family:Kalam;font-weight:400;src:url(kalam-latin-400-normal.woff2)}}
@font-face{{font-family:Lora;font-style:italic;font-weight:500;src:url(lora-latin-500-italic.woff2)}}
@font-face{{font-family:Lora;font-weight:700;src:url(lora-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{position:relative;background:linear-gradient(180deg,#4a170e 0%,#2b0e08 55%,#1a0805 100%);color:#fbeed2;-webkit-font-smoothing:antialiased}}
i{{position:absolute;border-radius:50%;filter:blur(9px)}}
.luces{{position:absolute;left:0;top:{20 if not story else 150}px}}
h1{{position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:Caveat;font-weight:700;font-size:114px;line-height:.96;color:#fff3d6;text-shadow:0 4px 18px rgba(0,0,0,.55)}}
h1 u{{text-decoration:none;position:relative;display:inline-block}}
h1 u:after{{content:"";position:absolute;left:-6px;right:-6px;bottom:-8px;height:12px;border-radius:8px;background:#e0412f;transform:rotate(-1.2deg)}}
.pol{{position:absolute;left:44px;top:{pol_top}px;width:572px;background:#fffaf0;padding:22px 22px 74px;transform:rotate(-3deg);box-shadow:0 26px 60px rgba(0,0,0,.55);border-radius:6px}}
.pol img{{display:block;width:528px;height:660px;object-fit:cover;border-radius:3px}}
.pol span{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-family:Caveat;font-weight:700;font-size:50px;color:#5a2a14}}
.nota{{position:absolute;left:596px;top:{note_top}px;width:456px;padding:46px 26px 34px 32px;background:repeating-linear-gradient(#f6ebd0 0 52px,#e8d6ae 52px 54px);color:#4b2312;transform:rotate(3.2deg);box-shadow:0 22px 50px rgba(0,0,0,.55);clip-path:polygon(0 2%,6% 0,13% 2%,21% 0,30% 2%,39% 0,48% 2%,57% 0,66% 2%,75% 0,84% 2%,93% 0,100% 2%,100% 100%,0 100%)}}
.nota b{{display:block;font-family:Kalam;font-weight:700;font-size:31px;line-height:1.12;margin-bottom:22px;color:#3d1a0c}}
.nota p{{font-family:Caveat;font-weight:700;font-size:46px;line-height:54px;margin-bottom:4px;padding-left:46px;position:relative}}
.nota p:before{{content:"";position:absolute;left:2px;top:14px;width:26px;height:26px;border:3px solid #4b2312;border-radius:4px}}
.nota p:after{{content:"";position:absolute;left:9px;top:8px;width:11px;height:24px;border-right:6px solid #d63a28;border-bottom:6px solid #d63a28;transform:rotate(40deg)}}
.sub{{position:absolute;left:70px;right:70px;top:{sub_top}px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:37px;line-height:1.3;color:#f3dfb4;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.marca{{position:absolute;left:0;right:0;bottom:{250 if story else 40}px;text-align:center;font-family:Lora;font-weight:700;font-size:34px;letter-spacing:.5px;color:#ffcf70}}
</style></head><body>{bokeh(W,H)}{luces(W)}
<h1>Hay regalos que<br>no vienen <u>en caja…</u></h1>
<div class="pol"><img src="escena.jpg" alt=""><span>diez minutos, sin pantallas</span></div>
<div class="nota"><b>¿Qué cabe en 10 minutos?</b><p>Escuchar primero</p><p>Jugar sin pantallas</p><p>Charlar lado a lado</p><p>Un abrazo sin afán</p></div>
<div class="sub">En Navidad, el regalo que más cuenta<br>cabe en diez minutos.</div>
<div class="marca">Esencia de Hoy · Feliz Navidad</div></body></html>"""
for nombre,W,H,story in (('post',1080,1350,False),('story',1080,1920,True)):
    p=os.path.join(AQUI,f'{nombre}.html'); open(p,'w').write(html(W,H,story))
    png=os.path.join(AQUI,f'{nombre}.png')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--allow-file-access-from-files','--virtual-time-budget=4000',f'--screenshot={png}',f'file://{p}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(os.path.join(SAL,f'{nombre}.jpg'),quality=92,subsampling=0)
print('ok')
