#!/usr/bin/env python3
"""Tres citas emocionales de Calma Mental (ángulos: noche, señales, un minuto), post 1080x1350 y story 1080x1920.
Ilustraciones propias hechas con SVG (sin fotos de terceros). Uso: python3 build_calma.py <carpeta_salida>"""
import os, subprocess, sys, random, math
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); SAL=sys.argv[1] if len(sys.argv)>1 else AQUI
FUENTES="""@font-face{font-family:Caveat;font-weight:700;src:url(caveat-latin-700-normal.woff2)}
@font-face{font-family:Kalam;font-weight:700;src:url(kalam-latin-700-normal.woff2)}
@font-face{font-family:Kalam;font-weight:400;src:url(kalam-latin-400-normal.woff2)}
@font-face{font-family:Lora;font-weight:400;src:url(lora-latin-400-normal.woff2)}
@font-face{font-family:Lora;font-weight:700;src:url(lora-latin-700-normal.woff2)}
@font-face{font-family:Lora;font-style:italic;font-weight:500;src:url(lora-latin-500-italic.woff2)}
@font-face{font-family:Poppins;font-weight:300;src:url(poppins-latin-300-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}html,body{overflow:hidden}body{position:relative;-webkit-font-smoothing:antialiased}"""

def noche(W,H,story):
    random.seed(307)
    off=0 if not story else 330
    wt=480+off; wb=1190+off*1.0   # ventana: arriba y abajo
    wl,wr=96,W-96
    stars=''.join(f'<circle cx="{random.randint(wl+14,wr-14)}" cy="{random.randint(int(wt+14),int(wb-260))}" r="{random.choice([1.4,1.8,2.4,3])}" fill="#fff" opacity="{random.choice([.4,.6,.85])}"/>' for _ in range(70))
    # ciudad
    x=wl; ed=[]; 
    while x<wr:
        w=random.randint(54,110); h=random.randint(110,300); y=wb-h
        ed.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h+10}" fill="#080c20"/>')
        for _ in range(random.randint(0,3)):
            wx=x+random.randint(8,max(9,w-22)); wy=y+random.randint(12,max(13,h-30))
            ed.append(f'<rect x="{wx}" y="{wy}" width="12" height="16" fill="#ffc86b" opacity="{random.choice([.5,.8,1])}"/>')
        x+=w+random.randint(-6,10)
    mx=wr-250; my=wt+210
    luna=f'<circle cx="{mx}" cy="{my}" r="190" fill="url(#glow)"/><circle cx="{mx}" cy="{my}" r="92" fill="#f6efd6"/><circle cx="{mx-26}" cy="{my-18}" r="16" fill="#e4dbbd" opacity=".7"/><circle cx="{mx+30}" cy="{my+26}" r="22" fill="#e4dbbd" opacity=".55"/><circle cx="{mx+8}" cy="{my-44}" r="9" fill="#e4dbbd" opacity=".6"/>'
    h_=int(wb-wt)
    vent=f'''<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1334"/><stop offset=".6" stop-color="#1c2656"/><stop offset="1" stop-color="#3a3f78"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff6d0" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></radialGradient></defs>
<rect x="{wl}" y="{wt}" width="{wr-wl}" height="{h_}" fill="url(#cielo)"/>{stars}{luna}{''.join(ed)}
<rect x="{wl-22}" y="{wt-22}" width="{wr-wl+44}" height="{h_+44}" fill="none" stroke="#05081a" stroke-width="44"/>
<rect x="{(wl+wr)/2-9}" y="{wt}" width="18" height="{h_}" fill="#05081a"/><rect x="{wl}" y="{wt+h_*0.46}" width="{wr-wl}" height="18" fill="#05081a"/>
<rect x="{wl-60}" y="{wb+22}" width="{wr-wl+120}" height="34" rx="6" fill="#0a0e24"/>
</svg>'''
    reloj_top=wb-111
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FUENTES}
html,body{{width:{W}px;height:{H}px}}
body{{background:radial-gradient(ellipse at 50% 30%,#1a2150 0%,#0a0f2a 70%,#050818 100%);color:#fff}}
.q{{position:absolute;left:54px;right:54px;top:{96+(off*.35):.0f}px;text-align:center;font-family:Lora;font-weight:700;font-size:74px;line-height:1.16;text-shadow:0 3px 14px rgba(0,0,0,.6)}}
.q i{{font-style:normal;color:#f2b705}}
.q span{{display:block;font-weight:400;font-size:56px;margin-top:20px;color:#e8ecff}}
.reloj{{position:absolute;left:{wl+26}px;top:{reloj_top}px;padding:10px 30px 10px;background:#0a0d1c;border:3px solid #1d2442;border-radius:14px;font-family:Poppins;font-weight:300;font-size:78px;letter-spacing:3px;color:#ffb23e;text-shadow:0 0 22px rgba(255,178,62,.85),0 0 4px #ffd08a}}
.marca{{position:absolute;left:0;right:0;bottom:{46 if not story else 270}px;text-align:center;font-family:Lora;font-weight:400;font-size:30px;letter-spacing:6px;color:#cfd6ff}}
</style></head><body>{vent}
<p class="q">Tu cuerpo ya se acostó…<span>pero <i>tu cabeza</i> sigue<br>en la reunión de mañana.</span></p>
<div class="reloj">3:07</div><div class="marca">— CALMA MENTAL · ESENCIA DE HOY —</div></body></html>'''

def senales(W,H,story):
    random.seed(24)
    off=0 if not story else 260
    bok=[]
    for i in range(24):
        r=random.randint(30,100); x=random.randint(-30,W-30); y=random.randint(-20,H-40); a=random.choice([.10,.14,.2]); c=random.choice(['255,205,120','255,170,90','255,225,170'])
        bok.append(f'<i style="left:{x}px;top:{y}px;width:{2*r}px;height:{2*r}px;background:radial-gradient(circle,rgba({c},{a*1.8}) 0%,rgba({c},{a}) 55%,rgba({c},0) 72%)"></i>')
    top=70+off*.3
    nt=top+400
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FUENTES}
html,body{{width:{W}px;height:{H}px}}
body{{background:linear-gradient(180deg,#5a2a22 0%,#3a1a16 55%,#241008 100%);color:#fbeed2}}
i{{position:absolute;border-radius:50%;filter:blur(9px)}}
h1{{position:absolute;left:0;right:0;top:{top}px;text-align:center;font-family:Caveat;font-weight:700;font-size:112px;line-height:1.0;color:#fff3d6;text-shadow:0 4px 18px rgba(0,0,0,.55)}}
h1 u{{text-decoration:none;position:relative;display:inline-block}}
h1 u:after{{content:"";position:absolute;left:-6px;right:-6px;bottom:-8px;height:12px;border-radius:8px;background:#e0412f;transform:rotate(-1.2deg)}}
.nota{{position:absolute;left:92px;right:92px;top:{nt}px;padding:46px 30px 40px 40px;background:repeating-linear-gradient(#f6ebd0 0 58px,#e8d6ae 58px 60px);color:#4b2312;transform:rotate(-1.6deg);box-shadow:0 22px 50px rgba(0,0,0,.55);border-radius:4px}}
.nota:before{{content:"";position:absolute;left:50%;top:-26px;width:190px;height:52px;margin-left:-95px;background:rgba(240,214,150,.85);transform:rotate(2deg);box-shadow:0 2px 6px rgba(0,0,0,.3)}}
.nota b{{display:block;font-family:Kalam;font-weight:700;font-size:40px;line-height:1.1;margin-bottom:22px;color:#3d1a0c}}
.nota p{{font-family:Caveat;font-weight:700;font-size:58px;line-height:64px;margin-bottom:20px;padding-left:64px;position:relative}}
.nota p:before{{content:"";position:absolute;left:4px;top:14px;width:34px;height:34px;border:4px solid #4b2312;border-radius:5px}}
.nota p:after{{content:"";position:absolute;left:12px;top:6px;width:14px;height:30px;border-right:7px solid #d63a28;border-bottom:7px solid #d63a28;transform:rotate(40deg)}}
.sub{{position:absolute;left:70px;right:70px;top:{nt+620:.0f}px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:46px;line-height:1.28;color:#f3dfb4;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.sub small{{display:block;margin-top:18px;font-style:normal;font-weight:400;font-size:36px;color:#e9d2a0}}
.marca{{position:absolute;left:0;right:0;bottom:{40 if not story else 270}px;text-align:center;font-family:Lora;font-weight:700;font-size:34px;letter-spacing:.5px;color:#ffcf70}}
</style></head><body>{''.join(bok)}
<h1>A casi nadie<br>le enseñaron a hacer<br><u>una pausa…</u></h1>
<div class="nota"><b>¿Te suena alguna?</b><p>Me acuesto y la cabeza arranca</p><p>Cinco pestañas abiertas</p><p>Le doy vueltas a lo que ya pasó</p><p>Cuerpo tenso sin que pase nada</p></div>
<div class="sub">Se aprende. De a un minuto.<br><small>10 ejercicios de 1 a 15 minutos, con su paso a paso.</small></div>
<div class="marca">Calma Mental · Esencia de Hoy</div></body></html>'''

def minuto(W,H,story):
    off=0 if not story else 330
    hor=700+off*.75
    colinas=f'<path d="M0,{hor+40} C{W*.2},{hor-30} {W*.4},{hor+60} {W*.6},{hor+10} S{W*.9},{hor-20} {W},{hor+30} L{W},{H} L0,{H} Z" fill="#4a2a4e"/><path d="M0,{hor+120} C{W*.25},{hor+60} {W*.5},{hor+150} {W*.75},{hor+90} S{W*.95},{hor+100} {W},{hor+110} L{W},{H} L0,{H} Z" fill="#33203f"/>'
    sy=H-250-off*.05
    taza=f'''<g transform="translate({W*.64},{sy})"><ellipse cx="0" cy="104" rx="120" ry="16" fill="#00000055"/>
<path d="M-82,0 H82 V62 Q82,104 40,104 H-40 Q-82,104 -82,62 Z" fill="#f4e6cc"/><path d="M82,18 q60,0 60,40 q0,40 -60,40" fill="none" stroke="#f4e6cc" stroke-width="16"/>
<ellipse cx="0" cy="0" rx="82" ry="14" fill="#8a4a2a"/>
<path d="M-26,-26 q-24,-48 0,-92 q24,-44 0,-90" fill="none" stroke="#ffffff" stroke-opacity=".5" stroke-width="10" stroke-linecap="round"/>
<path d="M20,-26 q-24,-48 0,-92 q24,-44 0,-90" fill="none" stroke="#ffffff" stroke-opacity=".38" stroke-width="9" stroke-linecap="round"/></g>'''
    planta=f'''<g transform="translate({W*.2},{sy+100})"><rect x="-64" y="-8" width="128" height="106" rx="14" fill="#c9764a"/><rect x="-72" y="-22" width="144" height="26" rx="8" fill="#d98a5c"/>
<path d="M0,-22 C-6,-130 -60,-190 -96,-230 C-30,-210 -4,-150 0,-22Z" fill="#4d7a52"/><path d="M0,-22 C8,-150 60,-210 100,-240 C26,-206 4,-140 0,-22Z" fill="#5d8f5f"/><path d="M0,-22 C-2,-120 -10,-200 12,-270 C26,-200 10,-120 0,-22Z" fill="#6fa070"/></g>'''
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FUENTES}
html,body{{width:{W}px;height:{H}px}}
body{{background:linear-gradient(180deg,#2d1b4d 0%,#7b3b63 24%,#e2755f 48%,#ffb571 66%,#ffe0a3 80%)}}
.q{{position:absolute;left:64px;right:64px;top:{96+off*.25:.0f}px;text-align:center;font-family:Caveat;font-weight:700;font-size:96px;line-height:1.0;color:#fff3d6;text-shadow:0 3px 14px rgba(40,10,40,.6)}}
.q b{{color:#ffd45c;text-transform:uppercase}}
.nota{{position:absolute;left:92px;top:{hor-30}px;width:410px;padding:30px 22px 22px 26px;background:repeating-linear-gradient(#f6ebd0 0 48px,#e8d6ae 48px 50px);color:#4b2312;transform:rotate(-4deg);box-shadow:0 18px 40px rgba(0,0,0,.45);border-radius:4px}}
.nota b{{display:block;font-family:Kalam;font-weight:700;font-size:30px;margin-bottom:8px;color:#3d1a0c}}
.nota p{{font-family:Caveat;font-weight:700;font-size:56px;line-height:56px}}
.nota p em{{font-style:normal;color:#c3341f}}
.firma{{position:absolute;right:56px;bottom:{44 if not story else 268}px;font-family:Lora;font-style:italic;font-weight:500;font-size:34px;color:#fff1d6;text-shadow:0 2px 8px rgba(0,0,0,.6)}}
svg{{position:absolute;left:0;top:0}}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><radialGradient id="sol"><stop offset="0" stop-color="#fff6c8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffd890" stop-opacity=".6"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>
<circle cx="{W*.5}" cy="{hor+10}" r="420" fill="url(#sol)"/><circle cx="{W*.5}" cy="{hor+10}" r="86" fill="#fff4c2"/>{colinas}
<rect x="0" y="{sy+104}" width="{W}" height="{H-sy-104}" fill="#2a1a22"/><rect x="0" y="{sy+96}" width="{W}" height="14" fill="#4a2f38"/>{planta}{taza}</svg>
<p class="q">A veces no hace falta una hora de meditación. Hace falta <b>un minuto</b> y una exhalación <b>larga</b>.</p>
<div class="nota"><b>Prueba ahora</b><p>Inhala <em>4</em></p><p>Exhala <em>6</em></p></div>
<div class="firma">— Calma Mental · Esencia de Hoy</div></body></html>'''

PIEZAS={'C01':noche,'C02':senales,'C03':minuto}
os.makedirs(SAL,exist_ok=True)
for cod,fn in PIEZAS.items():
    for nombre,W,H,story in (('post',1080,1350,False),('story',1080,1920,True)):
        p=os.path.join(AQUI,f'{cod}_{nombre}.html'); open(p,'w').write(fn(W,H,story))
        png=os.path.join(AQUI,f'{cod}_{nombre}.png')
        subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--allow-file-access-from-files','--virtual-time-budget=4000',f'--screenshot={png}','file://'+p],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        d=os.path.join(SAL,cod); os.makedirs(d,exist_ok=True)
        Image.open(png).convert('RGB').save(os.path.join(d,f'{nombre}.jpg'),quality=92,subsampling=0)
print('ok')
