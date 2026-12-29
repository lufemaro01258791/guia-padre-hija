# Estructura de creativos de Esencia de Hoy (regla de Luis, 27 dic 2026)

Vale para todos los productos, creados y por crear. Complementa el estilo de las citas emocionales (`anuncios/estilo-citas/ESTILO-CITAS-EMOCIONALES.md`): las citas son para conversar y emocionar; esta estructura es para **vender**.

## Imagen de venta (post 1080x1350 y story 1080x1920)
1. **Imagen clara de lo que se vende**: ilustración, dibujo o foto real del producto (en digitales: portada y páginas reales de la guía). Que llame la atención.
2. **Título claro** que toca un dolor o da una solución.
3. **Características y lo que incluye**, en pocas líneas.
4. **Precio claro** (precio de hoy grande; «antes» solo si es el precio anterior real).
5. **WhatsApp: 311 708 2179** (wa.me/573117082179).
6. **Llamado a la acción** (orgánico: «Compra en el link del perfil»; anuncio de TikTok: «Toca el botón de abajo»).

Elementos extra acordados:
- Condiciones de compra a la vista: pago único, descarga al instante, garantía de 7 días.
- Aviso corto en temas de bienestar: «Material educativo. No reemplaza a un profesional de la salud.»
- Story: el contenido termina antes de y=1670 y empieza después de y=150 (márgenes seguros de TikTok, Reels y Stories).
- Una sola idea por imagen; texto grande que se lea en el celular.
- Nada de marcas de terceros, promesas médicas ni testimonios inventados.

Herramienta: `anuncios/plantilla-producto/build_producto.py` + un JSON por producto en `anuncios/plantilla-producto/productos/`. Ejemplo: `anuncios/calma-mental/P01/` (post.jpg y story.jpg).

## Video (9:16, 25 a 40 s, con sonido suave y subtítulos)
1. **Gancho (0–3 s)**: lo que hago, tocando un dolor o dando una solución.
2. **Beneficio** claro.
3. **Prueba**: testimonio real, o una demostración (ejercicio hecho en el video), páginas reales del producto, un estudio con nombre, números reales.
4. **Presentar el producto** (portada y lo que incluye) con el precio.
5. **CTA claro** para adquirirlo, con el WhatsApp en la tarjeta final.

Reglas de la prueba: solo testimonios reales y con permiso de la persona (capturas de mensajes sin datos personales). Mientras no haya, se usa demostración, páginas por dentro o estudios citados con sus límites.

## Reutilización
Cada creativo sirve para: anuncio, contenido orgánico (TikTok, Instagram, Facebook), imágenes del agente de WhatsApp y la página de ventas.

## Estilos de contenido orgánico disponibles (para valor e identidad)
Cada receta tiene su carpeta; se escoge según el objetivo de la pieza y se mide con `contenido/estrategia/mejora-continua.md`.
- **Citas emocionales** (imagen o video con letra y sonido): `anuncios/estilo-citas/ESTILO-CITAS-EMOCIONALES.md` y `anuncios/citas-sonido/`.
- **Explicativo de viaje con contador** (24 s, 3 clips de Flow): `anuncios/estilo-explicativo/ESTILO-EXPLICATIVO-VIRAL.md`.
- **Fábula animada que termina en ti** (40 a 46 s, imágenes ilustradas + subtítulos palabra por palabra + giro al espectador + cierre con palabra clave): `anuncios/estilo-fabula/ESTILO-FABULA-ANIMADA.md` y su molde para llenar `anuncios/estilo-fabula/MOLDE-FABULA.md` (la duración se ajusta al tema: 24 a 60 s).
- **Reto con contador y niveles** (40 a 70 s, una sola pantalla sin cortes, la persona lo hace en vivo, cierre con pregunta que se contesta con un número): `anuncios/estilo-reto/ESTILO-RETO-CON-NIVELES.md`. Primer guion: «Exhala largo» para Calma Mental (sin aguantar el aire). Ya se genera con código propio (`anuncios/estilo-reto/build_reto.py`): T01 enseña y T02 vende (Calma Mental) y T03 enseña (crianza: reto de escucha de 30 s con 4 gestos, `build_reto_crianza.py`). La estrategia completa está en `contenido/estrategia/ESTRATEGIA-UNICA.md`.
