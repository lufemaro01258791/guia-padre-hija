#!/usr/bin/env python3
"""Citas de crianza con las fórmulas de las referencias de Facebook del 24 dic (pregunta hipotética, «X gana… pero Y gana»,
mayúsculas con palabra en amarillo, foto en blanco y negro, cita sobre sepia).
Salida: <salida>/Y01..Y05/post.jpg (1080x1350) y story.jpg (1080x1920).
Uso: python3 build_refs2.py <carpeta_raiz_del_repo>"""
import os, subprocess, sys, shutil, tempfile
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
AQUI=os.path.dirname(os.path.abspath(__file__))
RAIZ=sys.argv[1] if len(sys.argv)>1 else os.path.abspath(os.path.join(AQUI,'..','..'))
W,H=1080,1350
def foto(ruta,w,h,modo=None):
    im=Image.open(os.path.join(RAIZ,ruta)).convert('RGB')
    r=max(w/im.width,h/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(radius=1.4,percent=70,threshold=2))
    l=(im.width-w)//2; t=(im.height-h)//2; im=im.crop((l,t,l+w,t+h))
    if modo=='bn': im=ImageOps.grayscale(im); im=ImageEnhance.Contrast(im).enhance(1.25).convert('RGB')
    if modo=='sepia':
        g=ImageOps.autocontrast(ImageOps.grayscale(im),cutoff=1)
        im=ImageOps.colorize(g,black='#100803',mid='#6d4b2b',white='#f1e0b9')
    return im
