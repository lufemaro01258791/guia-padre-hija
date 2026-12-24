# Estrategia única para «Criar a mi hija» (24 dic 2026)

## Lo que dicen los datos
- Página de ventas, 175 visitas externas desde el 23 dic 00:30 (el registro propio empezó ese día): 82 % ve la primera pantalla, 28 % llega a «Si te pasa esto», 17 % a «Así es una página de la guía», 10 % a los bonos, 6 % a «Cómo la recibes», 3 % a la garantía.
- Toques muertos (en algo que no responde): 40 sin detalle en 15 visitas más 21 sobre ilustraciones. Lo más tocado fue el chat de frases del inicio: «Ver otra frase» 22 veces en 5 visitas. La gente quiere probar la ayuda antes de decidir.
- Anuncios de la campaña web (pausada), gasto total $69.293 COP, 498 clics en el enlace, 0 compras. Mejor clic en el enlace: «trenza paso a paso» 7,27 %, «escuchar primero» 6,90 %, «10 minutos tú eliges» 6,47 %, «pelea» 5,66 % (con más volumen y más gasto). «Oferta guía + 5 bonos» tuvo 0 clics.
- Ángulos con más intención en la página: «pelea» (68 visitas, 5 clics en comprar, 7,4 %) y «trenza» (20 visitas, 3 clics, 15 %).
- WhatsApp (campaña activa desde el 23 dic 16:50): 5 conversaciones, $7.128 COP, $1.426 por conversación, 25 % de los clics en el enlace se volvieron conversación.
- Pago: Wompi activo en producción, todos los medios habilitados. 34 personas empezaron a pagar y 0 pagaron: la fuga está después de tocar «pagar».

## Decisión
Una sola estrategia con dos puertas, el mismo mensaje y los mismos ángulos ganadores:
1. Anuncio con el dolor concreto que ya funcionó (qué decir cuando se enoja / la trenza) que invita a mirar y preguntar, no a pagar.
2. Conversación en WhatsApp con preguntas abiertas: entender, conectar con un capítulo, dar prueba (una página por dentro), explicar cómo se paga y se recibe, y solo entonces el enlace de pago.
3. La página de ventas queda como material de confianza (muestra, garantía, cómo se recibe) que el bot comparte. La campaña web sigue pausada hasta tener la conversación funcionando.
4. Precio especial de $17.900 solo dentro de la conversación, una vez, para quien duda del precio. Sin urgencia falsa.

## Precio especial
- Enlace: https://lufemaro01258791.github.io/guia-padre-hija/oferta/pagar.html
- Función `oferta` (Supabase) crea el pedido con referencia GPO- por $1.790.000 centavos; `cobros` sigue manejando el aviso de Wompi, la entrega y la compra enviada a Meta con el monto real. En gracias.html el valor de Purchase es 17.900 si la referencia empieza por GPO-.
- Cuentas: bajar de $24.900 a $17.900 es −28,1 %. Para igualar los ingresos hacen falta 39,1 % más ventas. Se usa solo para recuperar a quien dudaba; si se muestra a todos, el precio normal deja de venderse.
- Un anuncio de recuperación en Meta no es viable hoy: la audiencia personalizada necesita al menos 100 personas y solo 34 empezaron a pagar.

## Textos de anuncio propuestos (sin afirmar nada sobre quien los ve)
Pendiente de aplicar a los anuncios A (pelea) y C (trenza) con la acción `update_ad_creative`:
- A. Principal: «Qué decir cuando una hija se enoja y grita “eres el peor papá del mundo”. La guía «Criar a mi hija» trae frases listas para esos momentos, qué hacer en cada etapa (3 a 17 años) y un plan de 30 días. Escríbenos por WhatsApp, cuéntanos qué situación te interesa y te mostramos cómo es por dentro antes de decidir.» Título: «Mira cómo es por dentro».
- C. Principal: «La trenza de tres, paso a paso, y cómo cuidar el pelo de una hija sin pelear en el intento. Está en la guía «Criar a mi hija»: 68 páginas, 15 capítulos y 5 bonos para imprimir. Escríbenos por WhatsApp y te mostramos una página por dentro, sin compromiso.» Título: «Mira una página de la guía».
- B, E y O casi no entregan o no dieron conversaciones: candidatos a pausar para concentrar los $20.000 diarios en A y C.

