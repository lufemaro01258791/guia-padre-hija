#!/usr/bin/env python3
"""Video vertical 9:16 de Calma Mental: gancho de noche, ejercicio «Exhalación larga 4-6» guiado con un círculo y tarjeta final con $9.000.
Salidas: CM9000_anuncio_tiktok_9x16.mp4 (cierre «Toca el botón de abajo») y CM9000_organico_9x16.mp4 (cierre «Link en el perfil»).
Uso: python3 build_video.py <carpeta_salida> (necesita out/C01/story.jpg y ttf/ de las fuentes)"""
import os, sys, math, subprocess, wave, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
AQUI=os.path.dirname(os.path.abspath(__file__)); SAL=sys.argv[1] if len(sys.argv)>1 else AQUI
W,H,FPS=1080,1920,30
def F(n,s): return ImageFont.truetype(os.path.join(AQUI,'ttf',n+'.ttf'),s)
LORA_B,LORA,LORA_I='lora-latin-700-normal','lora-latin-400-normal','lora-latin-500-italic'
BLANCO=(255,255,255); AMAR=(242,183,5); CLARO=(207,214,255); NAVY=(16,22,58)
# ---------- fondo nocturno con estrellas
def fondo():
    y=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
    top=np.array([8,12,38],np.float32); mid=np.array([26,34,84],np.float32); bot=np.array([8,12,34],np.float32)
    a=np.where(y<.45, top+(mid-top)*(y/.45), mid+(bot-mid)*((y-.45)/.55))
    img=np.repeat(a,W,axis=1).astype(np.uint8)
    rnd=random.Random(5)
    for _ in range(90):
        x,yy=rnd.randint(10,W-10),rnd.randint(10,H-10); r=rnd.choice([1,1,2]); v=rnd.choice([120,170,230])
        cv2.circle(img,(x,yy),r,(v,v,v),-1,cv2.LINE_AA)
    return img
FONDO=fondo()
def segs(d,partes,y,size,nombre=LORA_B,sombra=True,maxw=980,canvas_w=W):
    f=F(nombre,size)
    while sum(d.textlength(t,font=f) for t,_ in partes)>maxw and size>24:
        size-=2; f=F(nombre,size)
    w=sum(d.textlength(t,font=f) for t,_ in partes); x=(canvas_w-w)/2
    for t,c in partes:
        if sombra: d.text((x+2,y+3),t,font=f,fill=(0,0,0,150))
        d.text((x,y),t,font=f,fill=c+(255,)); x+=d.textlength(t,font=f)
def capa(fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); fn(d); return np.asarray(im)
def sobre(base,ov,alpha=1.0):
    a=(ov[:,:,3:4].astype(np.float32)/255.0)*alpha
    return (base.astype(np.float32)*(1-a)+ov[:,:,:3].astype(np.float32)*a).astype(np.uint8)
def mezcla(a,b,t): return cv2.addWeighted(a,1-t,b,t,0)
# ---------- escena 1: gancho (C01 story con zoom lento)
C01=cv2.cvtColor(cv2.imread(os.path.join(AQUI,'out','C01','story.jpg')),cv2.COLOR_BGR2RGB)
def esc1(t):
    z=1.0+0.05*(t/3.5); h=int(H/z); w=int(W/z); y0=int((H-h)*0.35); x0=(W-w)//2
    return cv2.resize(C01[y0:y0+h,x0:x0+w],(W,H),interpolation=cv2.INTER_LINEAR)
# ---------- escena 2: «Prueba esto»
OV2=capa(lambda d:(segs(d,[('Prueba esto.',BLANCO)],720,128),segs(d,[('Dura ',BLANCO),('un minuto.',AMAR)],900,84,LORA)))
def esc2(t): return sobre(FONDO,OV2,min(1,t/0.4))
# ---------- escena 3: círculo que respira (inhala 4 s, exhala 6 s, dos vueltas)
CX,CY=540,1000; REG=540
yy,xx=np.mgrid[0:2*REG,0:2*REG].astype(np.float32); DIST=np.hypot(xx-REG,yy-REG)
def radio(tc):
    if tc<4: u=tc/4; s=u*u*(3-2*u); return 130+200*s
    u=(tc-4)/6; s=u*u*(3-2*u); return 330-200*s
