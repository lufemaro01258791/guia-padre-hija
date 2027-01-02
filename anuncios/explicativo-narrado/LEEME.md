# Videos explicativos con voz hablada — gratis y con código

Hace videos como el reel de referencia («Nunca estaciones así…»): una voz cuenta el tema, subtítulos palabra por palabra, palabras clave en 3D (rojo = error, dorado = atención, verde = solución), cambio de imagen cada 2 a 4 s y un final que vuelve al inicio (ciclo). Molde y análisis: `anuncios/estilo-explicativo/MOLDE-EXPLICATIVO-CICLO.md`.

**Costo: cero.** No usa Google Flow, ni Lovable, ni ElevenLabs, ni música ni sonidos de terceros.

## Piezas
| Archivo | Qué hace |
|---|---|
| `guiones/E0X-….json` | El guion: una lista de «beats». Cada beat = una frase + la escena que se dibuja + el título 3D y la palabra en que aparece. |
| `voz.py` | Voz hablada con Kokoro (Apache 2.0) vía sherpa-onnx. Voces: `alex` (hombre), `santa` (hombre), `dora` (mujer). |
| `hacer_video.py` | Todo el proceso: voz → sincroniza las palabras (Whisper local) → dibuja → mezcla audio → `reel.mp4` + `cover.jpg`. |
| `render.py` | Dibuja cada cuadro con Chrome y lo manda a ffmpeg. También saca cuadros de prueba (`--cuadros 0.5,3,7`). |
| `motor.html` | Las escenas dibujadas con código (vaso, olla, taza, sobre, frutas, lata, nevera, reloj, enzima, ✓ y ✗) y los títulos/subtítulos. |
| `fuentes/` | Poppins y Lilita One (licencia SIL OFL, libres). |

## Preparación (una sola vez por entorno de trabajo)
```bash
pip install --break-system-packages --target ~/sherpa_1x "sherpa-onnx==1.13.8"   # la 2.x quitó el motor fonético del español
mkdir -p ~/modelos/kokoro && curl -L -o ~/modelos/kokoro/k.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2
tar -xjf ~/modelos/kokoro/k.tar.bz2 -C ~/modelos/kokoro       # 350 MB
export SHERPA_1X=~/sherpa_1x KOKORO_DIR=~/modelos/kokoro/kokoro-multi-lang-v1_0
# ya vienen instalados: faster-whisper (con el modelo small en caché), playwright + Chrome, ffmpeg, numpy
```
El modelo baja de GitHub (está permitido en la red del entorno). No se guarda en el repositorio.

## Hacer un video
```bash
python3 -I hacer_video.py guiones/E02-….json /ruta/NUEVA/salida          # voz gratis
python3 -I hacer_video.py guiones/E02-….json /ruta/NUEVA/salida --audio voz_de_alguien.mp3   # con una voz humana que grabes o generes
```
- Con `--audio` se usa esa voz (tu voz, Google AI Studio gratis, etc.) y los subtítulos y las escenas se sincronizan solos con Whisper. El guion debe decir lo mismo que el audio.
- La carpeta de salida debe ser nueva. Tarda unos 2 minutos para 45 s de video (2 CPU).
- Ver el resultado antes de publicar: sacar cuadros cada 2,5 s y mirar una hoja de contacto.

## Escribir un guion nuevo
0. **Paso 0 (siempre):** leer los resultados de los 3 últimos videos con voz e investigar qué funciona hoy en Instagram, Facebook y TikTok; elegir un tema con otro ángulo, educativo y no necesariamente de nuestros productos (ver `anuncios/estilo-explicativo/MOLDE-EXPLICATIVO-CICLO.md`, sección 4b).
1. Partir del esqueleto de `MOLDE-EXPLICATIVO-CICLO.md` (sección 5) y de un **dato real** del producto.
2. 110 a 165 palabras (hasta ~50 s; el video de referencia dura 66 s), frases cortas, números en letras. La última frase debe poder leerse pegada a la primera.
3. Cada beat usa una escena de `motor.html` (`hook, paga, lista, mal1, mal2, mal3, pregunta, e1, e2, e3, lata, intro, s1, s2, s3, s4, cierre` (postre en vaso) y `p_hook, p_paga, p_mal1, p_mal2, p_mal3, p_pregunta, p_e1, p_e2, p_e3, p_costo, p_s1, p_s2, p_s3, p_s4, p_cierre` (propósitos de año)). Para un tema nuevo se agregan escenas en `motor.html` (funciones `S.nombre`), con los mismos iconos y colores.
4. Título: `{"en": "<palabra en la que aparece>", "texto": "...", "color": "rojo|dor|ver", "dur": segundos}`.

## Límites honestos
- **No puedo oír la voz.** Se revisa por transcripción (que coincida con el guion: 96–97 %) y, sobre todo, la tiene que oír Luis. Si suena muy robótica, se cambia de voz (`voz` en el guion) o se usa `--audio` con una voz humana.
- El estilo es de gráficos planos con colores con significado, no de ilustración realista como el de la referencia. Cada tema nuevo necesita sus dibujos en `motor.html`.
- Los subtítulos se sincronizan con Whisper: puede fallar en nombres raros; se ve en el informe («% de palabras que coinciden»).
