# Mejora continua del contenido (28 dic 2026)

La hoja que manda es `contenido/estrategia/ESTRATEGIA-UNICA.md`; esta explica cómo se mide y se decide.

Regla de Luis: la estrategia se ajusta siempre con los resultados de las mismas publicaciones. Se hace cada vez que se abre una conversación, sin pedir permiso.

## Qué se mira, por pieza
- TikTok (Buffer, `get_post` con métricas): vistas, segundos promedio vistos, reacciones, comentarios, compartidos.
- Página (Supabase, tabla `sesiones`, por `fuente`, `medio` y `anuncio` = utm_content): visitas, segundos activos, clics en comprar y en WhatsApp.
- Ventas: pedidos con estado `pagado` (y los pagos por WhatsApp/Nequi que Luis cuente).
- Facebook e Instagram orgánicos: Windsor no tiene esas cuentas conectadas, así que se mira por el Administrador de Meta o lo que Luis pase.

## Línea base al 28 dic 2026
- TikTok orgánico, 3 piezas con datos: «10 minutos. Tú eliges.» (video 11,6 s) 96 vistas, 2,69 s vistos de promedio, 1 reacción; «La trenza de tres» (video 11,4 s) 213 vistas, 4,21 s, 2 reacciones; tarjeta «Nadie me entiende» (imagen) 128 vistas, 3,03 s, 0 reacciones. Nadie compartió ni comentó.
- Página, últimos 7 días: Facebook pagado 598 visitas con 43 clics en comprar (anuncio A) y 18,2 s activos; TikTok pagado (P9000) 120 visitas, 4,6 s activos y 0 clics; orgánico a la página solo 5 visitas (reel M01) y 3 (C21).
- Lectura: el orgánico no trae visitas a la página; la gente sale en 3 a 4 segundos. El primer segundo del video decide todo.

## Reglas para decidir
1. Se compara una pieza cuando tenga 48 horas o 300 vistas. Antes no se concluye nada.
2. Se compara por tipo (frase, carta, nota, venta) y por tema (crianza o Calma Mental), no pieza por pieza.
3. Si el promedio visto es menor de 3 s, se acorta el gancho: el primer texto aparece antes y la frase empieza más corta.
4. Si un tipo supera 2 veces la mediana de vistas o de segundos vistos, el próximo lote lleva más de ese tipo (variantes parecidas, no copias).
5. Si un tipo queda por debajo de la mitad de la mediana en dos lotes seguidos, se baja o se cambia.
6. Si hay 500 visitas y 0 ventas, se cambia la oferta o el cierre, no solo el creativo.
7. La balanza 70/30 se mantiene (`automatizacion/balanza.py`).

## Qué se puede cambiar solo y qué no
- Se puede: orden, hora y texto de lo que aún no se publicó; lotes nuevos; la cola de TikTok (`contenido/tiktok-cola.json`).
- No se hace sin Luis: pagar anuncios, borrar publicaciones, escribir a clientes.