def circulo(base,R):
    out=base.copy(); y0,x0=CY-REG,CX-REG
    reg=out[y0:y0+2*REG,x0:x0+2*REG].astype(np.float32)
    g=np.clip(np.exp(-((DIST-R)/55.0)**2),0,1)*(DIST>R)*0.5+ (DIST<=R)*0.0
    gc=np.array([130,145,255],np.float32)
    reg=reg*(1-g[...,None])+gc*g[...,None]
    disc=np.clip((R-DIST)/2.0+0.5,0,1)
    k=np.clip(DIST/max(R,1),0,1)[...,None]
    dc=np.array([244,244,255],np.float32)*(1-k)+np.array([150,165,246],np.float32)*k
    reg=reg*(1-disc[...,None])+dc*disc[...,None]
    out[y0:y0+2*REG,x0:x0+2*REG]=np.clip(reg,0,255).astype(np.uint8); return out
def txt3(fase,n,a):
    def f(d):
        segs(d,[('Exhalación larga 4-6',CLARO)],250,52,LORA_I)
        segs(d,[('Inhala' if fase==0 else 'Exhala',BLANCO)],360,124)
        segs(d,[('por la nariz' if fase==0 else 'por la boca',CLARO)],505,54,LORA,sombra=False)
        ff=F(LORA_B,190); s=str(n); w=d.textlength(s,font=ff); d.text((CX-w/2,CY-122),s,font=ff,fill=NAVY+(255,))
        segs(d,[('Sigue el círculo con tu respiración.',CLARO)],1450,44,LORA,sombra=False)
    return capa(f)
TXT3={(f,n):txt3(f,n,1) for f,m in ((0,4),(1,6)) for n in range(1,m+1)}
def esc3(t):
    tc=t%10.0; fase=0 if tc<4 else 1
    n=int(tc)+1 if fase==0 else int(tc-4)+1
    fr=circulo(FONDO,radio(tc))
    ini=(tc if fase==0 else tc-4)
    return sobre(fr,TXT3[(fase,min(n,4 if fase==0 else 6))],1.0)
# ---------- escena 4: qué fue
def f4(d):
    segs(d,[('Eso fue ',BLANCO),('«Exhalación larga 4-6»',AMAR)],560,66,LORA)
    segs(d,[('uno de los 10 ejercicios',BLANCO)],660,66,LORA)
    segs(d,[('de la guía Calma Mental.',BLANCO)],760,66,LORA)
    segs(d,[('Repítelo de 6 a 10 veces.',CLARO)],940,56,LORA_I,sombra=False)
OV4=capa(f4)
def esc4(t): return sobre(FONDO,OV4,min(1,t/0.4))
# ---------- tarjeta final
def esc5_factory(cta):
    def f(d):
        segs(d,[('Calma Mental',BLANCO)],360,124)
        segs(d,[('10 ejercicios de calma',BLANCO)],545,66,LORA)
        segs(d,[('de 1 a 15 minutos',BLANCO)],630,66,LORA)
        segs(d,[('Plan de 21 días y 5 bonos para imprimir',CLARO)],752,44,LORA,sombra=False)
        segs(d,[('Precio de lanzamiento',AMAR)],880,50,LORA_I,sombra=False)
        segs(d,[('$9.000 COP',AMAR)],950,168)
        segs(d,[('Pago único · Descarga al instante',CLARO)],1180,44,LORA,sombra=False)
        segs(d,[('Garantía de 7 días',CLARO)],1245,44,LORA,sombra=False)
        d.rounded_rectangle((180,1330,900,1450),radius=60,fill=BLANCO+(255,))
        segs(d,[(cta,NAVY)],1352,62,LORA_B,sombra=False,maxw=640)
        segs(d,[('Material educativo. No reemplaza a un profesional de la salud.',(154,163,214))],1515,28,LORA,sombra=False,maxw=1000)
    ov=capa(f)
    return lambda t: sobre(FONDO,ov,min(1,t/0.4))
