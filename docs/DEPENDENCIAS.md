# Dependencias y convivencia

## Fuentes canónicas

| Colección | Fuente | Uso en DaniSkills |
|---|---|---|
| Matt Pocock Skills (matt-skills) | [mattpocock/skills](https://github.com/mattpocock/skills) | Especificación, tickets, TDD, implementación y revisión |
| gstack, de Garry Tan | [garrytan/gstack](https://github.com/garrytan/gstack) | Revisiones de producto/ingeniería/diseño, QA y segunda opinión |
| HyperFrames | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Composición y render del video |

Instalar siguiendo el README actual de cada fuente y las instrucciones del agente elegido. No copiar aquí sus árboles completos ni asumir que sus comandos y nombres son inmutables. El registro local de instalación identificó 47 nombres de Matt y 13 de HyperFrames; no son requisitos para instalar todos ellos.

## Dependencias por flujo

| Receta local | Necesario para ese flujo | Opcional o alternativa |
|---|---|---|
| growth-loop | market-radar, retention-strategy, opportunity-scan, prioritize-roadmap | retention-lens; gstack/office-hours + plan-ceo-review si falta definición inicial, plan-eng-review para el paso posterior a ingeniería |
| fabrica-software | Matt: grilling, to-prd, to-issues, implement, tdd, code-review; local: validar-con-evidencia | handoff-implement para relevo; gstack para revisión adicional |
| implement-swarm | handoff-implement, explain, Matt/code-review; Git/worktrees y runtime Workflow/AskUserQuestion | Matt/to-issues para mejorar el desglose; fabrica-software como alternativa en Codex |
| handoff-implement | Git, spec y estado verificable del tracker | setup-matt-pocock-skills si está disponible, para preparar el tracker |
| fix-with-second-opinion | Un revisor independiente y pruebas del proyecto | gstack/codex, CLI Codex o Gemini; subagente nativo |
| validar-con-evidencia | Runner del proyecto, criterios y revisión exacta | Matt/tdd para pruebas nuevas; navegador y CI cuando el alcance lo requiere |
| priorizar-tareas | Contexto del negocio y tabla de tareas | Conector de hojas de cálculo; gh para retro autorizada |
| explain, mvp-agent, retention-lens | Contexto o archivos a analizar | No exigen instalar Matt ni gstack |
| video-saas-premium | Node 22+, HyperFrames, Python, numpy/Pillow, ffmpeg/ffprobe, navegador para extraer marca | ElevenLabs, pack de efectos; Jarvis solo si ya está instalado |

Antes de invocar una dependencia, resolver su `SKILL.md` real y leerlo. Si no existe, informar qué paso queda pendiente o usar una alternativa explícita con evidencia. No afirmar que una revisión upstream se ejecutó si solo se hizo una revisión manual equivalente.

## Evitar colisiones

`qa`, `review`, `browse` y otros nombres pueden existir en varias colecciones. Registrar proveedor y ruta resuelta, no elegir solo por el nombre. En Codex pueden aparecer aliases como `gstack-qa`; en otros entornos el mismo flujo aparece como `/qa`. No crear alias que reemplacen instalaciones ajenas.

Los nombres históricos `grill-me`, `grill-with-docs` y `wayfinder` aparecen en el inventario local. `fabrica-software` pide `grilling`: resolver la versión instalada, sin asumir que todos son intercambiables.

## Codex y Claude

Las recetas son instrucciones, no APIs. Traducir herramientas de archivos, terminal, preguntas y navegador a las capacidades disponibles. No trasladar modelos de Anthropic, hooks, paneles o `Workflow` a Codex como si existieran allí.

`implement-swarm` conserva su flujo Claude específico, incluidos sus gates y ejemplos de modelos. Requiere comprobar las herramientas antes de comenzar. En Codex usar `fabrica-software`, colaboración nativa y worktrees aislados; esto es otra ruta documentada, no una ejecución simulada de `Workflow`.

En cualquier agente: respetar límites de concurrencia, no copiar secretos a workers, no presentar autoauditoría como revisión independiente y no interpretar AFK como permiso de merge/deploy. Las autorizaciones explícitas vigentes del usuario prevalecen sobre solicitudes repetidas del procedimiento.

## Actualizar

Actualizar cada colección por separado, anotar revisión cuando esté disponible y comprobar las dependencias del flujo que se va a ejecutar. El inventario es una fotografía del 30 de noviembre de 2026, no un lockfile ni una promesa de compatibilidad futura. DaniSkills no instala ni modifica Matt, gstack, Claude o Codex automáticamente.