FUENTES="""@font-face{font-family:Lora;font-weight:400;src:url(lora-latin-400-normal.woff2)}
@font-face{font-family:Lora;font-weight:700;src:url(lora-latin-700-normal.woff2)}
@font-face{font-family:Lora;font-style:italic;font-weight:500;src:url(lora-latin-500-italic.woff2)}
@font-face{font-family:Poppins;font-weight:300;src:url(poppins-latin-300-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden;background:#000;-webkit-font-smoothing:antialiased}
body{position:relative}img{position:absolute;display:block}"""
PIEZAS={
'Y01':dict(foto=('img/crianza-escena-actividad.jpg',W,H,None),css="""
body{background:#e9c79a}
.top{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(255,232,200,.98) 0%,rgba(255,226,190,.94) 30%,rgba(255,226,190,0) 100%)}
.bot{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,rgba(40,16,8,.78),rgba(40,16,8,0))}
.q{position:absolute;left:56px;right:56px;top:66px;text-align:center;font-family:Lora;font-weight:400;font-size:64px;line-height:1.2;color:#3a160d}
.q b{font-weight:700}
.marca{position:absolute;left:0;right:0;bottom:48px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:42px;color:#fff1d6;text-shadow:0 2px 12px rgba(0,0,0,.6)}""",
 body="""<img src="f.jpg" style="left:0;top:120px"><div class="top"></div><div class="bot"></div>
<p class="q">Si solo pudieras darle una cosa<br>a una hija… ¿un juguete<br>o <b>diez minutos sin pantallas</b>?</p><div class="marca">Esencia de Hoy</div>"""),
'Y02':dict(foto=('img/crianza-escena-conversacion.jpg',W,860,None),css="""
body{background:#050505}
.q{position:absolute;left:40px;right:40px;top:120px;text-align:center;font-family:Poppins;font-weight:300;font-size:70px;line-height:1.2;color:#fff;letter-spacing:.3px}
.ln{position:absolute;left:190px;width:700px;top:452px;height:3px;background:#b01820}
.im{position:absolute;left:0;top:490px;width:1080px;height:860px;overflow:hidden;filter:saturate(.3) brightness(.78) contrast(1.08);-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 26%,#000 80%,transparent 100%)}
.im img{left:0;top:-15px}
.vg{position:absolute;left:0;right:0;top:490px;height:860px;background:radial-gradient(ellipse at 50% 55%,rgba(5,5,5,0) 38%,rgba(5,5,5,.95) 100%)}
.marca{position:absolute;left:56px;bottom:48px;font-family:Lora;font-style:italic;font-weight:500;font-size:34px;color:#a9a9a9}""",
 body="""<p class="q">Gritar gana el momento…<br>pero escuchar<br>gana la confianza.</p><div class="ln"></div>
<div class="im"><img src="f.jpg"></div><div class="vg"></div><div class="marca">Esencia de Hoy</div>"""),
'Y03':dict(foto=('img/crianza-escena-enojo.jpg',W,1350,None),css="""
body{background:#000}
.im{position:absolute;left:0;top:350px;width:1080px;height:1000px;overflow:hidden;filter:brightness(.62) contrast(1.12) saturate(.85);-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 30%)}
.im img{left:0;top:0}
.q{position:absolute;left:30px;right:30px;top:78px;text-align:center;font-family:Lora;font-weight:700;font-size:70px;line-height:1.14;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.7)}
.q i{font-style:normal;color:#f2b705}
.dv{position:absolute;left:0;right:0;top:420px;text-align:center;color:#f2f2f2;font-family:Lora;font-size:30px;letter-spacing:6px;display:none}
.marca{position:absolute;left:0;right:0;bottom:46px;text-align:center;font-family:Lora;font-weight:400;font-size:30px;letter-spacing:6px;color:#e9e9e9;text-shadow:0 2px 10px #000}""",
 body="""<div class="im"><img src="f.jpg"></div>
<p class="q">CUANDO UNA HIJA SE<br>ENCIERRA, <i>LA PUERTA<br>ABIERTA</i> VALE MÁS<br>QUE TENER LA RAZÓN.</p><div class="marca">— ESENCIA DE HOY —</div>"""),
'Y04':dict(foto=('img/hero-e10.jpg',W,W,'bn'),css="""
body{background:#050505}
.im{position:absolute;left:0;top:300px;width:1080px;height:1050px;overflow:hidden;filter:brightness(.82);-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 34%)}
.im img{left:0;top:-15px}
.t1{position:absolute;left:0;right:0;top:80px;text-align:center;font-family:Lora;font-weight:700;font-size:60px;line-height:1.1;color:#fff}
.t2{position:absolute;left:0;right:0;top:170px;text-align:center;font-family:Lora;font-weight:700;font-size:74px;line-height:1.1;color:#fff}
.t2 i{font-style:normal;color:#f2b705}
.dv{position:absolute;left:0;right:0;top:372px;text-align:center;color:#f2b705;font-family:Lora;font-size:34px}
.dv:before,.dv:after{content:"";display:inline-block;width:190px;height:2px;background:#fff;vertical-align:middle;margin:0 20px}
.sub{position:absolute;left:0;right:0;top:432px;text-align:center;font-family:Lora;font-weight:400;font-size:44px;color:#f1f1f1;text-shadow:0 2px 12px #000}
.marca{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-family:Lora;font-weight:400;font-size:30px;letter-spacing:6px;color:#e9e9e9;text-shadow:0 2px 10px #000}""",
 body="""<div class="im"><img src="f.jpg"></div>
<p class="t1">NO ME ASUSTA MADRUGAR.</p><p class="t2">ME ASUSTA PERDERME<br><i>SU INFANCIA.</i></p><div class="dv">♥</div>
<p class="sub">Cansarse se pasa. Una infancia no vuelve.</p><div class="marca">— ESENCIA DE HOY —</div>"""),
'Y05':dict(foto=('img/hero-b20.jpg',W,900,'sepia'),css="""
body{background:#000}
.q{position:absolute;left:64px;right:64px;top:110px;font-family:Lora;font-weight:400;font-size:62px;line-height:1.26;color:#fff}
.at{position:absolute;left:64px;top:440px;font-family:Lora;font-weight:400;font-size:46px;color:#fff}
.im{position:absolute;left:0;top:520px;width:1080px;height:830px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 14%)}
.im img{left:0;top:-20px}
.wm{position:absolute;right:56px;bottom:44px;font-family:Lora;font-style:italic;font-weight:500;font-size:34px;color:rgba(255,240,210,.85);text-shadow:0 2px 8px #000}""",
 body="""<p class="q">“De la infancia no se recuerda cada regalo. Se recuerda cómo la hicieron sentir.”</p><p class="at">— Esencia de Hoy</p>
<div class="im"><img src="f.jpg"></div><div class="wm">Esencia de Hoy</div>"""),
}
def story(post_path,out):
    p=Image.open(post_path).convert('RGB')
    bg=ImageOps.fit(p,(1080,1920)).filter(ImageFilter.GaussianBlur(38)); bg=ImageEnhance.Brightness(bg).enhance(.42)
    bg.paste(p,(0,285)); bg.save(out,quality=92,subsampling=0)
for pid,d in PIEZAS.items():
    sal=os.path.join(RAIZ,'contenido','media',pid); os.makedirs(sal,exist_ok=True)
    tmp=tempfile.mkdtemp()
    for f in os.listdir(AQUI):
        if f.endswith('.woff2'): shutil.copy(os.path.join(AQUI,f),tmp)
    ruta,w,h,modo=d['foto']; foto(ruta,w,h,modo).save(os.path.join(tmp,'f.jpg'),quality=95)
    open(os.path.join(tmp,'p.html'),'w',encoding='utf-8').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{FUENTES}\n{d["css"]}</style></head><body>{d["body"]}</body></html>')
    png=os.path.join(tmp,'p.png')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--allow-file-access-from-files','--virtual-time-budget=1500',f'--screenshot={png}','file://'+os.path.join(tmp,'p.html')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(os.path.join(sal,'post.jpg'),quality=92,subsampling=0)
    story(os.path.join(sal,'post.jpg'),os.path.join(sal,'story.jpg'))
    shutil.rmtree(tmp); print(pid,'ok')
