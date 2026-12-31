# Rutina automática de contenido de Esencia de Hoy

Creada el 29 dic 2026 por pedido de Luis: «yo solo sigo subiendo referencia y tú te encargas de subir a FB y a IG y por Buffer a TikTok». Esta hoja la sigue cualquier sesión de Claude (una conversación o una tarea programada) sin que Luis tenga que indicar nada. La estrategia que manda es `ESTRATEGIA-UNICA.md`; los moldes están en `contenido/referencias/MOLDES.md`.

## 1. Qué corre solo en GitHub (no necesita a Claude)
| Qué | Cómo | Cuándo |
|---|---|---|
| Publicar en Facebook e Instagram | Action «Publicar contenido» lee `contenido/calendario.json` y `contenido/estado.json` | Cada minuto mientras corre; se relanza sola |
| **Dibujar las ilustraciones de la serie «diaria» (IDs D+AAMMDD+1/2/3)** | Action «Ilustraciones gratis»: dibuja lo que Claude pide en `contenido/referencias/pedidos.json` con un modelo abierto (Z-Image Turbo; se comparó con FLUX.2 klein y dibuja más tierno, aunque tarda 25 minutos por imagen), sin claves ni pagos; deja 2 opciones en `contenido/referencias/ilustraciones/diarias/` | Al subir pedidos.json (unos 40 a 60 minutos) |
| Responder comentarios sencillos | `automatizacion/responder.py` dentro del mismo bucle | Cada 10 minutos |
| Medir y aprender | Action «Medir publicaciones» corre `automatizacion/aprender.py`: cifras por pieza en `contenido/resultados/AAAA-MM-DD.json` e informe en `contenido/resultados/informe.md` | Todos los días hacia las 8:00 (hora Colombia) |

## 2. Qué hace una sesión de Claude (lo que GitHub no puede)
GitHub no tiene el acceso a Buffer ni la creatividad para producir piezas nuevas. Por eso hay una tarea programada y la propia conversación con Luis.

**Al empezar cada sesión:**
1. Traer el repositorio `lufemaro01258791/guia-padre-hija` (si no está en el espacio de trabajo: `add_repo` con acceso de escritura, clonar y `git pull --rebase`). Solo se hace `git commit`, luego `git pull --rebase -q`, luego `git push`; nunca `--force`. No se corre `automatizacion/generador/build_all.py`. No se suben `cobros/` ni imágenes sueltas de la raíz.
2. Leer `contenido/estrategia/ESTRATEGIA-UNICA.md`, `contenido/estrategia/mejora-continua.md`, `contenido/referencias/MOLDES.md` y `contenido/resultados/informe.md`.

**A. Alimentar la cola de TikTok (en cada sesión; Buffer deja máximo 10 programadas):**
1. Con Buffer: organización `6b284468bb2dff02dfba8a6d`, canal TikTok `6b28456a01be4a856c8ecc93`. Contar las publicaciones programadas.
2. La cola ordenada por fecha es `contenido/tiktok-cola.json`. Una pieza ya está subida si los primeros 40 caracteres de su `texto` aparecen en una publicación del canal. Se saltan las ya subidas y las que ya pasaron de fecha.
3. Mientras haya menos de 10 programadas: comprobar que el video responde HTTP 200 (GitHub Pages tarda 1 a 2 minutos tras un push), `upload_asset` con la URL pública, y `create_post` (`schedulingType: automatic`, `mode: customScheduled`, `dueAt` con `-05:00`, `metadata.tiktok.title` con el `titulo`, `isBrandOrganic: true`). Texto exactamente el de la cola, **sin emojis**.
4. Nunca dejar borradores: o se programa o no se sube.
5. Vigilar la serie diaria: si para mañana faltan piezas `D…` en `contenido/calendario.json`, decirlo en el cierre. **No usar OpenAI ni Gemini por API: Luis no quiere pagar nada aparte de Claude (30 dic 2026).**
6. Los borradores con fecha a más de 48 horas no se programan todavía: ocuparían los 10 cupos que necesitan las piezas de cada día.

**A2. Serie diaria: 3 imágenes al día, 6:00, 12:00 y 20:20 (tarea programada «Esencia: 3 imágenes al día»):** todo con `automatizacion/esencia_diaria.py`.
1. `plan` muestra pedidos con ilustración lista, lo aprendido, espacios libres y frases usadas.
2. Mirar las 2 opciones de cada pedido, escoger, `armar`, mirar cada `post.jpg` y `integrar`. Si ninguna sirve se pone 0 y se vuelve a pedir con otra escena.
3. Escribir los textos de los espacios libres, `pedir` y subir: GitHub dibuja solo.

**B. Leer resultados (una vez al día como mucho):**
1. `git pull`. Leer `contenido/resultados/informe.md`. Si falta o tiene más de 2 días: `gh workflow run medir-publicaciones.yml` y esperar el informe (si el proxy no deja lanzarlo, se sigue con lo que haya).
2. TikTok: con `list_posts` y `get_post` (métricas) de las piezas publicadas hace 48 horas o más, escribir `contenido/resultados/tiktok.json` con `{"piezas": [{"id","fecha","hora","formato":"video","campana","molde","tema","objetivo","alcance":vistas,"reacciones","comentarios","compartidos","guardados"}]}` y rehacer el informe con `python3 automatizacion/aprender.py --solo-informe`.
3. Anotar en `mejora-continua.md` (tabla «Registro de lotes») qué se aprendió. Una pieza se compara con 48 horas y 300 de alcance; antes no se concluye nada.

