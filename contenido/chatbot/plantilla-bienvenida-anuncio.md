# Plantilla de bienvenida del anuncio de WhatsApp (guía «Criar a mi hija»)

> **Versión 4 (24 dic 2026, campaña V2 AMPLIO):** una plantilla por anuncio en `saludo-v4/*.json` con botones de acción (comprar, qué incluye, cómo pago y recibo, duda). Esta versión 2 queda como referencia de la campaña pausada «DIC 23».

**Versión 2, aplicada el 24 dic 2026** a los 5 anuncios de la campaña «CRIANZA | WHATSAPP | COLOMBIA | DIC 23» (id 120250087527130027).
Motivo del cambio: la versión 1 abría con el precio, un enlace y «¿La quieres comprar o te cuento qué incluye?», que sonaba a que la persona ya venía decidida a pagar. En 5 conversaciones nadie interactuó con el bot. La versión 2 abre con una pregunta suave, sin precio ni enlace.
La versión 1 quedó respaldada en `respaldo/saludo-anuncios-23dic.json` (se puede restaurar con la acción `set_page_welcome_message` de Windsor).
Meta limita cada texto a 300 caracteres. Los enlaces llevan `utm_source=whatsapp&utm_campaign=wa_anuncio` para medir en el panel admin.

## Saludo (164 caracteres)
¡Hola! 👋 Gracias por escribir a Esencia de Hoy. Cuéntame, ¿qué fue lo que te llamó la atención del anuncio? Toca una opción o escríbeme con tus palabras y te ayudo.

## Botones (respuestas)
1. «¿Qué hago cuando se enoja?» (214 caracteres) → Para esos momentos la guía tiene el capítulo 3 (Confianza y comunicación) y el Bono 2 con 50 frases para conectar. Cuéntame, ¿pasa más en las mañanas, en las noches o en otro momento? Así te digo por dónde empezar.
2. «Quiero ver una muestra» (219 caracteres) → Claro 😊 Aquí ves páginas de ejemplo, los capítulos y los bonos:
https://lufemaro01258791.github.io/guia-padre-hija/?utm_source=whatsapp&utm_campaign=wa_anuncio

Cuando la veas, cuéntame qué parte te interesó y te ayudo.
3. «¿Qué incluye la guía?» (221 caracteres) → La guía «Criar a mi hija» tiene 68 páginas en 15 capítulos (frases para cuando se enoja, rutinas, límites y un plan de 30 días) y 5 bonos para imprimir. Son 107 páginas en PDF. ¿Qué situación te gustaría resolver primero?
4. «Quiero comprar la guía» (279 caracteres) → ¡Listo! 👇 Paga aquí con Nequi, Bancolombia, PSE o tarjeta:
https://lufemaro01258791.github.io/guia-padre-hija/pagar.html?utm_source=whatsapp&utm_campaign=wa_anuncio

$24.900 COP, pago único y garantía de 7 días. Al salir «Pago aprobado», toca «Volver al comercio» para descargar.

## Los 5 anuncios (imagen 9x16, botón «Enviar mensaje de WhatsApp»)
| Anuncio | Título | Id |
|---|---|---|
| A | Qué decir cuando se enoja | 120250087532080027 |
| B | La noche en 20 minutos | 120250087534150027 |
| C | La trenza de tres, paso a paso | 120250087534330027 |
| E | 10 minutos al día, sin pantallas | 120250087534660027 |
| O | 68 páginas + 5 bonos para imprimir | 120250087534980027 |

Conjunto 120250087527580027 ($20.000 COP al día, Colombia, hombres de 25 a 55, celular, Facebook e Instagram en Reels e historias). El cambio de saludo no tocó presupuesto, público ni estado de los anuncios.

## Cómo medir
- Conversaciones iniciadas por anuncio (Meta). Antes del cambio: 5 conversaciones, $7.128 COP, $1.426 por conversación (23 dic 16:50 a 24 dic).
- Visitas a `pagar.html` desde `whatsapp` en el panel admin.
- Pedidos pagados con `fbp`/`fbc` en la tabla `pedidos`.
- Regla de decisión: no juzgar el canal antes de unas 20 a 30 conversaciones con el saludo nuevo.