# ---------- línea de tiempo
FUND=0.3
def render(escenas,salida):
    """escenas: lista de (duración, función). Cruza 0.3 s entre escenas dentro del mismo archivo."""
    tmp=salida+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-g','30','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    ini=[];a=0
    for dur,fn in escenas: ini.append(a); a+=dur
    total=a; n=int(round(total*FPS))
    for i in range(n):
        t=i/FPS; k=max(j for j in range(len(escenas)) if ini[j]<=t)
        fr=escenas[k][1](t-ini[k])
        if k+1<len(escenas) and t>ini[k+1]-FUND:
            u=(t-(ini[k+1]-FUND))/FUND; fr=mezcla(fr,escenas[k+1][1](0.0),min(1,u))
        if k==0 and t<0.4: fr=(fr.astype(np.float32)*(t/0.4)).astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); assert p.returncode==0
    os.replace(tmp,salida); return total
# ---------- audio: colchón suave + aire que sube al inhalar y baja al exhalar
def audio(total,t_resp,salida):
    sr=44100; n=int(total*sr); t=np.arange(n)/sr
    pad=(np.sin(2*np.pi*110*t)*.5+np.sin(2*np.pi*165*t)*.32+np.sin(2*np.pi*220.4*t)*.22+np.sin(2*np.pi*277.2*t)*.10)
    pad*= (0.75+0.25*np.sin(2*np.pi*t/9.0))*0.07
    rng=np.random.default_rng(3); ruido=rng.standard_normal(n).astype(np.float32)
    X=np.fft.rfft(ruido); f=np.fft.rfftfreq(n,1/sr); X*=1/(1+(f/700.0)**2); ruido=np.fft.irfft(X,n); ruido/=np.abs(ruido).max()
    env=np.zeros(n,np.float32)
    for c in range(2):
        for ph,(dur,a,b) in enumerate(((4,0.05,1.0),(6,1.0,0.05))):
            s=int((t_resp+c*10+(0 if ph==0 else 4))*sr); m=int(dur*sr); u=np.linspace(0,1,m); sm=u*u*(3-2*u)
            env[s:s+m]=a+(b-a)*sm
    aire=ruido*env*0.22
    x=pad+aire
    fi=np.clip(t/1.5,0,1); fo=np.clip((total-t)/1.5,0,1); x*=fi*fo
    x=np.clip(x/ max(np.abs(x).max(),1e-6)*0.8,-1,1)
    s16=(x*32767).astype(np.int16); st=np.repeat(s16[:,None],2,axis=1)
    wav=salida+'.wav'
    with wave.open(wav,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())
    return wav
base=[(3.5,esc1),(2.0,esc2),(20.0,esc3),(3.5,esc4)]
os.makedirs(SAL,exist_ok=True)
for nombre,cta in (('anuncio_tiktok','Toca el botón de abajo'),('organico','Link en el perfil')):
    esc=base+[(5.0,esc5_factory(cta))]
    mudo=os.path.join(SAL,f'_mudo_{nombre}.mp4'); total=render(esc,mudo)
    wav=audio(total,5.5,os.path.join(SAL,f'_audio_{nombre}'))
    fin=os.path.join(SAL,f'CM9000_{nombre}_9x16.mp4')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mudo,'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-shortest',fin+'.tmp.mp4'],check=True)
    os.replace(fin+'.tmp.mp4',fin); os.remove(mudo); os.remove(wav)
    print(fin,total)
