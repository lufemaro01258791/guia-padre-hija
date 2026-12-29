#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Crea un Reel vertical original y lo publica en Facebook e Instagram."""
import os, json, base64, subprocess, time, urllib.request, urllib.parse, urllib.error
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from google import genai

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"contenido"/"esencia"/"reels"
OUT.mkdir(parents=True,exist_ok=True)
VERSION=os.getenv("META_GRAPH_VERSION","v26.0")
TODAY=os.getenv("REEL_DATE","").strip() or time.strftime("%Y%m%d")
BASE=OUT/f"esencia-reel-{TODAY}"
IMAGE=BASE.with_suffix(".jpg")
VIDEO=BASE.with_suffix(".mp4")
CAPTION=("A veces creemos que estar presentes es simplemente estar cerca. Pero amar también es escuchar sin mirar el teléfono, "
         "preguntar cómo estuvo el día y hacer sentir al otro que importa. No hacen falta momentos perfectos: los pequeños gestos, "
         "repetidos con cariño, construyen vínculos que se sienten seguros. Hoy regálale a alguien unos minutos de atención verdadera. "
         "¿Qué pequeño gesto te hace sentir acompañado?\n\n#EsenciaDeHoy #Familia #Relaciones #Presencia #Bienestar")
PHRASE="A veces, el mejor regalo es estar de verdad."
SCENE=("Cinematic intimate documentary photograph, vertical 9:16. A parent and a school-age child "
       "sitting together by a sunlit window at home, seen from a respectful three-quarter back angle, "
       "sharing a quiet moment of attention and closeness, natural gestures, warm late-afternoon light, "
       "soft shadows, authentic Colombian home atmosphere, elegant muted earth tones, realistic photography. "
       "Leave clean darker negative space in the upper third for a short title. No text, no letters, no logos.")
def meta(method,path,data=None, raw=None, headers=None, host="https://graph.facebook.com"):
    url=f"{host}/{VERSION}/{path}"
    payload=None
    h=dict(headers or {})
    if raw is not None: payload=raw
    elif method=="GET": url+="?"+urllib.parse.urlencode(data or {})
    else:
        payload=urllib.parse.urlencode(data or {}).encode()
        h["Content-Type"]="application/x-www-form-urlencoded"
    req=urllib.request.Request(url,data=payload,headers=h,method=method)
    try:
        with urllib.request.urlopen(req,timeout=240) as r:
            body=r.read().decode(errors="replace")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Meta HTTP {e.code}: {e.read().decode(errors='replace')[:900]}")
