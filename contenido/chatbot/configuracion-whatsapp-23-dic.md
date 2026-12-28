# Configuración de WhatsApp Business hecha el 23 dic 2026

Lo que quedó puesto desde WhatsApp Web (cuenta Esencia de hoy). Sirve para restaurar o repetir.

## Perfil de empresa
- Descripción (240 caracteres): «Guías prácticas con descarga al instante: crianza, juegos para conversar con peques, postres y Excel. Pago único en pesos con Wompi y garantía de 7 días. Escríbenos si tienes dudas. Si ya pagaste y no puedes descargar, envía tu comprobante.»
- Sitio web (único enlace): https://lufemaro01258791.github.io/guia-padre-hija/tienda/?o=whatsapp
- Sin catálogo de WhatsApp (el catálogo conectado a Meta no se toca).
- Pendiente de Luis: el correo del perfil es iluminamosmgcartagena@gmail.com (parece de otro negocio).

## Meta Business Agent
- Instrucciones: 4 bloques completos (archivos bloque-1.txt … bloque-4.txt de esta carpeta). Reemplazaron las versiones resumidas por Meta, que traían un enlace falso de Wompi.
- Respuestas (desde el 27 dic): «Personas que provienen de anuncios» = Responde la IA. «Todas las demás personas» = Responde la IA (antes: Sugiere la IA, por eso casi nadie recibía respuesta). «Mis contactos» = Desactivado.
- Conocimientos > Información de la empresa: descripción (857 caracteres, las 4 guías a la venta y Calma Mental próximamente), horario (todos los días, tienda digital) y sitio web.
- Conocimientos > Información de compra: Cómo y dónde comprar, Pago aceptado, Política de envíos y Política de devoluciones, todos reescritos sin el enlace falso de Wompi.
- Ejemplos de respuestas: la lista conserva ejemplos viejos de otros productos (Consola M15, Bota CIMA, Game TV Stick, breakers). Al intentar agregar ejemplos nuevos, WhatsApp respondió con error; no se pudo.

## Respuestas rápidas (escribir «/» en un chat)
- pagar: enlace de pago directo de «Criar a mi hija» (pagar.html con UTM whatsapp/asesora/guia_crianza).
- info: página de venta de «Criar a mi hija» con UTM.
- tienda: hub con ?o=whatsapp.
- descarga: pedir nombre, guía y comprobante para recuperar la descarga.
- garantia: garantía de 7 días y cómo pedirla.
- gracias: ya existía.

## Actualización 24 dic: imágenes del agente (Conocimientos → Información del producto)
Cada entrada lleva su imagen (tarjeta horizontal) y en «Detalles» cuándo compartirla. Las tarjetas viven en `anuncios/crianza-v2/bot/` (JPG 1080x1350 `BOT_01..08` y la versión viva `tarjeta.html?c=N`, que se usa para subirlas desde el navegador).
- Guía «Criar a mi hija» ($24.900 COP, antes decía $14.900): Qué trae (BOT_01), Por dónde empiezo (BOT_04), Los 5 bonos (BOT_05), Página por dentro (BOT_08).
- Cómo pagar y recibir la guía (BOT_02), Garantía de 7 días (BOT_03), Ayuda para descargar (BOT_07).
- Precio especial: solo si dicen que está cara (BOT_06, $17.900, una sola vez, regla 5).
Bloque 6 de instrucciones (`bloque-6.txt`): primeras respuestas de los botones nuevos del saludo («¿Qué incluye la guía?», «¿Cómo pago y la recibo?», «Tengo una duda») y reglas para compartir imágenes (una por mensaje, sin repetir, siempre con una sola pregunta).
