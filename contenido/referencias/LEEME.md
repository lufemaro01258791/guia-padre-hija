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
| `plantilla` | `legado`, `manuscrita`, `cita_fina`, `impacto`, `tiza`, `resaltador`, `calido_grande` o `debate` (ver `build_referencias.py`) |
| `escena` | `camino`, `camino_rosa`, `casa_noche`, `arbol_niebla`, `jaula`, `piedra_tiza`, `colina_dos`, `papel` o `foto:img/archivo.jpg` |
| `lineas` | Cada línea aparece sola en el video. `<em>`, `<b>`, `<mark>` y `<u>` resaltan (según la plantilla). En `debate` es una sola línea y `opciones` trae las respuestas cortas |
| `audio` | `[modo, semilla]`: modo `calido`, `nostalgia` o `esperanza`. Música original sintetizada |
| `tema`, `balanza`, `objetivo` | Para medir: `crianza`, `familia`, `limites`, `autoestima`, `calma`; `identidad` o `valor`; `comentarios`, `compartidos`, `guardados` o `seguidores` |
| `hipotesis` | Qué creemos que pasará con esta pieza (se contrasta con el informe) |
| `emoji`, `gancho`, `cuerpo`, `pregunta`, `hashtags`, `titulo_tiktok` | Pie de foto. Facebook e Instagram llevan emoji; TikTok sale sin emojis |
| `fecha` | La pone `agregar_calendario.py` al agendar |

## Reglas de estas piezas
- Una sola idea, de 10 a 25 palabras, con una palabra resaltada.
- Sin bloque de precio. El enlace va en el primer comentario (Facebook), la bio (Instagram) y el perfil (TikTok), hacia la tienda con `utm_content` = ID de la pieza.
- Frases propias, firmadas «Esencia de Hoy». Sin promesas médicas, sin culpa, sin «padre soltero».
- Una pieza al día en cada red: Facebook e Instagram 17:45, TikTok 19:45.
