from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys
G='/usr/share/fonts/truetype/google-fonts/'
def F(n,t): return ImageFont.truetype(G+f'Poppins-{n}.ttf',t)
GOLD=(252,184,54); WHITE=(255,255,255); SOFT=(224,240,240)
def fondo(W=1080,H=1920):
    top=np.array((17,64,67),float); bot=np.array((7,29,31),float)
    t=np.linspace(0,1,H)[:,None,None]
    a=(top*(1-t)+bot*t)*np.ones((1,W,1))
    return Image.fromarray(a.astype('uint8'))
def centrado(d,y,txt,f,fill,sp=0,W=1080):
    if sp:
        ws=[f.getlength(c) for c in txt]; tot=sum(ws)+sp*(len(txt)-1); x=(W-tot)/2
        for c,w in zip(txt,ws): d.text((x,y),c,font=f,fill=fill,anchor='ls'); x+=w+sp
    else:
        d.text((W/2,y),txt,font=f,fill=fill,anchor='ms')
def tarjeta(cta,etiqueta_ia=True):
    im=fondo(); d=ImageDraw.Draw(im)
    centrado(d,270,'ESENCIA DE HOY',F('Bold',38),GOLD,sp=8)
    d.rectangle((480,308,600,312),fill=GOLD)
    for i,l in enumerate(['Guía práctica','para papás que','crían a una hija']):
        centrado(d,470+i*96,l,F('Bold',76),WHITE)
    centrado(d,815,'PRECIO DE LANZAMIENTO',F('Bold',36),GOLD,sp=5)
    # precio grande con COP al lado
    fp=F('Bold',200); fc=F('Bold',62)
    wp=fp.getlength('$9.000'); wc=fc.getlength(' COP'); x=(1080-(wp+wc))/2
    d.text((x,1015),'$9.000',font=fp,fill=GOLD,anchor='ls'); d.text((x+wp,1015),' COP',font=fc,fill=GOLD,anchor='ls')
    centrado(d,1090,'Antes $24.900 · pago único',F('Regular',42),SOFT)
    centrado(d,1200,'68 páginas + 5 bonos para imprimir',F('Regular',44),WHITE)
    centrado(d,1262,'Garantía de 7 días · Descarga al instante',F('Regular',38),SOFT)
    centrado(d,1430,cta,F('Bold',68),GOLD)
    w=F('Bold',68).getlength(cta); d.rectangle((540-80,1470,540+80,1475),fill=GOLD)
    if etiqueta_ia: centrado(d,1760,'Escena animada hecha con IA',F('Regular',34),SOFT)
    return im
if __name__=='__main__':
    tarjeta('Toca el botón de abajo').save('card_anuncio.png')
    tarjeta('Link en el perfil').save('card_organico.png')
