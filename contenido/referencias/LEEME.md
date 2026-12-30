# Bandeja de referencias (Esencia de Hoy)

**Para Luis:** mándame referencias por el chat (imágenes o videos que veas funcionando). Yo hago el resto: saco el molde, creo piezas propias con otros ángulos, las dejo programadas en Facebook e Instagram, subo el video a TikTok por Buffer, leo los resultados y ajusto el siguiente lote. No tienes que indicarme nada más.

**Por qué no se guardan las imágenes aquí:** este repositorio es público. Guardo lo que hace bien cada referencia (el molde) en `MOLDES.md`, no la imagen ni la frase de otra persona.

## Cómo está armado
```
referencia de Luis (chat)
   └─> MOLDES.md                 el molde y la pieza propia que le corresponde
         └─> piezas.json         la pieza: frases, escena, plantilla, sonido, pie de foto, hipótesis
               └─> anuncios/estilo-referencias/build_referencias.py   dibuja post.jpg, story.jpg y reel.mp4
                     └─> agregar_calendario.py                         calendario.json (FB/IG) + tiktok-cola.json (TikTok)
                           └─> Action «Publicar contenido»              publica FB e IG a la hora
                           └─> sesión de Claude + Buffer                sube el video a TikTok según el cupo
                                 └─> aprender.py → contenido/resultados/informe.md   qué repetir y qué cambiar
```
El paso a paso para cualquier sesión de Claude está en `contenido/estrategia/RUTINA-AUTOMATICA.md`.

## Campos de cada pieza en `piezas.json`
| Campo | Qué es |
|---|---|
| `id` | `Q01`, `Q02`… (las piezas de referencias llevan Q) |
| `molde` | El nombre del molde (por ejemplo «pregunta que divide») |
| `plantilla` | `legado`, `manuscrita`, `cita_fina`, `impacto`, `tiza`, `resaltador`, `calido_grande`, `debate`, `pared_grande`, `marco_acuarela`, `manuscrita_baja` o `baraja` (ver `build_referencias.py`; `baraja` vive en `build_baraja.py`) |
| `escena` | `camino`, `camino_rosa`, `casa_noche`, `arbol_niebla`, `jaula`, `piedra_tiza`, `colina_dos`, `papel`, `pared_calida`, `acuarela_marco` o `foto:img/archivo.jpg` (las dos últimas escenas nuevas viven en `escenas_lote2.py`) |
| `lineas` | Cada línea aparece sola en el video. `<em>`, `<b>`, `<mark>` y `<u>` resaltan (según la plantilla). En `debate` es una sola línea y `opciones` trae las respuestas cortas |
| `titulo`, `tarjetas`, `cierre`, `pie` | Solo `baraja`: título de la primera tarjeta; lista de `{texto, dibujo}` (una tarjeta cada una); texto de la tarjeta final (marca) y su pie. `titulo_dibujo` (opcional) elige el dibujo del título. Dibujos: `escuchar`, `ahi`, `promesa`, `rie`, `perdon`, `abrazo`, `creiste`, `respira`, `agua`, `hombros`, `mano_pecho`, `piensa`. `segundos` es lo que dura cada tarjeta (2,5 por defecto) |
| `audio` | `[modo, semilla]`: modo `calido`, `nostalgia` o `esperanza`. Música original sintetizada |
| `tema`, `balanza`, `objetivo` | Para medir: `crianza`, `familia`, `limites`, `autoestima`, `calma`; `identidad` o `valor`; `comentarios`, `compartidos`, `guardados` o `seguidores` |
| `hipotesis` | Qué creemos que pasará con esta pieza (se contrasta con el informe) |
| `emoji`, `gancho`, `cuerpo`, `pregunta`, `hashtags`, `titulo_tiktok` | Pie de foto. Facebook e Instagram llevan emoji; TikTok sale sin emojis |
| `fecha` | La pone `agregar_calendario.py` al agendar |

