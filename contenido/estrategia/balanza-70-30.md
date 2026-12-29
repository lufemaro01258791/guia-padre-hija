# Balanza de contenido: 70 % valor e identidad, 30 % venta

Vista completa de la estrategia: `contenido/estrategia/ESTRATEGIA-UNICA.md`.

Decisión de Luis (lunes 28 dic 2026, 3:36 p. m.): no llenar el calendario solo con piezas de venta. Se publica mucho contenido de valor, se construye identidad (que el público se vea reflejado) y una parte, y solo una parte, vende. Lo que ya estaba programado se queda; la regla vale para todo lo nuevo.

## Los tres tipos de publicación
1. **Valor** (enseña): un ejercicio, una receta, una frase para decir, una lista guardable. Sirve aunque la persona nunca compre.
2. **Identidad** (conecta): la persona piensa «esto me pasa a mí». Citas emocionales, listas con humor, «cosas que solo vive un papá de una hija». Siguen el estilo de `anuncios/estilo-citas/ESTILO-CITAS-EMOCIONALES.md`.
3. **Venta** (invita a comprar): una sola idea (qué incluye, para quién es, prueba, precio, cómo pagar). Sigue `anuncios/ESTRUCTURA-CREATIVOS.md`.

## La regla
- De cada 10 publicaciones, **7 son valor o identidad y 3 son venta**. Se cuenta por semana y por red.
- Una pieza de valor o identidad **no lleva el bloque de precio** (lo que incluye, $9.000, garantía, medios de pago). Termina con una sola línea suave, por ejemplo: «Si quieres la guía, escribe GUÍA por WhatsApp». El bloque completo es de las piezas de venta.
- Una pieza de venta no se disfraza de valor: dice con claridad qué se vende y cuánto cuesta.
- Las ventas no van en días seguidos; se reparten (por ejemplo, martes, jueves y sábado por la noche).
- En reels: de cada 10, 7 enseñan o conectan y 3 venden. Los primeros 10 de Calma Mental salieron 5 y 5 (M01 a M10); el próximo lote sigue 7 y 3.

## Cómo se revisa
`python3 automatizacion/balanza.py` lee los calendarios y cuenta por semana: valor, identidad, valor con bloque de precio y venta. Marca «mucho precio» si las piezas con precio pasan del 30 % de la semana. La línea editorial de comunidad (`contenido/esencia/`, una pieza al día desde el 4 de enero) cuenta como identidad.

## Estado al 28 dic 2026 (lo programado hasta el 14 feb)
| Semana | Piezas | Venta | Valor o identidad con precio | Aviso |
|---|---|---|---|---|
| 28 dic | 32 | 5 (16 %) | 4 | cumple |
| 4 ene | 12 | 0 | 4 (33 %) | mucho precio |
| 11 ene | 14 | 3 (21 %) | 5 (57 % en total) | mucho precio |
| 18 ene | 14 | 0 | 2 (14 %) | cumple |
| 25 ene | 11 | 1 (9 %) | 1 (18 %) | cumple |
| 1 feb | 10 | 0 | 1 (10 %) | cumple |
| 8 feb | 9 | 0 | 3 (33 %) | mucho precio |

Si la línea editorial publica sus 7 piezas semanales (sin precio) desde el 4 de enero, la semana del 4 baja a 21 % con precio y la del 11 queda en 38 %. Esa línea todavía no tiene calendario generado: se genera el domingo 3 de enero a las 6 p. m. y necesita las claves de Gemini y OpenAI en GitHub (no se pueden ver desde aquí). Se dejó lo programado como estaba.

## Citas en video con letra y sonido (Z01–Z10) · 28 dic 2026
- 10 videos 9:16 con frase, carta a mano o nota de cuaderno, y música original hecha desde cero (sin canciones de terceros, sin riesgo de derechos). Código: `anuncios/citas-sonido/` (`build_citas.py`, `audio_citas.py`, `agregar_calendario.py`).
- Orden y balanza: 7 de valor e identidad + 3 de venta (Z08, Z09, Z10), una por día a las 14:30 del 29 dic al 7 ene. Las de valor llevan una sola línea suave de WhatsApp, sin bloque de precio.
- Facebook e Instagram: ya en `contenido/calendario.json` (campana `citas`).
- TikTok: la cola está en `contenido/tiktok-cola.json`. Buffer deja máximo 10 programadas y el canal estaba lleno; cada vez que se publique una se sube la siguiente pieza de la cola (si su texto no aparece ya en Buffer). Pendiente al 28 dic: las 10.

## Fábulas animadas (estilo nuevo) · 28 dic 2026
Receta en `anuncios/estilo-fabula/ESTILO-FABULA-ANIMADA.md`. Cuentan como **identidad y valor** (sin bloque de precio, cierre con palabra clave a WhatsApp). Primeros guiones listos: F1 crianza («El erizo que se cerraba») y F2 Calma Mental («La olla sin válvula»). Pendiente: las imágenes de las escenas (las genera Luis en Flow) y la primera medición contra Z01–Z10 y el explicativo de 24 s.

## Reto con contador y niveles (estilo nuevo) · 29 dic 2026
Receta en `anuncios/estilo-reto/ESTILO-RETO-CON-NIVELES.md`. Cuenta como **valor e identidad** (sin precio; pregunta final para comentar y una línea chica de WhatsApp). Primeras piezas hechas (generador propio, sin Flow): **T01** «Exhala largo» de Calma Mental (valor, 41 s, 29 dic 21:30) y **T02** «¿Tu cabeza no se apaga de noche?» (venta con prueba de 10 s y oferta, 26 s, 4 ene 20:30; la semana del 4 ene queda con 2 ventas de 17 piezas = 12 %). Pendiente: comparar contra Z01–Z10, la fábula y el explicativo de 24 s.

**T03** «Reto de escucha» (crianza, valor e identidad, 45 s, sábado 9 ene 20:30, sin precio): cae en la semana del 4 ene (sin precio: no suma al aviso de «mucho precio» que esa semana ya tiene). Línea de TikTok: sin emojis, en `contenido/tiktok-cola.json`.
