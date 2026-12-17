# Generador de contenido

Fuente de todas las piezas. Para cambiar un texto, un precio o una fecha: edita `content.py` y vuelve a generar.

- `content.py`: las 30 piezas (frases, pasos, textos de cada red, precio, fechas).
- `common.py`, `render_img.py`, `render_reel.py`: imágenes, carruseles y reels (Pillow + ffmpeg).
- `build_all.py`: genera `contenido/media/`, `calendario.json`, `calendario.csv` y `textos.md`.

Requisitos: Python 3, Pillow, ffmpeg y las fuentes Bitter y Source Sans 3 (rutas en `common.py`).

Regenerar todo: `python3 build_all.py`
Regenerar solo textos y calendario, sin imágenes ni videos: `python3 build_all.py --textos`

Todas las frases salen de la guía y los bonos. No hay testimonios ni cifras inventadas.
