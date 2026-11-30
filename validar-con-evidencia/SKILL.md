---
name: validar-con-evidencia
description: Ejecuta pruebas de comportamiento, captura screenshots y sigue el CI de la revisión probada hasta su resultado. Use when el usuario pida validar autónomamente un cambio, probar una interfaz, reunir evidencia visual o comprobar CI.
---

# Validar con evidencia

Ejemplo: «Valida este issue y reúne screenshots y CI para el SHA de esta rama».

1. Leer instrucciones del proyecto, criterio de aceptación, perfil de pruebas, estado Git y diff. Registrar SHA y modificaciones sin commit. No instalar una suite distinta si el proyecto ya tiene una adecuada.
2. Resolver prerrequisitos, dependencias, puertos y fixtures; no usar producción ni datos reales sin alcance explícito. Acordar interfaces públicas con `tdd` si se escribirán tests nuevos; reutilizar acuerdos previos.
3. Mapear cada criterio a una prueba observable y resultado esperado independiente. Ejecutar comandos concretos del proyecto; guardar comando, salida, código de salida y duración. No simular pruebas ni reemplazar el resultado por una lectura del código.
4. Para bugs, registrar rojo antes y verde después cuando sea viable. Separar fallos de producto de errores de preparación. Usar `tdd` para pruebas nuevas y respetar sus referencias de tests/mocking.
5. Ejecutar comprobaciones focalizadas durante cambios y suite pertinente completa al finalizar, incluyendo typecheck/build según proyecto. Después de integrar trabajo paralelo probar el conjunto.
6. Para UI, recorrer el flujo completo con assertions y capturar screenshots reales en los estados relevantes: entrada/precondición, resultado esperado y fallo si ocurre. Conservar video de éxito y trace al fallar cuando lo requiera el PRD.
7. En navegación interactiva usar la herramienta y el perfil autorizados, leyendo primero sus instrucciones. No extraer sesiones ni trasladar cookies a CI. En CI usar Playwright u otro runner del proyecto aislado.
8. Guardar las capturas junto a criterio, escenario, revisión, resultado, fecha y ruta. Capturas sin assertions no constituyen una prueba pasada. Evitar secretos y datos personales en pantallas/logs; usar fixtures sintéticos. Para API/CLI, evidencia de respuestas y exit codes; screenshots N/A justificado, no fabricar UI.
9. Ejecutar CI remoto sólo dentro de autorización de push/PR/dispatch. Identificar workflow por configuración real y comprobar que no despliega incidentalmente. Si dispara despliegue no autorizado, ejecutar checks seguros y registrar bloqueo del resto.
10. Descubrir capacidades del proveedor de CI; para GitHub inspeccionar workflows y runs/checks del PR. Correlacionar head SHA o merge SHA del PR con la revisión exacta probada. No confundir un run anterior verde con la revisión actual.
11. Seguir el run hasta terminar con esperas acotadas y actualizaciones útiles. En fallo leer diagnóstico, corregir dentro de alcance y repetir checks afectados; dos fallos por la misma causa no resuelta exigen escalamiento, no un bucle infinito.
12. Fallido, cancelado, timed-out, skipped, neutral, ausente o pendiente no son éxito de un check requerido. Si las reglas permiten un check no aplicable, documentarlo expresamente y no contarlo como prueba ejecutada.
13. Si falta acceso remoto, entregar validación local y CI pendiente; no pedir API keys en chat ni declarar validación completa. Si el usuario interrumpe, registrar run ID y estado para reanudar.
14. Entregar tabla por criterio: estado, comando/flujo, revisión, screenshot/reporte y limitación. Enlazar capturas locales con rutas absolutas y resultados remotos con enlaces verificados. Mostrar las capturas representativas cuando ayuden a revisar el cambio.
15. Informar procesos activos y worktrees conservados. No cerrar issues, fusionar ni desplegar como efecto de validar. Un cambio posterior invalida la evidencia anterior para la revisión nueva.
