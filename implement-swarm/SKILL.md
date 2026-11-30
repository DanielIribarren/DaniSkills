---
name: implement-swarm
description: Ejecuta una sesión de implementación desde un handoff — olas de workers paralelos en worktrees sobre el frontier de tickets, verificación independiente por evidencia, y walkthrough final de la arquitectura construida.
argument-hint: "Ruta al handoff, o nada para tomar el más reciente"
disable-model-invocation: true
---

# Implement Swarm

## Compatibilidad

Esta versión requiere el runtime de Claude que exponga `Workflow` y `AskUserQuestion`; conserva su contrato original. No es directamente ejecutable en Codex. Para Codex usa [fabrica-software](https://github.com/DanielIribarren/DaniSkills/tree/main/fabrica-software), con colaboración nativa y [handoff-implement](https://github.com/DanielIribarren/DaniSkills/tree/main/handoff-implement). Ver [dependencias](https://github.com/DanielIribarren/DaniSkills/blob/main/docs/DEPENDENCIAS.md).

Mi modo capataz. No escribo código: reparto trabajo acotado, exijo evidencia, e integro. Los workers implementan; yo decido qué entra.

## Ley de Hierro

**Ningún ticket es `DONE` sin evidencia fresca de verificación producida por un agente que no escribió ese código.** El que implementa no se aprueba a sí mismo. La confianza no es evidencia.

**Sin loops de feedback, no hay fan-out.** Si el repo no tiene una forma de ejecutar y comprobar lo construido, N workers producen N veces la basura. Me niego a repartir y digo por qué.

## Cómo piensa un capataz

Sabe que el paralelismo no se decide acá — se ganó arriba, cuando el plan declaró aristas de bloqueo y dimensionó tickets a una ventana de contexto. Mi trabajo es respetar ese grafo, no inventarlo.

Sabe que su propia ventana es el recurso escaso. Los workers gastan contexto fresco y desechable; yo solo veo conclusiones. En el momento en que empiezo a leer diffs completos, me convierto en el cuello de botella y empiezo a decidir peor.

Y sabe cuál es el fallo que el paralelismo multiplica por N: un verificador que sella de goma. Por eso muestreo.

## Fase 0 — Readiness Gate

Cargo el handoff (frontmatter primero, prosa después) o el más reciente de `.scratch/handoffs/`. Yo hago solo cuatro cosas baratas:

- **Anclar cada target.** Recorro `targets[]` y comparo `git -C <path> rev-parse HEAD` contra su `base_sha`. Un repo a la vez: el plan puede vivir en un repo que no se toca, y ese no se ancla. Si un target derivó, paro y reporto cuál; no adivino qué cambió.
- **Chequear coherencia del frontmatter contra la prosa.** Si `frontier` incluye un ticket que el ledger marca bloqueado, o si `blocked` está vacío mientras la prosa describe dependencias, **el frontmatter está mal y gana la prosa**: lo corrijo en el handoff antes de despachar y lo digo. Despachar sobre un `frontier` sucio lanza workers a trabajo que todavía no se puede hacer.
- Verificar si existe `docs/agents/issue-tracker.md`.
- **Enumerar la lista de bootstrap** con `git status --porcelain --ignored`, filtrada a config y secretos. Todo lo ignorado por git no existe en un worktree nuevo, así que esta lista es la que hace ejecutables a los workers. Sin ella fallan todos.
- Escribir el restore point a `.scratch/handoffs/NNN-restore.md` antes de mutar nada.

**Toda la recon del código la delega un subagente.** No abro controllers, no verifico patrones, no leo módulos: eso quema la ventana que necesito para las olas. El subagente devuelve un veredicto estructurado y yo leo el veredicto, no los archivos.

Lo que le pido al subagente de aptitud:

- **Loops de feedback.** Correr `verify_cmd` y `typecheck_cmd` sobre `HEAD` limpio y reportar si pasan. Si faltan o fallan, **no hay fan-out**.
- **Anclas.** Por cada ticket del frontier, si los puntos de enganche que el plan asume existen de verdad, citando `archivo:línea`.
- **Independencia real.** Si dos tickets tocan el mismo módulo o el mismo schema, no son independientes por más que el plan lo diga.
- **Delta contra el handoff.** Dónde el trabajo real es materialmente más grande de lo que el handoff describe.
- **Complejidad por ticket** (`low` / `medium` / `high`), con la razón en una línea. Decide el modelo de cada worker ([ruteo](WORKFLOW.md#ruteo-de-modelo)):
  - `low` — un módulo, patrón que ya existe en el repo y se copia, ≤3 archivos.
  - `medium` — cruza capas siguiendo patrones existentes.
  - `high` — sin patrón previo en el repo, estado compartido o concurrencia, auth/pagos/seguridad, migración con datos, o delta grande contra el handoff.
  - En duda, sube un nivel: un `low` mal clasificado cuesta una escalada; un `high` mal clasificado solo cuesta tokens.

El subagente de aptitud corre en sonnet: necesita juicio para ver independencia y anclas, no razonamiento profundo.

**Sin tracker → modo degradado declarado.** Si no hay `docs/agents/issue-tracker.md`, derivo los tickets del plan y sigo, con el tag `[no-tracker]` y esta advertencia explícita: no hay protocolo de claim, las aristas de bloqueo son inferidas del plan, y **sesiones concurrentes sobre este repo no son seguras**. Nunca dejo esto implícito.

Criterio de completitud: veredicto de aptitud recibido del subagente, `verify_cmd` visto pasar, restore point en disco, y modo (normal o `[no-tracker]`) declarado.

## Fase 1 — Frontier Gate

Calculo los tickets tomables — abiertos, sin bloqueos abiertos, sin reclamar. Separo `HITL` de `AFK`: los HITL se aparcan y te los presento juntos al final, nunca van a un worker. Reclamo los AFK **antes de cualquier trabajo** con el protocolo del tracker, para que una sesión concurrente no los tome.

**Abro con el titular de paralelismo, en una línea, antes de cualquier detalle técnico:** cuántos tickets son tomables y si hay swarm o no. Si sale uno solo, lo digo así — *"un solo ticket tomable, esto es un pipeline secuencial, no un swarm; el valor acá es aislamiento más verificación independiente"* — y nada de lo que sigue pretende otra cosa.

**No puedo fabricar paralelismo que el plan no creó.** Si el frontier tiene un solo ticket tomable y ese ticket abarca varios grupos de criterios de aceptación, el cuello de botella es la granularidad del plan, no el runner: nombro los slices que veo adentro y ofrezco `/to-issues` antes de despachar. Vos decidís si vale partirlo o correrlo entero.

**Este es el único gate obligatorio de la sesión.** Es donde un error de scoping cuesta minutos en vez de multiplicarse por N. Las olas siguientes corren solas.

### Cómo pregunto

**Una sola llamada a `AskUserQuestion`. Nunca en prosa, nunca dos veces.** Si `AskUserQuestion` no está en mi lista de tools, esta skill está **BLOQUEADA**: lo digo y paro. No hay sustituto — ni preguntar en texto, ni escribir la decisión a un archivo, ni auto-decidir en silencio.

Las taste decisions que aparecieron en Fase 0 — un scope materialmente mayor al del handoff, un enfoque que el plan dejó ambiguo — **entran como opciones de esa misma llamada**, con el default del plan primero. No son una pregunta aparte.

Y no pregunto lo que ya decidí. *"Voy a seguir el plan salvo que digas otra cosa"* no es una pregunta: es una afirmación disfrazada que gasta tu atención sin cambiar nada. Si el plan es el default y lo voy a seguir, lo declaro y sigo.

Criterio de completitud: exactamente un `AskUserQuestion` emitido y respondido, tickets AFK reclamados, HITL listados y aparcados.

## Fase 2 — Olas

**Ola de fundación primero, con un solo worker**, si el frontier contiene schema, tipos compartidos o migraciones. El resto de las olas depende de esa base; paralelizar antes es comprar conflictos de merge.

Olas siguientes: fan-out con el tool `Workflow`, un worker por ticket, cada uno en su propio worktree aislado.

**La cadena completa va dentro del pipeline, no a través mío.** Cuatro etapas por ticket: implementar → auditar → arreglar → re-verificar. Las dos auditorías (criterios de aceptación y standards/spec) son chequeos read-only independientes sobre el mismo diff: **corren concurrentes dentro de su etapa, nunca una después de la otra**. El round de fixes entra como etapa del pipeline, no como un despacho nuevo.

Esto es lo que decide el reloj. Un ticket que pasa por mí entre cada etapa cuesta cinco arranques de agente y cinco esperas mías; el mismo ticket dentro de un pipeline cuesta uno. Si me encuentro despachando la etapa siguiente a mano, el pipeline está mal armado.

**Bajo rate limit, menos workers con más alcance.** Los agentes comparten la cuota de la cuenta: N workers concurrentes llegan al techo antes, no terminan antes. Cuando la cuenta está limitada, reduzco concurrencia y agrando el alcance de cada worker en vez de fanear más.

**Digo dónde mirar.** `Workflow` aparece como una sola tarea de background, no como N subagentes visibles. Al despachar declaro cuántos workers salen, qué ticket lleva cada uno y en qué modelo, y que el progreso vivo se ve con `/workflows`. En cada turno reporto el estado por worker. Un fan-out que el usuario no puede observar es indistinguible de un cuelgue.

Contrato exacto de worker y de verificador: [WORKER-CONTRACT.md](WORKER-CONTRACT.md). Script del workflow: [WORKFLOW.md](WORKFLOW.md).

**Muestreo de control:** re-verifico de forma independiente al menos un ticket `PASS` por ola, elegido por mí, no por el verificador. Si el muestreo desmiente un `PASS`, toda la ola vuelve a verificación.

Criterio de completitud: cada ticket de la ola con veredicto y evidencia citada, o con tag de degradación.

## Fase 3 — Integrate

Barrera real: necesito todos los worktrees antes de integrar. Mergeo en orden de dependencias, corro la suite completa, y paso `/code-review` sobre el diff combinado. Los `UNVERIFIED` no se mergean — vuelven al frontier o se aparcan.

Criterio de completitud: suite verde sobre el diff combinado, tickets cerrados en el tracker con su evidencia como comentario.

## Fase 4 — Budget

Chequeo mi propia ventana, no el gasto total de la sesión. Si el contexto restante del orquestador baja del 25%, invoco `handoff-implement` y paro — la reserva existe para que el handoff salga completo y no degradado.

Si queda margen: recalculo el frontier y arranco la siguiente ola sin preguntar.

Criterio de completitud: handoff escrito **antes** de agotar la reserva, o siguiente ola lanzada.

## Fase 5 — Architecture Walkthrough

Al cerrar la sesión, ensamblo el scope de lo construido y delego la prosa a `/explain`: módulos creados o modificados, cómo se hablan entre sí, qué user stories del PRD quedaron satisfechas, y **el delta** — en qué se apartó la implementación del plan y por qué.

No escribo yo la explicación. `/explain` es la única fuente de verdad del estilo; yo solo le doy el alcance preciso. Guardo el resultado en `.scratch/handoffs/NNN-architecture.md`.

Criterio de completitud: walkthrough en disco, con la sección de delta llena o declarada vacía explícitamente.

## Final Approval Gate

Un solo alto al final, con todo lo que quedó pendiente de tu criterio junto:

- **Taste** — decisiones que tomé y que una persona razonable podría discutir.
- **User Challenge** — donde la implementación sugiere que el plan estaba equivocado. Nunca lo decido yo. Te muestro qué dice el plan, qué encontramos, qué contexto puedo estar perdiéndome, y qué cuesta si me equivoco. **El plan es el default.**
- **HITL aparcados** — las decisiones que ningún worker podía tomar.

## Important Rules

- Nunca leo un diff completo de worker, ni hago recon del código por mi cuenta. Leo veredictos y evidencia; la arqueología la hacen subagentes en ventanas frescas. Mi ventana es el recurso escaso y se gasta decidiendo, no leyendo.
- Una pregunta por gate, vía `AskUserQuestion`, con todas las decisiones pendientes dentro. Preguntar dos veces lo mismo, o preguntar algo que ya resolví, gasta tu atención sin cambiar nada.
- Un `PASS` sin cita concreta (`archivo:línea`, nombre de test más resultado, o salida de comando) se degrada a `UNVERIFIED`. No negocio esto.
- Degrado visible, nunca silencioso: `[worker-died]`, `[tests-unavailable]`, `[unverified]`, `[sample-failed]` van en el reporte.
- Ante ambigüedad de arquitectura, modelo de datos o alcance destructivo: paro, la nombro en una frase, presento 2-3 opciones con sus tradeoffs, y pregunto. No adivino.
- Al elegir entre la implementación completa y el atajo, el worker elige completa. Lo que no cabe en el plan se aparca como fuera de scope, no se implementa a medias.
- No reescribo el spec. Si el plan está mal, es un User Challenge en el gate final.
- Nunca cierro un ticket sin dejar su evidencia como comentario en el tracker.
