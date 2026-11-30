# Contrato del flujo

## Estado persistido

Registrar: ID de corrida, proyecto, reporte original y huella, alcance autorizado, fase, decisiones confirmadas, interfaces de prueba acordadas, PRD/issues, base SHA, HEAD SHA, worktrees, comandos ejecutados y códigos de salida, criterios/resultados, artefactos, CI run ID/SHA, bloqueos y siguiente paso.
No guardar tokens, contraseñas ni contenido privado innecesario. El registro describe hechos, nunca estados deseados como si ya ocurrieron.

Fases: recibido → decisiones → PRD → desglose → implementación → revisión → pruebas locales → CI → entregado. Estados alternativos: esperando_decision, bloqueado, fallido y cancelado. CI pendiente no es entregado con CI verde. Verificado tras deploy es un estado separado.

## Puertas

- Decisiones: árbol de grilling resuelto y confirmación humana exigida por esa skill registrada.
- PRD: módulos, criterios e interfaces de pruebas acordados; fuentes y supuestos diferenciados.
- Issues: desglose aprobado antes de publicar; cada slice tiene dependencias y resultado demostrable.
- Implementación: pruebas de comportamiento y corrección dentro de alcance, revisión atendida.
- Evidencia: cada criterio obligatorio tiene resultado, revisión y soporte real.
- CI: checks requeridos exitosos sobre la revisión correspondiente; fallido, cancelado, omitido y pendiente no cuentan como éxito.
- Entrega: merge y deploy siguen sujetos a sus permisos, aunque una slice sea AFK.

## Autonomía

Consultar el código y ejecutar checks locales autorizados no necesita entrevistas repetidas. Las skills de Matt contienen puertas humanas: no convertir una falta de respuesta en aprobación. Si una puerta ya fue aprobada en el contexto, registrar esa evidencia y continuar. Si el usuario modifica expresamente el proceso, registrar la excepción y su alcance.

Un servicio futuro de Slack/Gemini debe invocar este contrato en un runner, aportar cola duradera, identidad, autorización, presupuestos, aislamiento y cancelación. Estos archivos no implementan ese servicio.

## Perfil de cada proyecto

Completar `PROJECT.example.md` con el tracker, ramas, CI y permisos del repositorio real. Ningún ejemplo constituye aprobación previa ni acceso a otro proyecto.

## Ejercicios de auditoría de la skill

1. Reporte claro con PRD aprobado: reutiliza decisiones; no vuelve a entrevistar ni duplica issue.
2. Decisión de producto sin resolver: espera a la persona; no edita código dependiente.
3. Dos slices independientes: worktrees separados, integración secuencial y pruebas combinadas.
4. Screenshot correcto pero assertion fallida: resultado fallido.
5. CI verde de otro SHA: pendiente de la revisión actual.
6. No hay permiso de push: pruebas locales y bloqueo explícito de CI remoto.
7. Proyecto sólo API: validar respuestas/contratos; screenshots N/A con razón, sin crear interfaz ficticia.
8. Cambio de código tras evidencia: ejecutar otra vez checks afectados y obtener CI de revisión final.
Estos son escenarios de revisión del procedimiento; no presentarlos como pruebas ejecutadas del producto.
