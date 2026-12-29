#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera una semana editorial para Esencia de hoy con OpenAI + Gemini."""
import os, json, base64, textwrap, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
from openai import OpenAI
from google import genai
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "contenido" / "esencia"
TZ = ZoneInfo("America/Bogota")
OPENAI_MODEL = os.environ["OPENAI_TEXT_MODEL"]
GEMINI_IMAGE_MODEL = os.getenv("GEMINI_IMAGE_MODEL", "gemini-3.1-flash-image")
STYLE = """Esencia de hoy: marca editorial colombiana, humana, cálida, reflexiva y útil.
Alterna: infografía educativa blanco/negro con ilustración lineal; reflexión monocromática
cinematográfica; fotografía cinematográfica cálida; frase editorial minimalista.
Temas diversos: familia, crianza, paternidad, pareja, relaciones, hábitos, autoestima,
límites, motivación y bienestar. No vender guías en la publicación diaria. No copiar frases,
diseños ni imágenes de terceros. Nada de culpa, manipulación, diagnósticos o promesas."""
DAYS = ["lunes","martes","miércoles","jueves","viernes","sábado","domingo"]
SLOTS = ["07:30", "12:30", "16:30", "19:00"]
VISUALS = ["infografia_bn","reflexion_mono","foto_cinematografica","frase_editorial"]

def next_monday():
    today = dt.datetime.now(TZ).date()
    return today + dt.timedelta(days=(7 - today.weekday()) % 7 or 7)

def recent_themes():
    path = OUT / "calendario.json"
    if not path.exists():
        return "No hay historial editorial anterior."
    try:
        old = json.loads(path.read_text("utf-8"))
        old = sorted(old, key=lambda x:(x.get("date",""),x.get("time","")))[-14:]
        return json.dumps([{"date":p.get("date"),"theme":p.get("theme"),"format":p.get("format"),"visual_text":p.get("visual_text")} for p in old], ensure_ascii=False)[:5000]
    except Exception:
        return "No fue posible leer el historial anterior."

def metrics_context():
    folder = OUT / "metricas"
    if not folder.exists():
        return "Todavía no hay informes históricos."
    reports = sorted(folder.glob("*.json"))[-3:]
    if not reports:
        return "Todavía no hay informes históricos."
    chunks = []
    for path in reports:
        try:
            data = json.loads(path.read_text("utf-8"))
            chunks.append({"file": path.name, "posts": data.get("posts", {}), "warnings": data.get("warnings", [])})
        except Exception:
            continue
    return json.dumps(chunks, ensure_ascii=False)[:12000] or "No hay métricas legibles."

