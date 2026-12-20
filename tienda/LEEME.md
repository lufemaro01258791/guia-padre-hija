# Tienda de Esencia de Hoy (el único enlace del perfil)

Un solo enlace en TikTok, Instagram, Facebook y WhatsApp:
`https://lufemaro01258791.github.io/guia-padre-hija/tienda/?o=<red>` con red = `tiktok`, `instagram`, `facebook` o `whatsapp`.

## Cómo funciona
- Todos los productos viven en `productos.json`. La página `index.html` se arma sola con `python3 tienda/construir.py` (no se edita a mano).
- El producto con `"foco"` sale primero, marcado «Destacado», con botón «Ver detalles» y enlace «Ir directo al pago». Los demás salen debajo.
- Para dirigir a alguien a un producto concreto sin cambiar nada, se agrega `&p=<id>` al enlace: `.../tienda/?o=instagram&p=kit`. La tienda pone ese producto primero solo para esa persona.
- Cada enlace que sale de la tienda lleva UTM: `utm_source=<red>`, `utm_medium=tienda`, `utm_campaign=<campaña del producto>`, `utm_content=tienda_<id>` (y `_directo` si es el pago directo).

## Tareas de siempre
- Cambiar el producto destacado: `python3 tienda/construir.py --foco postres` (o `guia`, `kit`, o el id nuevo), commit y push.
- Agregar un producto: copiar un bloque de `productos.json`, cambiar `id`, textos, `precio` (entero en COP), `url` (página de ventas, termina en `/`), `comprar` (página de pago directo), `campana` y subir la portada a `tienda/img/`. Sin portada sale un cuadro con el nombre. Con `"estado": "pronto"` sale como «Próximamente» sin enlace.
- Quitar un producto de la vitrina sin borrar su página: ponerle `"estado": "pronto"` o borrar su bloque.

## Reglas
- El destacado siempre es un producto activo.
- Un anuncio o publicación habla de UN solo producto: el enlace del anuncio va a la página de ventas de ese producto; las publicaciones orgánicas mandan al perfil (tienda con `&p=` del producto).
- Sin testimonios inventados, sin escasez falsa, sin promesas de ingresos ni médicas.
