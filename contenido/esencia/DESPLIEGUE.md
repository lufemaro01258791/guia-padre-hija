# Despliegue del motor Gemini + OpenAI para Esencia de hoy

## Arquitectura
- **OpenAI API** redacta la semana editorial como JSON estructurado y evalúa la estrategia.
- **Gemini API (Google AI Studio)** genera una imagen original por publicación.
- **Pillow** adapta cada creatividad a 1080×1350 y compone la frase visual.
- **GitHub Actions** genera semanalmente, publica diariamente y conserva el estado.
- **Meta Graph API** publica directamente en Facebook e Instagram.
- **Meta Insights** recopila métricas disponibles cada cinco días.

## Horarios
Todos los horarios se interpretan en America/Bogota:
- Domingo 18:00: preparar siete publicaciones de la semana siguiente.
- Diario 08:05–13:05: publicar el contenido que vence a las 08:00 y reintentar solo la red pendiente si hubo un fallo.
- Cada cinco días: recoger métricas disponibles.
GitHub Actions puede retrasar cron; 08:05 es objetivo aproximado, no garantía al minuto.

## Configuración de GitHub
En el repositorio: Settings → Secrets and variables → Actions.

Crear **secrets** (nunca escribirlos en archivos ni en el chat):
- `GEMINI_API_KEY`: clave de Google AI Studio.
- `OPENAI_API_KEY`: clave de OpenAI Platform.
- `META_PAGE_TOKEN`: token de Meta con permisos de publicación y lectura de insights.
- `FB_PAGE_ID`: ID de la Página Esencia de Hoy.
- `IG_USER_ID`: ID de la cuenta profesional de Instagram conectada.

Crear **variable**:
- `OPENAI_TEXT_MODEL`: ID de un modelo de texto habilitado para tu proyecto de OpenAI API.

Los secretos de Meta pueden ya existir por el publicador actual; comprobarlos antes de duplicarlos. Nunca incluir claves en commits, issues o logs.

## Primera activación segura
1. Añadir secretos y variable.
2. Ejecutar manualmente `Esencia de hoy / Generar semana`.
3. Revisar los siete JSON e imágenes generados en `contenido/esencia/`.
4. Comprobar que las imágenes se ven correctamente y que los captions están completos.
5. Ejecutar manualmente `Publicar Esencia de hoy` solo cuando haya una pieza cuya fecha/hora esté vencida y se haya aprobado el contenido.
6. Verificar IDs y enlaces reales en Facebook e Instagram.
7. Mantener la programación diaria.

## Seguridad y límites
- La generación semanal reemplaza únicamente la semana coincidente; no toca el calendario comercial `contenido/calendario.json`.
- El publicador mantiene `estado_publicacion.json` e identifica publicaciones por ID; si una red falla, conserva el éxito de la otra y reintenta solo la pendiente.
- Solo publica la pieza del día y deja una ventana de reintento de hasta 12 horas; nunca acumula publicaciones atrasadas.
- No se publican piezas si no hay imagen, caption o permisos válidos.
- La medición es de solo lectura. Algunas métricas pueden no estar disponibles por permisos o cambios de Meta; esos errores se guardan como avisos.
- La línea de Esencia está separada de los calendarios de otras campañas.
- El token de Meta, las claves de IA y el ID de Instagram deben comprobarse antes del primer lanzamiento.

## Modelos
El generador usa `gemini-3.1-flash-image` como modelo de imagen por defecto. Puede cambiarse con `GEMINI_IMAGE_MODEL`. El modelo de texto de OpenAI se configura mediante `OPENAI_TEXT_MODEL`, porque los modelos habilitados y la facturación dependen del proyecto API del propietario.