## Registro de lotes
| Lote | Qué trae | Primera lectura |
|---|---|---|
| Z01–Z10 (29 dic al 7 ene) | 4 frases, 3 cartas/notas, 3 ventas, música original | pendiente (leer desde el 31 dic) |
| T01 y T02 (reto de respiración, 29 dic y 4 ene) | T01 enseña («Exhala largo», 41 s, TikTok + FB/IG 29 dic 21:30); T02 vende (26 s, FB/IG 4 ene 20:30). Sonido original | pendiente: de T01 leer segundos vistos (meta ≥ 60 % de 41 s = 25 s) y comentarios por 100 me gusta (meta > 3) desde el 31 dic |
| T03 (reto de escucha de crianza, 9 ene 20:30) | Enseña (45 s): 4 gestos para escuchar a una hija (suelta, ponte a su altura, repite, una pregunta) con contador de 30 s. Pregunta final «¿Cuál te costó más? 1, 2, 3 o 4». Sonido original | pendiente: segundos vistos (meta ≥ 60 % de 45 s = 27 s) y comentarios con un número por cada 100 me gusta (meta > 3), desde el 11 ene |
| Q01–Q08 (referencias, 30 dic al 8 ene; Q09 y Q10 se intercalan; FB/IG 17:45, TikTok 19:45) | 8 piezas de crecimiento orgánico, una por molde: legado (Q01), pregunta que divide (Q02), resaltador (Q03), metáfora jaula (Q04), manuscrita en casa (Q05), tiza (Q06), valor propio (Q07), lo que se recuerda (Q08). Sin precio, sonido original | pendiente: lectura desde el 1 ene con `contenido/resultados/informe.md` (48 h y 300 de alcance). Hipótesis: Q02 gana en comentarios, Q01 y Q08 en compartidas, Q03 en guardados, Q04 y Q07 en seguidores. Una sola pieza por molde no decide: se repite con otro ángulo antes de concluir |
| Q09 y Q10 (baraja de tarjetas, 31 dic y 4 ene, carrusel FB/IG + reel TikTok) | Molde de la referencia 9 (~99 mil me gusta): lista de tarjetas con una frase y un dibujo cada una. Q09 «7 cosas que una hija nunca olvida» (crianza, identidad) y Q10 «5 pausas de 1 minuto que sí caben en tu día» (calma, valor): mismo formato, otro tema | pendiente: lectura desde el 2 ene. Hipótesis: el carrusel y el reel se guardan y se comparten más que una frase suelta; Q10 se guarda más que Q09 y Q09 se comparte más que Q10. Una sola pieza por tema no decide: si el formato gana, se repite con otros temas |
| Q11 a Q15 (lote 2 de referencias, 9 al 13 ene; FB/IG 17:45, TikTok 19:45) | Q11 pared cálida con frase grande (identidad, compartidos), Q12 tarjeta de acuarela con marco dorado (valor, guardados), Q13 foto cálida con letra manuscrita y final amarillo (identidad, compartidos), Q14 baraja «5 frases para cuando una hija se equivoca» (valor, guardados) y Q15 primer plano de una mirada con letra manuscrita (identidad, compartidos; foto generada en Gemini). Frases propias; ninguna atribuida a una persona real | pendiente: lectura desde el 15 ene. Hipótesis: Q11, Q13 y Q15 ganan en compartidas (Q15 más que Q13: el primer plano detiene más el dedo), Q12 y Q14 en guardados; si Q14 supera a Q09 en guardados por mil, el formato baraja gana por utilidad y no por el tema |
| Q16 a Q31 (lote 3 de referencias, 31 dic al 15 ene; FB/IG 09:30 y TikTok 21:15, Q29 y Q31 a las 17:45 y 19:45) | 16 piezas con escenas propias: deseos y gratitud de fin de año (Q16, Q17; identidad, compartidos y guardados), humor de papás (Q18; comentarios), cita oscura con ajedrez (Q19; guardados), pareja de ancianos (Q20; compartidos), confesión de cocina (Q21; comentarios), objetos de antes (Q22; guardados), letra a mano rosa y negra (Q23; compartidos), jardín con tortuga inventada (Q24; compartidos), potrero a tinta (Q25; comentarios), playa (Q26; compartidos), finca con pregunta (Q27; comentarios), objetos de infancia con pregunta (Q28; comentarios), personajes inventados (Q29; compartidos), panel de acuarela (Q30; compartidos) y columpio (Q31; guardados). Frases propias, ninguna atribuida a una persona real | pendiente: lectura desde el 2 ene. Hipótesis: las piezas con pregunta directa (Q27, Q28, Q25, Q21, Q18) ganan en comentarios por mil; las de dedicar (Q30, Q16, Q20) en compartidas; las ilustraciones inventadas (Q24, Q29) dicen si un personaje propio repetible vale la pena. Todas son ilustraciones, no fotos |
