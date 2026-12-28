#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publicación diaria idempotente de la línea editorial Esencia de hoy."""
import os, json, time, datetime as dt, urllib.request, urllib.parse, urllib.error
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/"contenido"/"esencia"
CAL=DIR/"calendario.json"
STATE=DIR/"estado_publicacion.json"
TZ=ZoneInfo("America/Bogota")
API=os.getenv("META_GRAPH_VERSION","v26.0")
TOKEN=os.environ["META_PAGE_TOKEN"]
FB=os.environ["FB_PAGE_ID"]
IG=os.environ["IG_USER_ID"]
REPO=os.environ["GITHUB_REPOSITORY"]

def call(method,path,data=None):
    d=dict(data or {})
    d["access_token"]=TOKEN
    url=f"https://graph.facebook.com/{API}/{path}"
    body=None
    if method=="GET":
        url += "?"+urllib.parse.urlencode(d)
    else:
        body=urllib.parse.urlencode(d).encode()
    req=urllib.request.Request(url,data=body,method=method)
    try:
        with urllib.request.urlopen(req,timeout=180) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Meta HTTP {e.code}: {e.read().decode()[:500]}")

def image_url(path):
    return f"https://raw.githubusercontent.com/{REPO}/main/{path}"

def publish_fb(post,url):
    result=call("POST",f"{FB}/photos",{"url":url,"caption":post["facebook_caption"]})
    post_id=result.get("post_id") or result.get("id")
    if not post_id: raise RuntimeError(f"Facebook no devolvió ID de publicación: {result}")
    return post_id

def publish_ig(post,url):
    c=call("POST",f"{IG}/media",{"image_url":url,"caption":post["instagram_caption"]})
    cid=c["id"]
    deadline=time.time()+600
    while time.time()<deadline:
        status=call("GET",cid,{"fields":"status_code"}).get("status_code")
        if status=="FINISHED": break
        if status in ("ERROR","EXPIRED"): raise RuntimeError(f"Instagram container {status}")
        time.sleep(10)
    else: raise RuntimeError("Timeout procesando imagen en Instagram")
    return call("POST",f"{IG}/media_publish",{"creation_id":cid})["id"]

def main():
    now=dt.datetime.now(TZ)
    cal=json.loads(CAL.read_text("utf-8")) if CAL.exists() else []
    state=json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}
    for p in cal:
        due=dt.datetime.fromisoformat(p["date"]+"T"+p["time"]).replace(tzinfo=TZ)
        if due.date()!=now.date() or due>now or p.get("status") not in ("ready","published"): continue
        if now-due>dt.timedelta(hours=12) and p["id"] not in state:
            print(f"SKIP {p['id']}: fuera de la ventana diaria de publicación"); continue
        url=image_url(p["image"])
        s=state.setdefault(p["id"],{})
        if not s.get("facebook"):
            try:
                s["facebook"]=publish_fb(p,url)
                s["facebook_published_at"]=now.isoformat()
                STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding="utf-8")
                print(f"Facebook publicado: {p['id']} {s['facebook']}")
            except Exception as e:
                s["facebook_error"]=str(e)[:500]
                STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding="utf-8")
                print(f"ERROR Facebook {p['id']}: {e}")
        if not s.get("instagram"):
            try:
                s["instagram"]=publish_ig(p,url)
                s["instagram_published_at"]=now.isoformat()
                STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding="utf-8")
                print(f"Instagram publicado: {p['id']} {s['instagram']}")
            except Exception as e:
                s["instagram_error"]=str(e)[:500]
                STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding="utf-8")
                print(f"ERROR Instagram {p['id']}: {e}")
        if s.get("facebook") and s.get("instagram"):
            p["status"]="published"
    CAL.write_text(json.dumps(cal,ensure_ascii=False,indent=2),encoding="utf-8")
    STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding="utf-8")

if __name__=="__main__":
    main()