def create_creative():
    gemini_key=os.getenv("GEMINI_API_KEY","").strip()
    if not gemini_key:
        raise RuntimeError("Falta el secreto GEMINI_API_KEY en GitHub Actions. Configúralo en Settings > Secrets and variables > Actions.")
    client=genai.Client(api_key=gemini_key)
    prompt=("Create one premium, original, photorealistic vertical 9:16 image for an editorial community "
            "about family, relationships and emotional wellbeing in Colombia. "+SCENE+
            " Absolutely no text, watermark, typography, logos or collage. Portrait composition.")
    result=client.interactions.create(model=os.getenv("GEMINI_IMAGE_MODEL","gemini-3.1-flash-image"),input=prompt)
    data=getattr(getattr(result,"output_image",None),"data",None)
    if not data:
        for step in getattr(result,"steps",[]) or []:
            candidate=getattr(step,"image",None) or getattr(step,"output_image",None)
            if candidate and getattr(candidate,"data",None):
                data=candidate.data; break
    if not data: raise RuntimeError("Gemini no devolvió la imagen del Reel.")
    IMAGE.write_bytes(base64.b64decode(data))
    with Image.open(IMAGE) as src:
        im=src.convert("RGB")
        ratio=9/16
        if im.width/im.height>ratio:
            w=int(im.height*ratio); x=(im.width-w)//2; im=im.crop((x,0,x+w,im.height))
        else:
            h=int(im.width/ratio); y=(im.height-h)//2; im=im.crop((0,y,im.width,y+h))
        im=im.resize((1080,1920),Image.Resampling.LANCZOS)
        d=ImageDraw.Draw(im,"RGBA")
        try:
            font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",76)
            small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",25)
        except OSError:
            font=ImageFont.load_default(); small=font
        words=PHRASE.split(); lines=[]; line=""
        for word in words:
            test=(line+" "+word).strip()
            if line and d.textbbox((0,0),test,font=font)[2]>880:
                lines.append(line); line=word
            else: line=test
        if line: lines.append(line)
        heights=[d.textbbox((0,0),s,font=font)[3]-d.textbbox((0,0),s,font=font)[1] for s in lines]
        gap=22; block=sum(heights)+gap*(len(lines)-1); top=230
        d.rounded_rectangle((70,top-45,1010,top+block+55),radius=30,fill=(0,0,0,112),outline=(255,255,255,60),width=2)
        y=top
        for s,hh in zip(lines,heights):
            bb=d.textbbox((0,0),s,font=font); x=(1080-(bb[2]-bb[0]))//2
            d.text((x+2,y+3-bb[1]),s,font=font,fill=(0,0,0,190))
            d.text((x,y-bb[1]),s,font=font,fill=(255,255,255,255))
            y+=hh+gap
        brand="ESENCIA DE HOY"
        bw=d.textbbox((0,0),brand,font=small)[2]
        d.text(((1080-bw)//2,1800),brand,font=small,fill=(255,255,255,230))
        im.save(IMAGE,"JPEG",quality=93,optimize=True)
    # 12-second vertical motion video with gentle cinematic push-in.
    vf="scale=1080:1920,zoompan=z='min(zoom+0.0007,1.045)':d=360:s=1080x1920:fps=30,format=yuv420p"
    subprocess.run(["ffmpeg","-y","-loop","1","-i",str(IMAGE),"-vf",vf,"-t","12","-r","30","-an","-c:v","libx264","-preset","medium","-crf","22","-movflags","+faststart",str(VIDEO)],check=True)
    if not VIDEO.exists() or VIDEO.stat().st_size<100000: raise RuntimeError("No se pudo crear el archivo MP4 del Reel.")
    print(f"VIDEO_READY {VIDEO} {VIDEO.stat().st_size} bytes")
def public_url():
    repo=os.environ["GITHUB_REPOSITORY"]
    return f"https://raw.githubusercontent.com/{repo}/main/{VIDEO.relative_to(ROOT).as_posix()}"
def publish_facebook(url):
    fb_id=os.environ["FB_PAGE_ID"]
    token=os.environ["META_PAGE_TOKEN"]
    start=meta("POST",f"{fb_id}/video_reels",{"upload_phase":"start","access_token":token})
    vid=start.get("video_id")
    if not vid: raise RuntimeError(f"Facebook no devolvió video_id: {start}")
    data=VIDEO.read_bytes()
    req=urllib.request.Request(f"https://rupload.facebook.com/video-upload/{VERSION}/{vid}",data=data,
        headers={"Authorization":f"OAuth {token}","offset":"0","file_size":str(len(data)),"Content-Type":"application/octet-stream"},method="POST")
    try:
        with urllib.request.urlopen(req,timeout=300) as r: upload=r.read().decode(errors="replace")
    except urllib.error.HTTPError as e: raise RuntimeError(f"Facebook upload HTTP {e.code}: {e.read().decode(errors='replace')[:700]}")
    finish=meta("POST",f"{fb_id}/video_reels",{"upload_phase":"finish","video_id":vid,"video_state":"PUBLISHED","description":CAPTION,"access_token":token})
    if finish.get("success") is False: raise RuntimeError(f"Facebook no confirmó publicación: {finish}")
    return vid
def publish_instagram(url):
    ig_id=os.environ["IG_USER_ID"]
    token=os.environ["META_PAGE_TOKEN"]
    c=meta("POST",f"{ig_id}/media",{"media_type":"REELS","video_url":url,"caption":CAPTION,"share_to_feed":"true","access_token":token})
    cid=c.get("id")
    if not cid: raise RuntimeError(f"Instagram no devolvió container ID: {c}")
    deadline=time.time()+900
    while time.time()<deadline:
        st=meta("GET",cid,{"fields":"status_code","access_token":token}).get("status_code")
        print("Instagram container:",st)
        if st=="FINISHED": break
        if st in ("ERROR","EXPIRED"): raise RuntimeError(f"Instagram procesó el Reel con estado {st}")
        time.sleep(12)
    else: raise RuntimeError("Tiempo agotado esperando procesamiento del Reel en Instagram.")
    result=meta("POST",f"{ig_id}/media_publish",{"creation_id":cid,"access_token":token})
    if not result.get("id"): raise RuntimeError(f"Instagram no devolvió ID publicado: {result}")
    return result["id"]
def main():
    if os.getenv("PUBLISH_REEL","false").lower()!="true":
        create_creative()
        # Workflow hace commit y push antes de publicar para que Meta pueda descargar el MP4 público.
        print("REEL_ASSET_READY")
        return
    url=public_url()
    time.sleep(15)
    results={}
    try: results["facebook_reel_id"]=publish_facebook(url); print("FACEBOOK_REEL_PUBLISHED",results["facebook_reel_id"])
    except Exception as e: results["facebook_error"]=str(e); print("FACEBOOK_REEL_ERROR",e)
    try: results["instagram_reel_id"]=publish_instagram(url); print("INSTAGRAM_REEL_PUBLISHED",results["instagram_reel_id"])
    except Exception as e: results["instagram_error"]=str(e); print("INSTAGRAM_REEL_ERROR",e)
    (OUT/f"resultado-{TODAY}.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
    if not any(k.endswith("_reel_id") for k in results): raise RuntimeError("Meta no confirmó la publicación en ninguna plataforma: "+json.dumps(results,ensure_ascii=False))
if __name__=="__main__": main()
