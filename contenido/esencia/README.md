# Esencia de hoy — línea editorial de comunidad

Este espacio separa la línea editorial de comunidad de las campañas comerciales que ya viven en `contenido/calendario.json`. No modificar ni regenerar el calendario comercial para trabajar esta línea.

## Objetivo
Construir una comunidad que se identifique con publicaciones útiles, humanas y memorables; aumentar seguidores reales, comentarios de calidad, compartidos y guardados. No perseguir likes vacíos ni prometer viralidad.

## Cuenta y publicación
- Facebook: Página Esencia de Hoy, ID `1309500362252311`.
- Instagram: cuenta profesional vinculada a la Página. Confirmar el IG User ID desde los secretos/configuración de Meta antes de ejecutar el flujo dedicado.
- Zona horaria: `America/Bogota`.
- Hora editorial objetivo: 8:00 a. m. todos los días. GitHub Actions permite programar ejecuciones cron, pero puede retrasarlas en momentos de carga; no prometer puntualidad al minuto.
- Publicar una pieza principal diaria, adaptada por red, sin duplicar publicaciones ya registradas.

## Identidad creativa
Alternar cuatro familias visuales:
1. Infografía educativa en blanco y negro, ilustración lineal sencilla, estructura por bloques y consejos accionables.
2. Reflexión emocional de alto impacto, fotografía monocromática oscura y tipografía blanca legible.
3. Fotografía cinematográfica realista, cálida y humana.
4. Frase editorial minimalista, con composición limpia y tipografía elegante.

Temas: familia, crianza, paternidad, pareja, relaciones, hábitos, autoestima, límites, motivación y bienestar emocional. Rotar temas; no convertir el feed en catálogo. Guías y productos solo aparecen cuando el contexto editorial lo justifique.

## Calendario semanal base
- Lunes: reflexión para empezar la semana.
- Martes: familia, crianza o vínculos.
- Miércoles: infografía útil y guardable.
- Jueves: relaciones, pareja y comunicación.
- Viernes: reflexión emocional que invite a conversar.
- Sábado: hábito, autocuidado o bienestar.
- Domingo: familia, gratitud y aprendizajes.

La primera semana dedicada se inicia después de revisar el calendario existente y confirmar que no hay colisiones. No desplazar, borrar ni republicar contenido ya programado.

## Reglas de publicación
- Una sola pieza editorial diaria por plataforma.
- Texto y hashtags adaptados a Facebook e Instagram.
- Incluir una pregunta genuina cuando aporte conversación.
- Añadir texto alternativo descriptivo.
- Verificar que imagen y texto correspondan, que la tipografía sea legible y que no existan errores.
- Guardar ID, permalink, fecha, formato, tema, copy y estado de cada publicación.
- Reintentos idempotentes: nunca duplicar una publicación confirmada.
- Si falla la imagen, el token, el permiso o la API, no publicar parcialmente sin dejar un registro claro.

## Aprendizaje
Evaluar cada cinco días y hacer un informe semanal. Comparar formatos y temas por alcance, interacciones, comentarios, compartidos, guardados, visitas al perfil y nuevos seguidores cuando Meta entregue esos datos. Comparar tasas y tendencias, no solo cifras brutas. No declarar un ganador con muestras pequeñas. Formular una hipótesis y probar un cambio por ciclo.

## Separación técnica
El publicador actual usa `contenido/calendario.json` y `contenido/estado.json` para varias campañas. Esta línea editorial debe tener calendario, estado, métricas y workflow propios bajo `contenido/esencia/` y `.github/workflows/esencia-*.yml`. No cambiar el workflow comercial existente hasta validar el flujo nuevo en modo simulación y después con una publicación controlada.

## Dependencias
- Token de Página Meta con permisos vigentes para publicar y leer métricas/comentarios.
- ID real de la cuenta profesional de Instagram asociada a la Página.
- Imágenes ya preparadas o un proveedor de generación visual con API key guardada como secreto de GitHub. Nunca guardar tokens o claves dentro del repositorio.
- Las APIs de Meta siguen siendo el canal de publicación; GitHub coordina el proceso, no sustituye a Meta.
