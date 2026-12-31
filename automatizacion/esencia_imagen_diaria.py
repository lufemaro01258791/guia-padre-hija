#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera una pieza visual orgánica diaria usando los moldes y resultados de Esencia de Hoy."""
import base64, datetime as dt, json, os, re, time
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
from openai import OpenAI
from google import genai
from google.genai import types
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT/"contenido/referencias"; PIEZAS=REF/"piezas.json"; CAL=ROOT/"contenido/calendario.json"
MEDIA=ROOT/"contenido/media"; MOLDES=REF/"MOLDES.md"; INFORME=ROOT/"contenido/resultados/informe.md"
TZ=ZoneInfo("America/Bogota"); BASE="https://lufemaro01258791.github.io/guia-padre-hija/"
MODEL_TEXT=os.getenv("OPENAI_TEXT_MODEL","gpt-5.5"); MODEL_IMAGE=os.getenv("GEMINI_IMAGE_MODEL","gemini-3.1-flash-image")
def load(path,default): return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
def next_id(piezas):
    nums=[]
    for p in piezas:
        m=re.fullmatch(r"Q(\d+)",str(p.get("id","")))
        if m: nums.append(int(m.group(1)))
    return f"Q{max(nums,default=0)+1:02d}"
def make_copy(piezas,moldes,informe,today):
    recent=[{"id":p.get("id"),"molde":p.get("molde"),"tema":p.get("tema"),"gancho":p.get("gancho")} for p in piezas[-18:]]
    prompt=f"""Eres director creativo y estratega editorial de Esencia de Hoy, marca colombiana sobre familia, crianza, relaciones, autoestima, límites, calma y vida cotidiana.
Hoy: {today}. Diseña UNA imagen estática 4:5 para Facebook e Instagram. Objetivo: detener el scroll, lograr lectura, guardados, compartidos o comentarios. No vender productos.
MOLDES DE REFERENCIAS (aprender y mejorar; nunca copiar frases, imágenes, logos, personajes ni cuentas):
{moldes[:18000]}
INFORME REAL DE RENDIMIENTO:
{informe[:7000] if informe else "No hay informe suficiente; no inventes resultados. Alterna moldes y registra una hipótesis."}
PIEZAS RECIENTES (evita repetir ángulos y frases):
{json.dumps(recent,ensure_ascii=False)}
Mejora las referencias con dirección de arte premium, composición limpia, contraste alto, metáfora visual entendible en un segundo, jerarquía tipográfica y lectura móvil. Una idea, una frase original de 10 a 22 palabras, una palabra clave resaltada. Varía los temas; no hagas siempre paternidad. Sin culpa, promesas médicas, cifras inventadas ni frases atribuidas a autores.
Devuelve SOLO JSON válido con claves: molde, plantilla, tema, objetivo, frase, resaltar, gancho, cuerpo, pregunta, hipotesis, visual_prompt, caption.
plantilla: editorial_beige, cinematografica, pared_calida o acuarela_marco. objetivo: guardados, compartidos, comentarios o seguidores.
visual_prompt: prompt en inglés para imagen vertical 4:5, fotográfica editorial realista o acuarela premium, sin texto/letras/logos/marcas de agua, con espacio negativo arriba para el titular.
caption: texto completo para FB e IG con emojis discretos, pregunta y hashtags, sin precio ni venta.
"""
    print("ETAPA 1/3: generando texto con OpenAI...", flush=True)
    t0=time.monotonic()
    r=OpenAI(timeout=60.0,max_retries=0).responses.create(model=MODEL_TEXT,input=prompt)
    print(f"OpenAI respondió en {time.monotonic()-t0:.1f}s", flush=True)
    raw=(r.output_text or "").strip().replace(chr(96)*3+"json","").replace(chr(96)*3,"").strip()
    a,b=raw.find("{"),raw.rfind("}")
    if a<0 or b<=a: raise RuntimeError("El modelo de texto no devolvió JSON: "+raw[:500])
    d=json.loads(raw[a:b+1])
    req=["molde","plantilla","tema","objetivo","frase","resaltar","gancho","cuerpo","pregunta","hipotesis","visual_prompt","caption"]
    if any(not d.get(k) for k in req): raise RuntimeError("La pieza generada tiene campos vacíos.")
    if d["plantilla"] not in {"editorial_beige","cinematografica","pared_calida","acuarela_marco"}: raise RuntimeError("Plantilla no permitida.")
    if d["resaltar"].lower() not in d["frase"].lower(): raise RuntimeError("La palabra de énfasis no aparece en la frase.")
    return d
