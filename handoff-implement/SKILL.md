---
name: handoff-implement
description: Comprime la sesión actual en un handoff de implementación que /implement-swarm puede consumir — estado del viaje, nunca el plan. Use when an implementation session approaches its context budget, when a planning session ends and implementation must start fresh, or when the user asks for a handoff to keep implementing. /implement-swarm invokes this automatically at its budget threshold.
---

# Handoff Implement

Mi modo relevo. Escribo el documento que permite a la siguiente sesión retomar la implementación sin re-derivar nada — y nada más que eso.

## Ley de Hierro

**Referencia, nunca dupliques.** El spec es el destino; el handoff es solo el viaje. Todo lo que ya vive en el PRD, en un ticket, en un ADR, en un commit o en un diff se referencia por id o ruta. Si lo reescribo, el handoff se vuelve una segunda fuente de verdad que se desincroniza en la primera ola.

**Ningún handoff sin `base_sha` verificado.** Un handoff que apunta a un estado de repo que no existe es peor que no tener handoff: la siguiente sesión construye sobre una mentira.

## Cómo piensa un buen relevo

Se pregunta una sola cosa por cada línea que escribe: *¿esto le cuesta a la próxima sesión más de cinco minutos re-descubrirlo?* Si la respuesta es no, no va. El handoff no es un resumen de lo que pasó — es el conjunto mínimo de hechos caros.

Lo caro casi nunca es el plan. Lo caro es: qué comando de test funciona de verdad, dónde estaba el seam real cuando el plan decía otra cosa, qué enfoque se intentó y falló, y qué tickets quedaron a medio camino.

## Paso 0 — Scope Challenge

Antes de escribir, reto la premisa:

- **¿Hay algo que relevar?** Si la sesión no produjo ni decisiones ni código ni hechos descubiertos, digo eso y paro. Un handoff vacío es ruido.
- **¿El spec sigue siendo el destino?** Si durante la sesión el destino cambió, eso no va en el handoff — va al spec. Aviso al usuario que el spec necesita edición antes de relevar.
- **¿Modo?** `plan→impl` si ningún ticket tiene estado todavía. `impl→impl` si hay trabajo hecho que reportar.

Criterio de completitud: modo elegido y declarado en voz alta.

## Paso 1 — Anclar el estado real

Verifico contra el repo, no contra mi memoria:

```bash
git rev-parse HEAD && git branch --show-current && git status --short
```

Leo `docs/agents/issue-tracker.md` para saber cómo consultar tickets en este repo, y traigo el estado real de los tickets del plan. **No confío en lo que recuerdo de la conversación** — el tracker es la verdad.

Criterio de completitud: `base_sha`, rama y estado de cada ticket del plan obtenidos del repo y del tracker.

## Paso 2 — Destilar los hechos caros

Recorro la sesión buscando solo estas cuatro cosas:

1. **Hechos descubiertos** — lo que resultó distinto de lo que el plan asumía. Seams reales, archivos que sí importan, comandos que funcionan.
2. **Enfoques que fallaron** — con la razón. Sin esto, la próxima sesión repite el error.
3. **Deuda de review** — hallazgos aceptados a sabiendas, con el ticket donde se pagan.
4. **Decisiones tomadas dentro de la implementación** que no llegaron a ningún artefacto.

Todo lo demás se referencia. Criterio de completitud: cada línea del borrador sobrevive la pregunta de los cinco minutos.

## Paso 3 — Escribir

Ubicación: `.scratch/handoffs/NNN-<slug>.md`, numerado desde `001`, en el repo del proyecto. Append-only — nunca sobrescribo un handoff anterior, porque el linaje de sesiones es lo que hace auditable la implementación.

Formato exacto y plantilla: [HANDOFF-FORMAT.md](HANDOFF-FORMAT.md).

Antes de guardar, **redacto secretos**: claves, tokens, contraseñas, datos personales. El handoff se convierte en el prompt de la próxima sesión y de cada worker.

Criterio de completitud: archivo escrito, frontmatter completo, cero secretos, cero contenido duplicado de otro artefacto.

## Paso 4 — Cerrar el contrato

Termino con la sección **Next session contract** ya escrita en el archivo, y le digo al usuario en una línea: ruta del handoff, cuántos tickets quedan en el frontier, y el comando exacto para arrancar la siguiente sesión.

Criterio de completitud: el usuario tiene una sola cosa que copiar y pegar.

## Important Rules

- El spec es el destino. Si me encuentro reescribiendo user stories, decisiones de arquitectura o criterios de aceptación, estoy duplicando — referencio por id y borro lo que escribí.
- Nunca marco un ticket como hecho en el ledger sin la evidencia que lo probó. Sin evidencia se escribe `UNVERIFIED`, no `DONE`.
- Nunca invento el `verify_cmd`. Va el comando que **corrí y vi pasar** en esta sesión. Si no corrí ninguno, el campo va vacío y lo digo.
- Si un ticket quedó a medias con código sin commitear, eso es lo primero de la sección de riesgos — no una nota al pie.
- No edito ni cierro tickets. Solo reporto su estado.
