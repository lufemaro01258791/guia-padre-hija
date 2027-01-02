# Molde «explicativo con voz que vuelve al inicio» (ciclo)

Fuente: reel de referencia que subió Luis el 1 ene 2027 («Nunca estaciones así…», un explicativo de 66 s sobre el freno de estacionamiento del carro). De ahí se sacó **el molde, no el tema**: nada de su texto, sus imágenes ni su orden se copia. Todo lo que se haga con esto es original de Esencia de Hoy.

## 1. Datos medidos del video de referencia

| Dato | Valor |
|---|---|
| Duración | 65,97 s (voz de 0,00 a 65,58 s, sin silencio inicial ni cola final) |
| Formato | 720×1280, 30 fps, h264 + aac |
| Palabras | 221 (unas 3,35 por segundo, ritmo rápido) |
| Voz | narración de corrido, sin pausas largas (ningún silencio de más de 0,25 s); transcrita con Whisper |
| Escenas | unas 25 a 30 (contadas en fotogramas cada 2 s); cambia de imagen cada 2 a 3 s |
| Subtítulos | 1 o 2 palabras a la vez, blancos con borde oscuro, al 70 % de la altura |
| Textos grandes | palabras clave en letras gruesas con relieve, arriba del cuadro; 3 colores con significado (rojo, dorado, verde) |

## 2. La estructura (minuto a minuto)

| Tiempo | Qué pasa | Para qué sirve |
|---|---|---|
| 0–5 s | **Gancho**: «Nunca hagas X así» + «casi todos lo hacen» + algo pequeño «paga las consecuencias». | Frena el dedo y deja una pregunta abierta (¿qué pieza?). |
| 5–16 s | **Lo que hace todo el mundo**: la rutina en 4 pasos rápidos. Cierra con «¿Se ve bien? El orden está mal». | Que el espectador se reconozca y dude. |
| 16–21 s | **Se rompe la creencia** («la P no es un freno») y se nombra la pieza. | Primer dato nuevo. |
| 21–38 s | **Cómo funciona por dentro** (vista de rayos X) y **por qué eso es un problema**. Se promete «el verdadero daño viene después». | Segunda curiosidad abierta a mitad del video. |
| 38–47 s | **Lo que cuesta**: desgaste diario y «reparar… nunca es barato». | Pone dinero en juego. |
| 47–62 s | **La solución** en 5 pasos numerados, cada uno con título verde. | Es lo que se guarda y se comparte. |
| 62–66 s | **Cierre**: una frase que resume, sin llamado a comprar, y el video se corta justo en la última palabra. | Hace el ciclo (ver 3). |

## 3. El ciclo (lo que Luis notó y por qué funciona)

1. **Sin cola**: la voz empieza en 0,00 s y la última palabra («nada») termina a unos 0,4 s del final del archivo; no hay pantalla final ni «sígueme». El video vuelve a empezar solo.
2. **La última frase contesta al gancho** («El gancho no carga nada» ↔ «Nunca estaciones así tu carro»): al repetirse, la frase final entra directo en la primera y se oye como una sola idea que da vueltas.
3. **Las imágenes de la primera y la última escena NO son iguales** (medido en fotogramas): abre con la cabina y la palanca, cierra con el engranaje y el gancho resaltados en verde. El ciclo lo hace la frase y el corte sin cola, no la imagen.
4. Resultado: quien se queda a la segunda vuelta suma tiempo de visualización y repeticiones (lo que más pesa para que la plataforma lo empuje).

**Regla para los nuestros** (mejora sobre la referencia): además del texto, la última escena repite el objeto de la primera, ya «resuelto» (en el E01: el mismo vaso en la misma posición, primero líquido y rojo, al final firme y verde), y la última frase debe poder leerse pegada a la primera.

**Lo que no pude comprobar**: no puedo oír el audio, así que no sé cómo suena la voz ni si lleva música de fondo (solo sé que nunca hay silencio de más de 0,25 s). Las escenas (unas 25 a 30) las conté en fotogramas tomados cada 2 s.

## 4. Lo que lo hace retener (para copiar la técnica)