## Plantillas del lote 2
- `pared_grande` + escena `pared_calida`: frase grande arriba a la izquierda (la última línea en `<em>`, color óxido), firma pequeña debajo y dos figuras de espaldas abajo.
- `marco_acuarela` + escena `acuarela_marco`: la primera línea es el encabezado pequeño («Para guardar:») y las demás van centradas en el marco dorado; `<em>` pone la frase clave en cursiva granate. Máximo ~22 caracteres por línea.
- `manuscrita_baja` + `foto:`: letra manuscrita blanca abajo a la izquierda; `<b>` pone en amarillo el final. Usa una foto 4:5 (640×800 o más).

## La baraja de tarjetas (`baraja`)
Sale como **carrusel** en Facebook e Instagram (una tarjeta por lámina; se desliza como al pasar cartas) y como **reel** de ~25 s en TikTok. Archivos por pieza: `slide-1..N.jpg`, `post.jpg`, `story.jpg`, `cover.jpg`, `reel.mp4`. Instagram permite 10 láminas como máximo: título + 8 tarjetas + cierre. Para ver solo las láminas sin esperar el video: `SOLO_LAMINAS=1 python3 -I anuncios/estilo-referencias/build_referencias.py <carpeta> Q09`.

## Reglas de estas piezas
- Una sola idea, de 10 a 25 palabras, con una palabra resaltada.
- Sin bloque de precio. El enlace va en el primer comentario (Facebook), la bio (Instagram) y el perfil (TikTok), hacia la tienda con `utm_content` = ID de la pieza.
- Frases propias, firmadas «Esencia de Hoy». Sin promesas médicas, sin culpa, sin «padre soltero».
- Una pieza al día en cada red: Facebook e Instagram 17:45, TikTok 19:45.


## Campos opcionales de una pieza (lote 3)
- `hora` (FB/IG, por defecto 17:45) y `hora_tt` (TikTok, por defecto 19:45): para poner una pieza en una hora libre sin tapar otras.
- Las escenas nuevas están en `anuncios/estilo-referencias/escenas_lote3.py` y `escenas_lote3b.py` (se registran en `build_referencias.py`); las plantillas de texto, en `PLANTILLAS` del mismo archivo.


### Pieza armada con una imagen que ya trae las letras (Gemini u otra)
Si Luis manda una imagen 4:5 con el texto incluido, no se redibuja: `python3 -I anuncios/estilo-referencias/desde_imagen.py <imagen> <carpeta_nueva> <ID> --cajas "y0-y1@x0-x1,..." --audio nostalgia:61` deja `post.jpg`, `story.jpg`, `cover.jpg` y `reel.mp4` (las líneas aparecen una a una sobre la imagen sin texto). Las cajas van en coordenadas de la imagen a 1080x1350, una por aparición y la firma al final. Luego se copian a `contenido/media/<ID>/`.

### Pieza con ilustración hecha con IA (sin letras) y letras por código
Es el método por defecto desde el 30 dic 2026 para piezas con escena de personas o animales (los dibujos SVG de `escenas*.py` se ven «de código»).
1. Pedir la ilustración con la skill `Lovable:media` en el proyecto «Guía Crianza Conversiones» (id `a809c4d6-339f-4c9c-a170-6fbd214c0372`; la cuenta es gratuita, así que se piden varias imágenes en un solo mensaje): formato 4:5, **sin ningún texto**, estilo libro infantil en acuarela con línea de tinta sobre papel crema, personajes originales, y el espacio para las letras vacío (molde A: 58 % de arriba vacío; molde B: 28 % de arriba fundido en papel). Aclarar «solo medios, no cambies la app». Bajar cada archivo con `get_project_document` y `curl` del enlace firmado a una carpeta nueva.
2. Escribir la ficha `contenido/referencias/fichas/<ID>.json` (ver la cabecera de `desde_ilustracion.py`) y renderizar: `python3 -I anuncios/estilo-referencias/desde_ilustracion.py <ilustracion.png> <carpeta_nueva> <ID> <ficha.json>`.
3. Mirar `post.jpg` y una hoja de contacto del video; luego seguir con `agregar_calendario.py` como siempre.
