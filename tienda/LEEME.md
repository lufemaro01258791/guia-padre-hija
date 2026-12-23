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

## Panel del propietario y registro de visitas
- Panel: `tienda/admin/` (usuario y contraseña; los datos solo los entrega Supabase al propietario). El código es público, los datos no.
- `tienda/registro.js` va en todas las páginas (`<script src="/guia-padre-hija/tienda/registro.js" defer>`), también en las de `concilia-tu-banco`. Una página nueva necesita esa línea y su producto en `registro.js`, en `public.registrar`, en `public.clave_producto` y en el panel.
- Los nombres de los anuncios del panel salen de `utm_content` (lista `AD` en `admin/index.html`). Cada anuncio debe llevar un `utm_content` distinto.
- Eventos para Meta: PageView, ViewContent, AddToCart, InitiateCheckout, Purchase y `LectorInteresado` (30 s de lectura y media página). Llevan `external_id` anónimo.
- Las visitas con `localStorage.eh_interno = 1` (el dueño) no se cuentan ni se mandan a Meta.