## Saludo de WhatsApp v3 (sin respuestas automáticas)
Archivo `chatbot/saludo-v3-sin-respuestas.json`. Se aplica a todos los anuncios cuando el agente ya tenga las instrucciones nuevas (bloques 1 a 4). Aplicado solo al anuncio B como prueba (Meta lo aceptó).

## Pasos que dependen del panel de WhatsApp Web
1. Pegar los 4 bloques de instrucciones nuevos (`chatbot/bloque-1.txt` a `bloque-4.txt`).
2. Aplicar el saludo v3 a los 5 anuncios.
3. Decidir si «Otros» pasa a «Responde la IA»: hoy solo responde la IA a quien viene del anuncio; quien escriba desde un botón de la página recibiría solo sugerencias para ti.

## Cómo decidir
No juzgar el canal antes de 20 a 30 conversaciones con el saludo nuevo. Con $1.426 por conversación hacen falta cerca de 6 % de cierre para no perder dinero ($24.900 menos el costo de conseguir la venta).

## Estado aplicado (24 dic, 00:55 Bogotá)
- Instrucciones del agente de WhatsApp: bloques 1, 2 y 4 pegados y guardados desde WhatsApp Web (bloque 3 ya estaba idéntico). Fuente: `contenido/chatbot/bloque-1..4.txt`.
- Anuncios que quedan activos en la campaña de WhatsApp ($20.000/día, sin cambios de presupuesto): A pelea (120250087532080027) y C trenza (120250087534330027).
- Textos nuevos aplicados en A y C (mensaje y título de la sección "Anuncios propuestos" de este documento). Creativos nuevos: A 1213266537817777, C 1757054646126654.
- Saludo v3 (abierto, 4 botones sin respuesta automática) aplicado en A, C y B. Verificado en Meta.
- Pausados: B aviso (120250087534150027), E tu eliges (120250087534660027), O oferta (120250087534980027). Se reactivan con `enable_ad`.
- E y O conservan el saludo v2 por si se reactivan.
- Pendiente de decisión de Luis: ajuste "Otros" de WhatsApp a "Responde la IA" (hoy solo responde la IA a quienes llegan de anuncios).