**C. Producir el siguiente lote (cada domingo, o cuando el calendario de referencias tenga menos de 5 días por delante):**
1. Decidir con las reglas de `mejora-continua.md`: molde o tema que duplica la mediana en dos piezas → más de eso con otro ángulo; por debajo de la mitad en dos piezas → se baja o se cambia; un solo cambio (una hipótesis) por lote.
2. Escribir las piezas nuevas al final de `contenido/referencias/piezas.json` (el ID siguiente es el número después del último Q de `piezas.json`: hoy Q35, Q36…; campos explicados en `contenido/referencias/LEEME.md`). Frases propias, una sola idea, sin precio, sin frases ajenas.
3. Renderizar. **Piezas con personas o animales: con ilustración hecha con IA** (skill `Lovable:media`) y `desde_ilustracion.py`, método en `contenido/referencias/LEEME.md` (Luis rechazó los dibujos SVG por verse «de código»). Piezas solo de letra o baraja: `python3 -I anuncios/estilo-referencias/build_referencias.py /ruta/salida Q35 Q36` (las escenas están en `escenas.py`, `escenas_lote2.py`, `escenas_lote3.py` y `escenas_lote3b.py`; si la pieza trae `hora` y `hora_tt`, `agregar_calendario.py` las respeta; necesita Chrome en `/usr/bin/google-chrome`, Playwright, ffmpeg, numpy y Pillow). Las barajas de tarjetas (`plantilla: baraja`) salen como carrusel y tardan ~2 min por pieza. Mirar las imágenes antes de seguir: texto legible, nada tapado, ortografía.
4. Agendar: `python3 -I anuncios/estilo-referencias/agregar_calendario.py --desde AAAA-MM-DD --media /ruta/salida` (muestra el plan) y con `--aplicar` guarda. Deja una pieza al día en Facebook e Instagram (17:45) y en TikTok (19:45).
5. `python3 automatizacion/balanza.py` y mantener 70 % valor e identidad, 30 % venta. Las piezas de referencias no llevan bloque de precio.
6. Commit, `git pull --rebase -q`, push; esperar a Pages y comprobar HTTP 200 de `post.jpg` y `reel.mp4` de cada pieza nueva. Luego volver al paso A.

**D. Cuando Luis manda referencias nuevas por el chat:**
1. Mirar cada imagen, sacar el molde (gancho, imagen, resalte, invitación, firma) y anotarlo en `MOLDES.md` con una pieza propia por referencia. No se guardan las imágenes ajenas (repositorio público) ni se copian frases, logos o cuentas.
2. Seguir con los pasos C.2 a C.6 sin pedir permiso.
3. Contarle a Luis, en pocas líneas, qué quedó programado y cuándo.

## 3. Quién hace qué: las 15 funciones de la agencia de Esencia de Hoy
La lista completa y sus puertas de calidad están en `contenido/esencia/agencia-15-funciones.md`. Así se reparten en esta rutina:
| # | Función | Aquí lo hace |
|---|---|---|
| 1 | Director/a de estrategia | Claude, con `ESTRATEGIA-UNICA.md` y la balanza 70/30 |
| 2 | Radar de tendencias | **Luis**, con las referencias que manda; Claude las convierte en moldes (`MOLDES.md`) |
| 3 | Investigador de audiencia | Claude, con los comentarios y las preguntas que dividen (banco de ángulos en `MOLDES.md`) |
| 4 | Planificador editorial | `agregar_calendario.py` (una pieza al día, sin pisar horas) |
| 5 | Guionista de ideas | Claude: una idea por pieza, con hipótesis escrita en `piezas.json` |
| 6 | Copywriter | Claude: frase, pie de foto, pregunta |
| 7 | Especialista en hooks | Claude: primera línea corta; en video, el texto aparece antes de 1 s |
| 8 | Director de arte | Plantillas de `build_referencias.py` (tipografía, paleta, escena) |
| 9 | Diseñador visual | `build_referencias.py` (1080x1350 y 1080x1920) |
| 10 | Ilustrador e infografista | `anuncios/estilo-referencias/escenas.py` (escenas dibujadas con código) |
| 11 | Verificador de hechos y sensibilidad | Claude, antes de agendar: sin promesas médicas, sin culpa, sin atribuir frases a personas reales |
| 12 | Editor multiplataforma | `agregar_calendario.py`: Facebook e Instagram con emojis, TikTok sin emojis |
| 13 | Gestor de comunidad | `responder.py` para comentarios sencillos; lo demás queda en `contenido/comentarios.json` para Luis |
| 14 | Analista de rendimiento | `aprender.py` (Meta) y `tiktok.json` (Buffer) → `informe.md` |
| 15 | Experimentación y calidad | Una hipótesis por lote, regla de 48 h y 300 de alcance, revisión de enlaces y archivos |

## 4. Lo que esta rutina NUNCA hace
- Pagar anuncios ni presionar «Promocionar» (Meta o TikTok): lo hace Luis.
- Borrar publicaciones, escribir a clientes o contestar a mano comentarios sensibles.
- Entrar a Instagram o a otros sitios con la cuenta de Luis, o escribir contraseñas.
- Copiar piezas de otras cuentas o usar canciones de terceros (el sonido es original).
- Cambiar lo ya programado de otras campañas; solo se agrega lo nuevo.
