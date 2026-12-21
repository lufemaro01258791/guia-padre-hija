# Publicación automática en Facebook e Instagram

El calendario está en `contenido/calendario.json`: 30 piezas de la guía (del 18 de diciembre de 2026 al 16 de enero de 2027, a las 7:00 p. m. hora de Colombia) y 14 piezas del kit de conciliación bancaria, K01 a K14 (del 21 de diciembre al 3 de enero, a las 12:30 p. m.). Las del kit llevan `campana: kit`: el enlace va en el primer comentario de Facebook y las respuestas automáticas usan el enlace del kit, no el WhatsApp de la guía. No vuelvas a correr `generador/build_all.py` sin conservar las piezas K. Hay tres formas de publicarlo. Elige una.

## Opción A: Windsor.ai for Social Media (la más fácil)
Conectas ese servicio una vez (botón "Conectar" en Claude, inicias sesión con Facebook) y Claude programa y publica desde el chat, sin tokens ni código. Depende de lo que permita tu plan de Windsor.

## Opción B: GitHub Actions (gratis y 100 % automática)
El archivo `.github/workflows/publicar.yml` deja corriendo `automatizacion/bucle.py` durante unas 5 h 30 min: cada minuto trae el calendario más nuevo y publica lo que toque con `automatizacion/publicar.py`, y antes de empezar deja en cola la siguiente ejecución para que nunca se corte (el reloj de GitHub corre solo cada 3 a 8 horas, por eso no se usa para la hora exacta; queda como respaldo). Una pieza que se pida manualmente (`solo`) sale aparte, al instante. Falta una sola cosa: tres secretos de Meta.

1. La cuenta de Instagram debe ser profesional y estar vinculada a la Página Esencia de Hoy.
2. En developers.facebook.com crea una app tipo "Empresa" (o usa la que ya tengas).
3. En el Explorador de la API Graph elige esa app y genera un token de usuario con estos permisos: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_manage_engagement`, `instagram_basic`, `instagram_content_publish` y `publish_video`.
4. Cambia ese token por uno de larga duración (`/oauth/access_token?grant_type=fb_exchange_token&client_id=ID_APP&client_secret=SECRETO_APP&fb_exchange_token=TOKEN`) y pide `/me/accounts`. El `access_token` que aparece junto a tu Página es el token de la Página.
5. Pide `/1309500362252311?fields=instagram_business_account`. El `id` que sale es el IG_USER_ID.
6. En GitHub: Settings, Secrets and variables, Actions, New repository secret. Crea tres:
   - `META_PAGE_TOKEN`: el token de la Página.
   - `FB_PAGE_ID`: `1309500362252311`
   - `IG_USER_ID`: el número del paso 5.
7. Pestaña Actions, "Publicar contenido", Run workflow: primero con `prueba = true`, luego con `solo = R01` para ver una publicación real.

Notas:
- Mientras la app esté en modo desarrollo y tú seas administrador de la app y de la Página, publicas en tus propias cuentas sin pasar la revisión de Meta.
- Los archivos los descarga Meta desde GitHub Pages (`MEDIA_BASE`). Si Meta no los puede leer, cambia `MEDIA_BASE` por `https://raw.githubusercontent.com/lufemaro01258791/guia-padre-hija/main/`.
- Una pieza vencida hace más de 36 horas no se publica sola. Puedes lanzarla con `solo`.
- `contenido/estado.json` guarda qué ya se publicó y los errores.
- Los reels salen con pista de audio en silencio. Si quieres música, agrégala desde la app al publicar a mano.

## Opción C: a mano con Meta Business Suite
Abre `contenido/textos.md` (o la hoja `calendario.csv`), copia el texto, sube el archivo de la carpeta `contenido/media/ID/` y programa la publicación. Toma unos 3 minutos por pieza.

## Grupos de Facebook y estado de WhatsApp
Siempre son a mano. Ver `contenido/grupos/LEEME.md`. Los archivos para el estado de WhatsApp están en la columna `whatsapp_estado_medios` del calendario (formato vertical).

## Respuestas automáticas a comentarios
El mismo bucle (`automatizacion/bucle.py`) revisa cada 10 minutos los comentarios de las publicaciones de los últimos 14 días y responde con `automatizacion/responder.py`.
- Pide información, precio o enlace: responde con el WhatsApp (en Facebook con enlace y código Ref, en Instagram con el número).
- Pregunta por la edad de la hija (de 3 a 17 años): responde que la guía la cubre y manda al WhatsApp.
- Comentario corto (gracias, emoji, "excelente"): agradece.
- Todo lo demás (abuso, violencia, custodia, quejas, preguntas, comentarios largos): no responde y lo anota en `contenido/comentarios.json`, lista `revisar`, para contestarlo a mano.
- Nunca responde dos veces ni a la propia Página. Solo comentarios principales de los últimos 3 días.
- Para leer comentarios el token necesita `pages_read_user_engagement` (Facebook) e `instagram_manage_comments` (Instagram), además de los permisos de publicar.
- Para lanzarlo a mano: Actions, "Responder comentarios", Run workflow (por lo demás lo hace el bucle).
- Prueba sin publicar: Run workflow con `prueba = true`.