## Entrenamiento del agente con simulaciones (24 dic, 01:15 Bogotá)
Se probó el agente desde el chat "Meta Business Agent" de WhatsApp Web, pidiéndole simular al cliente "sin guardar nada y usando solo lo guardado ahora". Es la misma IA y las mismas instrucciones, pero no es un chat real de cliente: la prueba real son las primeras conversaciones.
- Bloque 5 nuevo (`chatbot/bloque-5.txt`, guardado en WhatsApp, 5.103 caracteres de 10.000): reglas de oro 1 a 16 y primeras respuestas por botón.
- Fallas halladas y corregidas: respuesta larga con consejos inventados y dos enlaces con precio en el primer mensaje (reglas 1 a 5); nombre viejo "siendo padre soltero" (regla 8); "muchos papás me cuentan" inventado (regla 9); enlace de pago a quien pidió ver la guía (regla 10); precio sin explicar cómo se paga (regla 12); promesa de "dejarla guardada" (regla 15); otros países y otros productos pasan a una persona (reglas 13 y 14).
- Resultado de la segunda vuelta (pasan): botón «Qué hacer cuando se enoja», hija de 14 años que grita, «muéstrame» (solo enlace #muestra, sin precio), «cuánto vale y cómo se paga» (precio, pasos de Wompi y garantía, sin enlace hasta que diga que sí), «está muy cara» (precio especial $17.900 una sola vez), «quiero comprar» (un enlace de pago), ya pagué y no puedo descargar (enlace gracias.html y número de transacción), desde México (pasa a una persona), velas artesanales (pasa a una persona), «¿sirve para mamás?» (honesto: enfoque papá-hija, ofrece una página de muestra).
- Detalle menor sin corregir: ante «lo voy a pensar» termina con «¿Quieres que lo dejemos así para que lo revises con calma?». No promete guardar nada. Se revisa con conversaciones reales.

## Cómo reconoce Meta las ventas de WhatsApp (revisión 24 dic, 01:40 Bogotá)
- El conjunto de anuncios de WhatsApp (campaña 120250087527130027) está en objetivo Interacción, ubicación Destinos de mensajes y objetivo de rendimiento «Maximizar el número de conversaciones». No tiene píxel ni evento de compra asociado: Meta solo ve «conversación iniciada» (5 en los últimos 7 días, $8.212 gastados). Ese ajuste no se puede cambiar en un conjunto que ya corre; habría que crear uno nuevo.
- Lo que pasa dentro del chat de WhatsApp (que alguien pague) Meta no lo ve. La venta se registra en el sitio: `pagar.html` envía Iniciar pago con el píxel; al aprobar Wompi, `cobros` envía Compra por API de conversiones (event_id = id de la transacción, valor real, correo y teléfono cifrados, fbp y fbc si existen) y `gracias.html` envía la misma Compra desde el navegador con el mismo id (no se cuenta doble).
- Estado del conjunto de datos «Esencia de hoy» (2602798103507347): sin errores en Diagnóstico; recibe PageView, Ver contenido, Agregar al carrito, Iniciar pago (345) y Compra por API de conversiones (3, solo pruebas). Compras reales: 0 (en `pedidos` hay 2 pagados del 19 dic sin envío a Meta y 44 pendientes).
- Opciones que ofrece hoy la cuenta con destino WhatsApp (Ventas): conversiones en el sitio web, conversaciones, clics en el enlace, alcance e impresiones. No aparece «optimizar por compras en el chat» ni «por clientes potenciales»: Meta lo muestra solo a cuentas elegibles.
- Decisión: seguir con conversaciones hasta tener las primeras ventas. Optimizar por Compra en el sitio exige unas 50 compras por semana para que Meta aprenda, y hoy hay 0. Cuando haya ventas, probar un conjunto nuevo (Ventas, destino WhatsApp, conversiones en el sitio, evento Compra) con presupuesto que confirme Luis.
- No se aplicó la recomendación de Meta de subir el presupuesto a $102.585.

## Datos de WhatsApp para Meta: origen "Mensajes" y listas (24 dic, 02:00)
- Origen de datos nuevo (Administrador de eventos, Conectar datos > Mensajes): "Esencia de Hoy | Chats WhatsApp", ID 1005245549009401, ligado a la página Esencia de Hoy (1309500362252311). No se fusionó con el origen del pixel 2602798103507347 (fusionar no se puede deshacer). Estado: sin actividad todavía (normal, tarda hasta 30 minutos y depende de listas aplicadas).
- WhatsApp Business > Ajustes > Actividad del cliente: "Permitir que Meta reciba información sobre eventos" ya estaba activado. No comparte contenido de mensajes ni nombres, correos o teléfonos de clientes.
- Listas (antes etiquetas): existe "Pagado" (1 chat). "Listas creadas automáticamente" está activado y aplica "Nuevo pedido" y "Cliente potencial" (lead).
- Cómo distingue Meta al que compra del que solo pregunta: por la lista del chat. Cliente potencial = interesado. Pagado = compró. La venta se cierra en Wompi, fuera del chat, así que "Pagado" lo pone una persona en el chat del comprador.
- Reglas de Meta (fuente: ayuda de WhatsApp Business/Meta): marcar cada chat dentro de 7 días del clic en el anuncio; la optimización por lead o compra aparece cuando hay 10 o más eventos en 30 días; solo listas predefinidas cuentan (no personalizadas).
- Campaña actual (optimiza por conversaciones, $20.000/día) no se cambia. Cuando haya 10 eventos, se crea campaña nueva (Clientes potenciales o Ventas/Interacción con configuración manual, destino WhatsApp), solo con confirmación de Luis del monto y la cuenta 1543898690021900.

## Campaña nueva de WhatsApp «V2 AMPLIO» (24 dic) — armada y PAUSADA
**Por qué se rehízo.** La campaña vieja (120250087527130027) quedó pausada por decisión de Luis. En 30 días las campañas de WhatsApp de la cuenta dieron 42 conversaciones con $61.513 gastados ($1.465 por conversación). La de crianza dio 5 conversaciones con $8.781 ($1.756 cada una) y solo 1.149 impresiones: muestra muy chica para juzgar ángulos. Además su conjunto era restrictivo (solo hombres de 25 a 55, solo Stories y Reels, Advantage+ apagado). Las campañas dirigidas a mujeres de 25 o más salieron más baratas por conversación ($1.055 a $1.084).

**Estructura (todo en pausa, cuenta 1543898690021900, página 1309500362252311, WhatsApp +57 311 7082179).**
- Campaña `CRIANZA | WHATSAPP | COLOMBIA | DIC 24 | V2 AMPLIO` (id 120250092278860027), objetivo Clientes potenciales (así, cuando haya 10 clientes potenciales en 30 días, se cambia la optimización sin rehacer la campaña).
- Un solo conjunto `CO | Amplio | Advantage+ | Conversaciones WhatsApp` (id 120250092279240027): destino WhatsApp, optimiza por conversaciones, Colombia, edad sugerida 25 a 55 (Meta puede ampliar hasta 65), todos los géneros, Advantage+ audiencia y ubicaciones automáticas, presupuesto $15.000 al día. Excluye compradores: audiencia `Compradores guía crianza 180d (pixel Esencia)` (id 120250092278800027, evento Compra del píxel 2602798103507347).
- 5 anuncios (imagen 4x5, uno por concepto, para dar diversidad a Andromeda): F1 frases (120250092282290027), F2 nevera (120250092282770027), F3 trenza (120250092283550027), F4 oferta (120250092284070027), F5 10 minutos (120250092284490027). Todos con el botón «Enviar mensaje de WhatsApp».
- Creativos: `anuncios/crianza-v2/` (versiones 4x5 y 9x16 de los 5; el generador es `fuente/build.py`). Ya no son estilo Pixar: usan texto real de la guía y su paleta (azul marino, dorado, crema). Nada de testimonios, escasez ni precios tachados; el texto de los anuncios no habla de quien lo ve.
  - F1 frases: tabla «En lugar de… / Prueba con…» (pág. 13). F2 nevera: 5 de las 10 frases de la tarjeta (pág. 65). F3 trenza: claves del pelo y trenza de tres (cap. 6, pág. 26). F4 oferta: portada, 68 páginas, 15 capítulos, 5 bonos, descarga al instante, garantía de 7 días, $24.900. F5: regla de los 10 minutos (cap. 12, pág. 54).
- Saludo v4 (`chatbot/saludo-v4/*.json`): cada anuncio abre diciendo de qué parte de la guía venía (mensaje igual a anuncio), recuerda PDF + descarga al instante + garantía de 7 días y ofrece cuatro botones de acción: «Quiero comprar la guía», «¿Qué incluye la guía?», «¿Cómo pago y la recibo?», «Tengo una duda». Sin respuestas automáticas: contesta el agente.

**Presupuesto (calculado con código; neto por venta de $24.900 = $23.282 tras la comisión de Wompi, 2,65 % + $700 + IVA).**
Punto de equilibrio por semana = gasto semanal ÷ $23.282. Conversión mínima = ventas de equilibrio ÷ conversaciones.
| Al día | Gasto semanal | Ventas de equilibrio | Conversaciones/semana a $1.756 | Conversión mínima |
|---|---|---|---|---|
| $15.000 | $105.000 | 4,5 | 59,8 | 7,5 % |
| $20.000 | $140.000 | 6,0 | 79,7 | 7,5 % |
| $30.000 | $210.000 | 9,0 | 119,6 | 7,5 % |
La conversión mínima es la misma en los tres, porque el costo por conversación no cambia. Lo que cambia es cuánto se arriesga mientras se aprende. Meta pide unos 50 eventos por semana para salir del aprendizaje: a $1.756 por conversación eso se logra con $12.543 al día (con $2.500, $17.857). Decisión recomendada: $15.000 al día, el mínimo que llega a los 50 eventos con holgura. Más presupuesto no enseña más rápido, solo arriesga más. Si hay ventas, subir máximo 20 % cada vez.

**Cómo leerla.** Primeros 7 días o 60 conversaciones, lo que pase primero. No juzgar un anuncio antes de gastar lo que vale una venta ($23.282). Para que Meta aprenda quién compra, marcar en WhatsApp Business los chats con las listas «Cliente potencial» y «Pagado» dentro de los 7 días del clic. Con 10 clientes potenciales en 30 días, cambiar a optimizar por clientes potenciales.

**Estado:** campaña, conjunto y 5 anuncios apagados. Para encender se necesita la confirmación de Luis de monto ($15.000 al día) y cuenta 1543898690021900.
