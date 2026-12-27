# Guía padre e hija: página de ventas

Página de ventas de una sola pieza (`index.html`). No necesita compilar nada.

## Cómo cambiar lo importante

Abre `index.html` y busca estos textos:

- Precio: `$9.000` (precio de lanzamiento desde el 27 dic 2026; antes $24.900) y `var PRICE=9000`
- Pixel de Meta: `var PIXEL_ID='2602798103507347'`
- Botón de Hotmart: `OFFER='cbk7i2s9'` y `CHECKOUT_URL`

## Titular según el anuncio

La página cambia el titular con el parámetro `a` de la dirección:

- `?a=A` primera menstruación
- `?a=B` mañanas sin peleas
- `?a=C` 50 frases
- `?a=D` plan de 30 días
- sin parámetro: titular general

## Contenido orgánico (30 días)

- `contenido/calendario.csv` y `calendario.json`: 30 piezas con fecha, archivos y textos para Facebook, Instagram, grupos y estado de WhatsApp.
- `contenido/textos.md`: los mismos textos para copiar.
- `contenido/media/ID/`: imágenes, carruseles y reels de cada pieza.
- `contenido/chatbot/instrucciones-whatsapp.md`: bloque para el agente de WhatsApp.
- `contenido/grupos/LEEME.md`: cómo publicar en grupos de Facebook.
- `automatizacion/LEEME.md`: cómo publicar solo en Facebook e Instagram.
- `automatizacion/generador/`: código que genera todo.

Enlace para la bio de Instagram:
`https://lufemaro01258791.github.io/guia-padre-hija/?a=D&utm_source=instagram&utm_medium=organic&utm_campaign=guia_padre_hija&utm_content=bio`