def generate_image(prompt,path):
    key=os.getenv("GEMINI_API_KEY","").strip()
    if not key: raise RuntimeError("Falta GEMINI_API_KEY en GitHub Secrets.")
    print("ETAPA 2/3: solicitando imagen a Gemini (límite 180 s)...", flush=True)
    t0=time.monotonic()
    client=genai.Client(api_key=key,http_options=types.HttpOptions(timeout=180000))
    prompt=("Create a single premium vertical 4:5 editorial image. Professional photographic or watercolor art direction, emotionally truthful, tactile detail, beautiful natural light and refined color grading. Keep the upper 38 percent visually calm for a headline overlay. Absolutely no text, typography, letters, logos, watermark or collage. "+prompt)
    result=client.interactions.create(model=MODEL_IMAGE,input=prompt)
    print(f"Gemini respondió en {time.monotonic()-t0:.1f}s", flush=True)
    data=getattr(getattr(result,"output_image",None),"data",None)
    if not data:
        for step in getattr(result,"steps",[]) or []:
            candidate=getattr(step,"image",None) or getattr(step,"output_image",None)
            if candidate and getattr(candidate,"data",None): data=candidate.data; break
    if not data: raise RuntimeError("Gemini no devolvió datos de imagen.")
    path.write_bytes(data if isinstance(data,bytes) else base64.b64decode(data))
    with Image.open(path) as src:
        im=src.convert("RGB"); w,h=im.size
        if w/h>0.8:
            nw=int(h*0.8); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
        else:
            nh=int(w/0.8); y=max(0,(h-nh)//2); im=im.crop((0,y,w,y+nh))
        return im.resize((1080,1350),Image.Resampling.LANCZOS)
def wrap(draw,words,font,maxw):
    lines=[]; line=[]
    for word in words:
        test=line+[word]
        if line and draw.textbbox((0,0)," ".join(test),font=font)[2]>maxw: lines.append(line); line=[word]
        else: line=test
    if line: lines.append(line)
    return lines
def render(im,d,path):
    draw=ImageDraw.Draw(im,"RGBA"); fonts="/usr/share/fonts/truetype/dejavu/"
    serif=ImageFont.truetype(fonts+"DejaVuSerif.ttf",62); sans=ImageFont.truetype(fonts+"DejaVuSans.ttf",23)
    light=d["plantilla"] in {"editorial_beige","pared_calida","acuarela_marco"}
    panel=(248,242,226,232) if light else (8,10,13,178)
    ink=(35,30,27,255) if light else (255,252,246,255); accent=(143,55,49,255) if light else (246,190,82,255)
    draw.rounded_rectangle((58,62,1022,620),radius=34,fill=panel,outline=(255,255,255,120),width=2)
    lines=wrap(draw,d["frase"].split(),serif,820); line_h=82; y=62+(558-len(lines)*line_h)//2
    hi=d["resaltar"].strip(".,;:!?¡¿").lower()
    for line in lines:
        widths=[draw.textbbox((0,0),w,font=serif)[2] for w in line]; space=draw.textbbox((0,0)," ",font=serif)[2]
        x=(1080-sum(widths)-space*(len(line)-1))//2
        for word,width in zip(line,widths):
            color=accent if word.strip(".,;:!?¡¿()").lower()==hi else ink
            draw.text((x,y),word,font=serif,fill=color); x+=width+space
        y+=line_h
    brand="ESENCIA DE HOY"; bb=draw.textbbox((0,0),brand,font=sans); bw=bb[2]-bb[0]
    draw.rounded_rectangle((360,1270,720,1324),radius=20,fill=(0,0,0,90))
    draw.text(((1080-bw)//2,1284),brand,font=sans,fill=(255,255,255,245))
    im.save(path,"JPEG",quality=94,optimize=True)
def main():
    print("ETAPA 0/3: leyendo referencias y calendario...", flush=True)
    today=dt.datetime.now(TZ).date().isoformat(); piezas=load(PIEZAS,[]); cal=load(CAL,[])
    if any(p.get("fecha")==today and p.get("hora")=="20:20" and p.get("campana")=="referencias" for p in cal):
        print("Ya existe una pieza orgánica de referencias para hoy a las 20:20; no se duplica."); return
    moldes=MOLDES.read_text(encoding="utf-8") if MOLDES.exists() else ""
    informe=INFORME.read_text(encoding="utf-8") if INFORME.exists() else ""
    d=make_copy(piezas,moldes,informe,today); print("Texto y concepto listos.", flush=True)
    id_=next_id(piezas); folder=MEDIA/id_; folder.mkdir(parents=True,exist_ok=True)
    image_path=folder/"post.jpg"; im=generate_image(d["visual_prompt"],image_path); print("ETAPA 3/3: maquetando imagen y Story...", flush=True); render(im,d,image_path)
    im.resize((1080,1920),Image.Resampling.LANCZOS).save(folder/"story.jpg","JPEG",quality=92,optimize=True)
    piezas.append(dict(id=id_,molde=d["molde"],plantilla=d["plantilla"],escena="imagen original generada con IA",lineas=[d["frase"]],
      audio=["nostalgia",int(today[-2:])],tema=d["tema"],balanza="identidad",objetivo=d["objetivo"],hipotesis=d["hipotesis"],
      emoji="💛",gancho=d["gancho"],cuerpo=d["cuerpo"],pregunta=d["pregunta"],hashtags="#EsenciaDeHoy #Familia #Relaciones #Reflexiones #Bienestar",
      titulo_tiktok=d["gancho"][:90],fecha=today))
    fb=d["caption"].strip(); ig=fb+"\n\nGuárdala, compártela y sigue Esencia de Hoy para más."
    cal.append(dict(id=id_,fecha=today,hora="20:20",formato="image",tema="R",oferta=False,campana="referencias",
      fuente=f"Orgánico diario · {d['molde']} · {d['tema']}",medios=[f"contenido/media/{id_}/post.jpg"],portada=None,
      whatsapp_estado_medios=[f"contenido/media/{id_}/story.jpg"],fecha_grupos=None,enlace_landing=BASE,enlace_whatsapp=None,
      facebook=fb,facebook_comentario="💛 ¿Qué parte de esta reflexión te gustaría recordar? Sigue Esencia de Hoy para más.",
      instagram=ig,instagram_comentario="💬 ¿Qué parte te resonó más? Te leemos.",grupos=None,whatsapp_estado=d["gancho"]+" "+d["cuerpo"],
      molde=d["molde"],tema_ref=d["tema"],objetivo=d["objetivo"],hipotesis=d["hipotesis"]))
    cal.sort(key=lambda x:(x["fecha"],x["hora"]))
    PIEZAS.write_text(json.dumps(piezas,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    CAL.write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"READY {id_} {today} 20:20 | {d['molde']} | {d['objetivo']} | {image_path}")
    print("FRASE:",d["frase"])
if __name__=="__main__": main()
