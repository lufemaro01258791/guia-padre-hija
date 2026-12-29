#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Crea una pieza editorial inmediata para Esencia de hoy."""
import os, json, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
from openai import OpenAI
from esencia_generar_semana import make_image, STYLE, VISUALS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "contenido" / "esencia"
TZ = ZoneInfo("America/Bogota")
MODEL = os.environ["OPENAI_TEXT_MODEL"]

def main():
    now = dt.datetime.now(TZ)
    client = OpenAI()
    history_path = OUT / "calendario.json"
    history = json.loads(history_path.read_text("utf-8")) if history_path.exists() else []
    recent = [{"date":p.get("date"),"theme":p.get("theme"),"format":p.get("format"),"visual_text":p.get("visual_text")} for p in history[-14:]]
    prompt = f"""Crea UNA publicación original e inmediata para Esencia de hoy, una comunidad colombiana.
Fecha local: {now.date().isoformat()}. Hora programada: {(now-dt.timedelta(minutes=1)).strftime('%H:%M')}.
Estrategia: crecimiento orgánico mediante reflexiones humanas y útiles sobre familia, pareja,
crianza, paternidad, relaciones, hábitos, autoestima, límites, motivación y bienestar.
No vender productos. Evita clichés, culpabilización, diagnósticos y promesas.
Escoge el tema menos repetido frente al historial y un formato de {VISUALS}.
Devuelve JSON con clave post (objeto único) y estos campos:
date, time, theme, format, visual_text (máximo 16 palabras, frase original y memorable),
image_scene (descripción de foto vertical 4:5 sin texto ni letras), facebook_caption (70-120 palabras),
instagram_caption (45-90 palabras), conversation_question, alt_text, hashtags (3-5).
Ambos captions deben incluir la pregunta al final y hashtags al cierre.
La imagen debe ser cinematográfica, realista, emocional sin melodrama, alto contraste y composición elegante.
Historial reciente para no repetir: {json.dumps(recent,ensure_ascii=False)[:5000]}
Guía de marca: {STYLE}"""
    response = client.responses.create(
        model=MODEL,
        instructions="Eres director editorial, copywriter y editor de sensibilidad de Esencia de hoy. Escribe español colombiano natural, impecable y original. Devuelve JSON válido.",
        input=prompt,
        text={"format":{"type":"json_object"}}
    )
    p = json.loads(response.output_text).get("post")
    if not isinstance(p, dict):
        raise RuntimeError("No se recibió el objeto post.")
    p["date"] = now.date().isoformat()
    p["time"] = (now-dt.timedelta(minutes=1)).strftime("%H:%M")
    if p.get("format") not in VISUALS:
        p["format"] = "foto_cinematografica"
    for key in ("theme","visual_text","image_scene","facebook_caption","instagram_caption","conversation_question","alt_text"):
        if not str(p.get(key,"")).strip():
            raise RuntimeError(f"Falta el campo obligatorio: {key}")
    # Revisión editorial final antes de crear la imagen.
    reviewed = client.responses.create(
        model=MODEL,
        instructions="Eres editor final de Esencia de hoy. Mejora claridad, naturalidad, ortografía y sensibilidad. No inventes datos. Conserva todos los campos y devuelve JSON válido con clave post.",
        input="Revisa esta única publicación. Mantén fecha, hora y formato. Asegura que los dos captions incluyan la pregunta de conversación y 3-5 hashtags.\n"+json.dumps(p,ensure_ascii=False),
        text={"format":{"type":"json_object"}}
    )
    p2 = json.loads(reviewed.output_text).get("post")
    if not isinstance(p2, dict):
        raise RuntimeError("La revisión editorial no devolvió la publicación.")
    p.update(p2)
    p["date"] = now.date().isoformat()
    p["time"] = (now-dt.timedelta(minutes=1)).strftime("%H:%M")
    p["id"] = "ESH-NOW-" + now.strftime("%Y%m%d-%H%M%S")
    p["timezone"] = "America/Bogota"
    p["status"] = "ready"
    folder = OUT / "assets" / now.strftime("%Y-%m")
    img = folder / (p["id"].lower()+".jpg")
    make_image(p["image_scene"],p["visual_text"],p["format"],img)
    p["image"] = str(img.relative_to(ROOT)).replace("\\","/")
    OUT.mkdir(parents=True,exist_ok=True)
    cal = OUT / "calendario.json"
    old = json.loads(cal.read_text("utf-8")) if cal.exists() else []
    old = [x for x in old if x.get("id") != p["id"]]
    old.append(p)
    old.sort(key=lambda x:(x.get("date",""),x.get("time","")))
    cal.write_text(json.dumps(old,ensure_ascii=False,indent=2),encoding="utf-8")
    print("PUBLICACION_CREADA="+json.dumps({"id":p["id"],"theme":p["theme"],"format":p["format"],"visual_text":p["visual_text"],"date":p["date"],"time":p["time"]},ensure_ascii=False))

if __name__ == "__main__":
    main()