1. **Voz humana continua** que cuenta la historia. Es lo que más retiene: los subtítulos solo acompañan.
2. **Una pregunta abierta al inicio y otra a la mitad** («una pieza diminuta paga…», «el verdadero daño viene después»). Se cierran recién al final.
3. **Colores con significado**: rojo = error o peligro, dorado = mecanismo o atención, verde = lo correcto. El ojo entiende sin leer.
4. **Palabra clave en letras 3D** arriba, 1 a 3 palabras, cada vez que aparece una idea nueva.
5. **Cambio de imagen cada 2 a 3 s** y siempre algo que se mueve (zoom lento, flechas, chispas, contadores).
6. **Vistas «por dentro»** (rayos X, cámara lenta del mecanismo): el espectador siente que ve algo que no se ve.
7. **Lista de pasos numerados en verde** al final: el contenido útil que se guarda.
8. **Un escenario cultural cálido y reconocible** (calle colorida latina) que da identidad.

## 4b. Paso 0 antes de crear cada video (instrucción permanente de Luis, 2 ene 2027)
El tema no se elige por gusto: se elige con datos. Antes de escribir el guion:
1. **Resultados propios.** Leer en `contenido/resultados/` cómo le fue a los 3 últimos videos con voz narrada (E01, E02, E03…): alcance, reacciones, guardados, compartidas y tiempo visto; comparar contra la mediana de los demás videos (48 h o 300 vistas). Lo que duplica la mediana se repite; lo que queda en la mitad dos veces se deja.
2. **Investigar ahora.** Buscar qué está dando mejores resultados hoy en Instagram, Facebook y TikTok (temas, formatos, duración, gancho). Guardar la nota en `contenido/estrategia/investigacion-tendencias-<fecha>.md`.
3. **Otro ángulo.** Elegir un tema que esté conectando con lo que la gente quiere aprender, pero con un ángulo distinto al que todos están usando. Siempre educativo. No tiene que ser de nuestros productos: la meta es orgánica (seguidores, me gusta, guardados, compartidas, comentarios).
4. **Medir.** Cada video entra al calendario con `campana: 'referencias'`, `molde: 'explicativo con voz narrada y ciclo'`, `tema_ref` y `objetivo`, para que `aprender.py` lo compare con los demás moldes.

Ver la primera investigación: `contenido/estrategia/investigacion-tendencias-2027-01-02.md`. Lo que salió de ella: decir el tema en las primeras palabras, títulos con lista numerada, un dato real con fuente en el texto, pregunta para comentar y pedido de guardar y enviar en el texto (no en el audio), un bucle abierto en medio, y temas que sirvan al menos dos semanas.

## 5. Esqueleto de guion (se llena con otro tema)

```
1. Gancho (≈5 s):        «Nunca <hagas X> así.» + «Casi todos lo hacen y <algo pequeño> paga.»
2. Lo común (≈8 s):      «Esto es lo que hace todo el mundo: <3 o 4 pasos cortos>.»
3. Duda (≈3 s):          «¿Se ve bien? Tiene <N> errores y el último casi nadie lo conoce.»
4. Errores (≈15 s):      «Uno: … Dos: … Tres: …» (el tercero es el dato sorprendente, con el «por qué» en una frase)
5. Solución (≈12 s):     «La solución tiene <N> pasos. Uno: … Dos: … Tres: … Cuatro: …»
6. Cierre-ciclo (≈3 s):  una frase que se pueda leer pegada al gancho (sin llamado a comprar).
```
- 110 a 130 palabras en total (40 a 45 s con la voz gratis a velocidad 1,26).
- Frases de 4 a 12 palabras. Números en letras.
- **Datos**: sacados del producto o de una fuente; anotar cuál en el campo `tema` del guion.
- **Sin afirmar ni insinuar nada de quien ve** («nunca hagas…» es una instrucción, no un juicio). Sin promesas médicas ni de dinero.
- El llamado a la guía va **en el texto de la publicación y en el primer comentario**, no en el audio (para no romper el ciclo).

## 6. Banco de temas «nunca hagas X así» (datos a verificar antes de usar)

| Producto | Gancho | Dato de partida |
|---|---|---|
| Postres en vaso | «Nunca prepares así tu postre en vaso» (E01, hecho) | `contenido/textos.md`: hidratar 5 min en agua fría, no hervir, piña/papaya/kiwi frescos, 4 h de nevera |
| Postres en vaso | «Nunca desmoldes así tu postre» | guía de postres (revisar la receta real antes) |
| Concilia tu Banco | «Nunca concilies tu banco así» (partidas en tránsito, orden de los pasos) | kit Excel y `tienda/productos.json` |
| Criar a mi hija | «Nunca respondas así cuando dice “no quiero hablar”» | capítulo de la guía; tono educativo, sin diagnosticar |
| Calma Mental | «Nunca respires así cuando te estreses» | ejercicios de la guía; sin promesas de cura |