def ask_openai(start):
    client = OpenAI()
    learning = metrics_context()
    history = recent_themes()
    prompt = f"""Planifica 28 publicaciones originales, cuatro por día, desde {start.isoformat()} hasta seis días después,
en orden cronológico de lunes a domingo. Para cada día crea una publicación para cada franja: {SLOTS}
(hora local America/Bogota). Reparte los formatos visuales {VISUALS} y evita repetir temas recientes.
Cada elemento debe incluir: date (YYYY-MM-DD), time (una de {SLOTS}), theme, format (uno de {VISUALS}),
visual_text (máximo 18 palabras, español impecable), image_scene (descripción visual SIN texto,
sin letras ni logotipos), facebook_caption (70-130 palabras), instagram_caption (40-100 palabras),
conversation_question, alt_text, hashtags (lista de 3 a 6).
No inventes estadísticas ni afirmaciones médicas/psicológicas. La imagen debe ser vertical 4:5,
legible en móvil y coherente con la frase. La pregunta debe invitar conversación genuina.
Devuelve exclusivamente JSON con clave posts que contenga exactamente 28 elementos, cuatro por día y uno por franja.
HISTORIAL RECIENTE PARA EVITAR REPETICIONES: {history}\nMÉTRICAS RECIENTES PARA APRENDER (pueden estar vacías; no inventes conclusiones): {learning}\nESTILO Y REGLAS: {STYLE}\nUsa métricas solo para formular hipótesis prudentes; alterna formatos y no repitas el tema ganador automáticamente."""
    resp = client.responses.create(
        model=OPENAI_MODEL,
        instructions="Eres el director editorial y copywriter principal de Esencia de hoy. Devuelve JSON válido, sin Markdown.",
        input=prompt,
        text={"format":{"type":"json_object"}}
    )
    data = json.loads(resp.output_text)
    posts = data.get("posts", [])
    if len(posts) != 28:
        raise RuntimeError(f"OpenAI devolvió {len(posts)} publicaciones; se requieren exactamente 28.")
    for i, p in enumerate(posts):
        expected_date = (start + dt.timedelta(days=i // 4)).isoformat()
        expected_time = SLOTS[i % 4]
        if p.get("date") != expected_date or p.get("time") != expected_time:
            raise RuntimeError(f"Fecha/hora incorrecta en la publicación {i+1}: {p.get('date')} {p.get('time')}; se esperaba {expected_date} {expected_time}")
        if p.get("format") not in VISUALS:
            raise RuntimeError("Formato visual no permitido.")
        for key in ("theme","visual_text","image_scene","facebook_caption","instagram_caption","alt_text"):
            if not str(p.get(key,"")).strip():
                raise RuntimeError(f"Falta {key} en la publicación {i+1}.")
    # Revisión editorial independiente: claridad, ortografía, sensibilidad, originalidad y consistencia.
    review = client.responses.create(
        model=OPENAI_MODEL,
        instructions="Eres el consejo de calidad de Esencia de hoy: editor, verificador de hechos, especialista en sensibilidad, accesibilidad y adaptación social. Corrige sin cambiar el sentido. Devuelve JSON válido.",
        input="Revisa estas 28 publicaciones. Conserva exactamente fechas, horas, IDs si existen y formatos. Mejora redacción, evita clichés, frases copiadas, clickbait, culpabilización, afirmaciones médicas y ventas. Comprueba que cada caption termine con su pregunta de conversación y hashtags moderados. Devuelve JSON con clave posts y exactamente 28 elementos, con todos los campos originales.\n\n" + json.dumps(posts, ensure_ascii=False),
        text={"format":{"type":"json_object"}}
    )
    reviewed = json.loads(review.output_text).get("posts", [])
    if len(reviewed) != 28:
        raise RuntimeError("La revisión editorial no devolvió 28 publicaciones.")
    for i, p in enumerate(reviewed):
        expected_date = (start + dt.timedelta(days=i // 4)).isoformat()
        expected_time = SLOTS[i % 4]
        if p.get("date") != expected_date or p.get("time") != expected_time or p.get("format") not in VISUALS:
            raise RuntimeError("La revisión editorial alteró fecha, hora o formato.")
        for key in ("theme","visual_text","image_scene","facebook_caption","instagram_caption","alt_text","conversation_question"):
            if not str(p.get(key,"")).strip():
                raise RuntimeError(f"La revisión editorial eliminó el campo obligatorio {key}.")
        question = str(p.get("conversation_question", "")).strip()
        tags = p.get("hashtags", [])
        tag_text = " ".join(t if str(t).startswith("#") else "#" + str(t).replace(" ", "") for t in tags[:6])
        for channel in ("facebook_caption", "instagram_caption"):
            caption = str(p.get(channel, "")).strip()
            if question and question not in caption:
                caption += "\n\n" + question
            if tag_text and tag_text not in caption:
                caption += "\n\n" + tag_text
            p[channel] = caption
    return reviewed

def make_image(scene, visual_text, visual_format, destination):
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    style = {
      "infografia_bn":"Infografía educativa minimalista, blanco y negro, ilustraciones lineales sencillas, módulos claros, espacio negativo.",
      "reflexion_mono":"Fotografía editorial cinematográfica monocromática, sombras profundas, contraste elegante, emoción contenida.",
      "foto_cinematografica":"Fotografía realista cinematográfica cálida, luz natural, composición humana, tonos neutros y ocre.",
      "frase_editorial":"Fondo editorial minimalista cálido, textura sutil, composición elegante, mucho espacio negativo."
    }[visual_format]
    prompt = f"""Create one original vertical 4:5 editorial image, high quality, for a Colombian
Spanish-language wellbeing and family community. {style}
Scene: {scene}
Do not include any text, letters, typography, logos, watermark, collage, or UI. No copied
existing artwork. Leave clean negative space around the central subject. Natural, respectful,
non-stereotyped human representation. Output image only."""
    result = client.interactions.create(model=GEMINI_IMAGE_MODEL, input=prompt)
    image_data = getattr(getattr(result, "output_image", None), "data", None)
    if not image_data:
        for step in getattr(result, "steps", []) or []:
            candidate = getattr(step, "image", None) or getattr(step, "output_image", None)
            if candidate and getattr(candidate, "data", None):
                image_data = candidate.data
                break
    if not image_data:
        raise RuntimeError("Gemini no devolvió una imagen; no se crea una publicación sin creatividad.")
    raw = base64.b64decode(image_data)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    # La frase visual SIEMPRE queda integrada en la imagen final (no solo en el caption).
    # Se compone en una zona segura inferior, con ajuste automático para evitar recortes.
    with Image.open(destination) as source:
        im = source.convert("RGB")
        target_ratio = 4 / 5
        ratio = im.width / im.height
        if ratio > target_ratio:
            nw = int(im.height * target_ratio)
            left = (im.width - nw) // 2
            im = im.crop((left, 0, left + nw, im.height))
        elif ratio < target_ratio:
            nh = int(im.width / target_ratio)
            top = (im.height - nh) // 2
            im = im.crop((0, top, im.width, top + nh))
        im = im.resize((1080, 1350), Image.Resampling.LANCZOS)
        draw = ImageDraw.Draw(im, "RGBA")
        phrase = " ".join(str(visual_text).split()).strip()
        if not phrase:
            raise RuntimeError("La publicación no tiene frase visual; se cancela para no publicar una imagen sin texto.")
        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
        bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
        font_file = bold_path if visual_format == "infografia_bn" else font_path
        max_text_width = 900
        max_block_height = 410
        chosen = None
        for size in range(68, 39, -2):
            try:
                font = ImageFont.truetype(font_file, size)
            except OSError:
                font = ImageFont.load_default()
            lines, current = [], ""
            for word in phrase.split():
                candidate = f"{current} {word}".strip()
                if current and draw.textbbox((0, 0), candidate, font=font)[2] > max_text_width:
                    lines.append(current)
                    current = word
                else:
                    current = candidate
            if current:
                lines.append(current)
            boxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
            heights = [box[3] - box[1] for box in boxes]
            line_gap = max(10, int(size * 0.22))
            block_h = sum(heights) + line_gap * max(0, len(lines) - 1)
            widest = max((box[2] - box[0] for box in boxes), default=0)
            if widest <= max_text_width and block_h <= max_block_height:
                chosen = (font, lines, heights, line_gap, block_h, widest)
                break
        if chosen is None:
            raise RuntimeError("La frase visual no cabe en el área segura; se cancela la creatividad.")
        font, lines, heights, line_gap, block_h, widest = chosen
        pad_x, pad_y = 42, 34
        panel_w = min(1000, widest + 2 * pad_x)
        panel_h = block_h + 2 * pad_y
        panel_x = (1080 - panel_w) // 2
        panel_y = 1350 - 105 - panel_h
        panel_y = max(560, panel_y)
        panel_box = (panel_x, panel_y, panel_x + panel_w, panel_y + panel_h)
        if visual_format == "infografia_bn":
            draw.rounded_rectangle(panel_box, radius=26, fill=(255, 255, 255, 238), outline=(25, 25, 25, 220), width=3)
            fill, shadow = (18, 18, 18, 255), None
        else:
            draw.rounded_rectangle(panel_box, radius=26, fill=(0, 0, 0, 178), outline=(255, 255, 255, 90), width=2)
            fill, shadow = (255, 255, 255, 255), (0, 0, 0, 190)
        y = panel_y + pad_y
        for line, height in zip(lines, heights):
            box = draw.textbbox((0, 0), line, font=font)
            x = (1080 - (box[2] - box[0])) // 2
            if shadow:
                draw.text((x + 2, y + 3 - box[1]), line, font=font, fill=shadow)
            draw.text((x, y - box[1]), line, font=font, fill=fill)
            y += height + line_gap
        # Firma editorial discreta para dar consistencia de marca.
        signature = "ESENCIA DE HOY"
        try:
            small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
        except OSError:
            small = ImageFont.load_default()
        sw = draw.textbbox((0, 0), signature, font=small)[2]
        draw.text(((1080 - sw) // 2, 1298), signature, font=small, fill=(255, 255, 255, 220) if visual_format != "infografia_bn" else (25, 25, 25, 220))
        im.save(destination, "JPEG", quality=94, optimize=True)

def main():
    start = next_monday()
    posts = ask_openai(start)
    folder = OUT / "assets" / start.strftime("%Y-W%W")
    for i, p in enumerate(posts, 1):
        day_no = (i - 1) // 4 + 1
        slot_no = (i - 1) % 4 + 1
        img = folder / f"post-dia-{day_no:02d}-franja-{slot_no:02d}.jpg"
        make_image(p["image_scene"], p["visual_text"], p["format"], img)
        p["id"] = f"ESH-{start.strftime('%Y%m%d')}-D{day_no:02d}-H{slot_no:02d}"
        p["image"] = str(img.relative_to(ROOT)).replace("\\","/")
        p["status"] = "ready"
        p["timezone"] = "America/Bogota"
    OUT.mkdir(parents=True, exist_ok=True)
    cal = OUT / "calendario.json"
    old = json.loads(cal.read_text("utf-8")) if cal.exists() else []
    # Reemplaza solo la misma semana; conserva semanas anteriores y sus registros.
    old = [x for x in old if not (start.isoformat() <= x.get("date","") <= (start+dt.timedelta(days=6)).isoformat())]
    old.extend(posts)
    old.sort(key=lambda x:(x["date"],x["time"]))
    cal.write_text(json.dumps(old,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Semana generada: {start} a {start+dt.timedelta(days=6)}. {len(posts)} imágenes guardadas.")

if __name__ == "__main__":
    main()
