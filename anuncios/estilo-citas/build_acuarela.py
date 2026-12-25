#!/usr/bin/env python3
"""Cita sobre acuarela (referencia «Coach Gabo»): ilustración con borde de acuarela arriba y texto en mayúsculas sobre papel crema abajo.
Convierte una escena propia (Pixar de la guía) a efecto acuarela con OpenCV. Salida: <raiz>/contenido/media/Y06/post.jpg y story.jpg
Uso: python3 build_acuarela.py <raiz_del_repo>"""
import os, subprocess, sys, shutil, tempfile
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=sys.argv[1] if len(sys.argv)>1 else os.path.abspath(os.path.join(AQUI,'..','..'))
W,H=1080,1350; PW,PH=1080,880
rng=np.random.default_rng(25)
def acuarela(ruta):
    im=Image.open(os.path.join(RAIZ,ruta)).convert('RGB')
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    up=cv2.resize(a,(PW,PW),interpolation=cv2.INTER_CUBIC)
    s=up.copy()
    for _ in range(3): s=cv2.bilateralFilter(s,9,35,9)          # manchas de color suaves
    g=cv2.GaussianBlur(cv2.cvtColor(up,cv2.COLOR_BGR2GRAY),(0,0),1.2)
    ed=cv2.dilate(cv2.Canny(g,30,90),np.ones((2,2),np.uint8)); ed=cv2.GaussianBlur(ed,(0,0),0.9).astype(np.float32)/255
    f=s.astype(np.float32)/255
    f=f*(1-0.30*ed[...,None])+np.array([.12,.16,.22])[None,None,:]*0.30*ed[...,None]   # línea de tinta suave
    f=np.clip(f*0.90+0.10,0,1)                                                            # luz de acuarela
    f=f[30:30+PH,:,:]
    ruido=cv2.GaussianBlur(rng.random((PH,PW)).astype(np.float32),(0,0),24); ruido=(ruido-ruido.mean())/ruido.std()
    f=np.clip(f*(1+0.045*ruido[...,None]),0,1)                                          # pigmento desigual
    gr=cv2.GaussianBlur(rng.random((PH,PW)).astype(np.float32),(0,0),1.0); gr=(gr-gr.mean())/gr.std()
    f=np.clip(f*(1+0.035*gr[...,None]),0,1)                                             # grano de papel
    yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32); glow=np.exp(-(((xx-900)/480)**2+((yy-40)/380)**2))
    f=np.clip(f+glow[...,None]*np.array([.02,.06,.10])[None,None,:]*0.6,0,1)           # resplandor cálido
    rgb=cv2.cvtColor((f*255).astype(np.uint8),cv2.COLOR_BGR2RGB)
    m=np.zeros((PH,PW),np.float32); m[34:PH-62,34:PW-34]=1; m=cv2.GaussianBlur(m,(0,0),26)
    n1=cv2.GaussianBlur(rng.random((PH,PW)).astype(np.float32),(0,0),14); n1=(n1-n1.mean())/n1.std()
    n2=cv2.GaussianBlur(rng.random((PH,PW)).astype(np.float32),(0,0),5); n2=(n2-n2.mean())/n2.std()
    alfa=np.clip((m-0.5)*7+0.15*n1+0.06*n2,0,1)                                          # borde que se disuelve en el papel
    return Image.fromarray(np.dstack([rgb,(alfa*255).astype(np.uint8)]),'RGBA')
def papel():
    r=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),1.3); r=(r-r.mean())/r.std()
    base=np.array([246,236,210],np.float32)[None,None,:]
    suave=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),90); suave=(suave-suave.mean())/suave.std()
    im=np.clip(base*(1+0.012*r[...,None]+0.02*suave[...,None]),0,255).astype(np.uint8)
    return Image.fromarray(im)
HTML="""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{font-family:Lora;font-weight:700;src:url(lora-latin-700-normal.woff2)}
@font-face{font-family:Lora;font-style:italic;font-weight:500;src:url(lora-latin-500-italic.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(caveat-latin-700-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden;background:#f6ecd2}
body{position:relative;-webkit-font-smoothing:antialiased}
.bg{position:absolute;left:0;top:0}.pin{position:absolute;left:0;top:0}
.t{position:absolute;left:30px;right:30px;top:822px;text-align:center;font-family:Lora;font-weight:700;font-size:76px;line-height:1.08;color:#2a2420}
.t i{font-style:normal;color:#c98a1b}
.ln{position:absolute;left:290px;width:500px;top:1170px;height:2px;background:#6b5a46;opacity:.7}
.tag{position:absolute;left:0;right:0;top:1184px;text-align:center;font-family:Caveat;font-weight:700;font-size:52px;color:#3a2f26}
.f{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-family:Lora;font-style:italic;font-weight:500;font-size:32px;color:#5b4a3a}
</style></head><body><img class="bg" src="papel.jpg"><img class="pin" src="pin.png">
<p class="t">VOLVERÍA A ELEGIR<br><i>SER SU PAPÁ,</i><br>UNA Y OTRA VEZ.<br><i>EN CADA VIDA.</i></p>
<div class="ln"></div><p class="tag">Criar es volver a elegirla cada día.</p><div class="f">Esencia de Hoy</div></body></html>"""
tmp=tempfile.mkdtemp()
for f in ('lora-latin-700-normal.woff2','lora-latin-500-italic.woff2','caveat-latin-700-normal.woff2'): shutil.copy(os.path.join(AQUI,f),tmp)
papel().save(os.path.join(tmp,'papel.jpg'),quality=95)
pin=Image.new('RGBA',(W,H),(0,0,0,0)); pin.paste(acuarela('img/hero-ct.jpg'),(0,-14)); pin.save(os.path.join(tmp,'pin.png'))
open(os.path.join(tmp,'p.html'),'w',encoding='utf-8').write(HTML)
png=os.path.join(tmp,'p.png')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--allow-file-access-from-files','--virtual-time-budget=1500',f'--screenshot={png}','file://'+os.path.join(tmp,'p.html')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
sal=os.path.join(RAIZ,'contenido','media','Y06'); os.makedirs(sal,exist_ok=True)
p=Image.open(png).convert('RGB'); p.save(os.path.join(sal,'post.jpg'),quality=92,subsampling=0)
bg=ImageOps.fit(p,(1080,1920)).filter(ImageFilter.GaussianBlur(38)); bg=ImageEnhance.Brightness(bg).enhance(.75); bg.paste(p,(0,285)); bg.save(os.path.join(sal,'story.jpg'),quality=92,subsampling=0)
shutil.rmtree(tmp); print('ok')
