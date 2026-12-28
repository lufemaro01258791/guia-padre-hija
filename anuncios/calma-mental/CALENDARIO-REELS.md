# Calendario de reels de Calma Mental (28 dic 2026 → 1 ene 2027)

Idea de Luis: **en la mañana se enseña, en la tarde se vende**, todos los días, solo con reels. Primero orgánico; los reels que funcionen se reutilizan en anuncios.

| Día | 07:45 enseña | 19:00 vende (con página real de la guía) |
|---|---|---|
| 28 dic | M01 Soplar una vela | M02 «Te acuestas cansado…» (ritual de cierre) |
| 29 dic | M03 Cuenta regresiva 5-4-3-2-1 | M04 «Cinco pestañas abiertas» (pausa de 3 min) |
| 30 dic | M05 Escucha tres sonidos | M06 «¿Le das vueltas a algo que ya pasó?» (24 tarjetas) |
| 31 dic | M07 Calor de las manos | M08 «Tu cuerpo está tenso» (relajación muscular) |
| 1 ene | M09 Contar 10 exhalaciones | M10 Estudio de Stanford (suspiro cíclico) |

- Los de enseñar usan las tarjetas reales del Bono 2 y cierran con «1 de las 24 tarjetas de Calma Mental · link en el perfil».
- Los de vender: gancho de dolor → beneficio → página real de la guía → números o estudio → tarjeta final con $9.000, WhatsApp 311 708 2179 y «Compra en el link del perfil» (`anuncios/calma-mental/P01/story.jpg`).
- Sin testimonios inventados. El estudio de Stanford se cuenta como exploratorio (108 personas, 28 días): «potencial, no cura».
- FB e IG: los publica el bot del repositorio desde `contenido/calendario.json` (campana `calma`). TikTok: por Buffer.
- Crianza baja a 1 publicación al día (12:30) mientras se mide Calma Mental. Hablando con Amor, Postres y Kit siguen sus ventanas en `contenido/foco.json`.

## Cómo se hizo / cómo rellenar
- Motor: `anuncios/calma-mental/reels/motor.py`; contenido: `reels.py`; render + sonido: `render_todo.py` (`python3 render_todo.py contenido/media M11=T6 …`).
- Calendario: `agregar_calendario.py M11=T6:2027-01-02:07:45 … --aplicar` y luego `python3 automatizacion/agendar_por_foco.py`.
- Duración de cada ejercicio según su tarjeta: soplar vela, calor de manos y tres sonidos 1 min; contar 10 exhalaciones 2 min; cuenta regresiva 2 a 3 min.
- Pendiente para rellenar: T6 «Pies en el suelo» y más tarjetas de la guía.
