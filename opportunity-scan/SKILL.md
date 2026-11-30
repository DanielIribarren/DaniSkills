---
name: opportunity-scan
description: Define concrete candidate features INTERACTIVELY — for each one write a detailed user story explained in plain, child-simple language, present it on its own, and get the user to approve/adjust/discard it before moving to the next. Builds shared clarity on the end result and impact of each feature, one at a time. Tags each as data-backed or hypothesis. No technical analysis. Use when the user wants to define features to build, turn strategy into concrete functionality, decide what to work on, or says "definir funcionalidades", "opportunity scan", "oportunidades", "qué construir".
---

# opportunity-scan

The "define the features" stage. Turns the retention strategy + market + repo/data
into **concrete candidate features**, each with a **detailed user story** told in
**plain, child-simple language**, and walks the user through them **one at a time**,
approving each before the next. It does **not** prioritize/order (that's
`prioritize-roadmap`) and does **not** do any technical analysis. Generic across
products; the constitution supplies the domain.

The point of the interactivity: by approving each feature *with its user story and
acceptance criteria* before moving on, the user ends up with a crisp picture of the
end result of every feature — which makes its impact far easier to judge later.

## Read first

- `docs/growth/config.json`, the **constitution**.
- `docs/growth/retention-strategies.md` — the retention mechanics already proposed
  (run `retention-strategy` first if missing; many features come straight from here).
- `docs/growth/market-radar.md` — gaps and wedge.
- The repo/data understanding from earlier in the cycle: what's already built, and what
  users actually do (`[con datos]` / `[hipótesis · sin datos aún]`).

## Step 1 — Draft the candidate features (internally first)

Cross-reference four sources to draft the candidate list (do this work before talking
to the user; you'll present them one by one in Step 2):

1. **Retention strategy** — the biggest source; turn each chosen mechanic into a feature.
2. **Constitution** — every feature must serve the thesis/core loop. Anything in
   "what we are NOT" is dropped.
3. **Repo reality** — what's built vs. what the constitution promises but the code
   doesn't deliver yet. Gaps there are features.
4. **Market gaps** — the undone jobs / wedge from `market-radar.md`.

Define each feature **from the user's point of view** — what they see and live, not
how it's built. If you can't describe it without tech, you're going too deep; stop.

## Step 2 — Walk the user through them ONE AT A TIME (interactive, required)

Present **one feature at a time**, fully written out in the block format below. After
each, **ask the user to approve, adjust, or discard it** using a clear question
(`AskUserQuestion` with options like *Aprobar* / *Ajustar* / *Descartar*). Then:

- **Aprobar** → lock it and move to the next feature.
- **Ajustar** → revise the block from their feedback, show it again, ask again — loop
  until they approve. Adjusting the user story or acceptance criteria here is the whole
  value; don't rush past it.
- **Descartar** → drop it (note it in the "Descartadas" section with their reason).

Do **not** dump all features at once and ask for one bulk approval — the request is
explicitly one-by-one so the user builds a clear mental model of each end result.
Announce progress ("Funcionalidad 2 de 6") so the user knows how many remain.

### The per-feature block (this is what you present and what gets written)

```md
### <Nombre de la funcionalidad>
**En simple (como a un niño):** 2-3 frases con una analogía cotidiana — qué cambia
para la persona, sin una sola palabra técnica. (Estilo de la skill `explain`.)
**Historia de usuario:** Como <tipo de usuario>, quiero <lo que hace>, para <el
beneficio real que obtiene>.
**Cómo se vive (escenario):** un ejemplo concreto, paso a paso, de un usuario usándola.
**Lista para cuando… (criterios de aceptación):**
  - <criterio observable 1 — qué tiene que ser verdad para decir "funciona">
  - <criterio observable 2>
  - <criterio observable 3>
**Pros (impacto en el usuario):** la necesidad/valor que le crea.
**Contras (impacto en el usuario):** a quién no le sirve, o qué riesgo/costo tiene.
**Impacto esperado:** qué parte del loop/objetivo mueve y cómo se notaría (1 línea).
**Evidencia:** [con datos: <número>] | [hipótesis · sin datos aún: <qué lo confirmaría>]
**Tamaño aproximado:** grande / mediano / chico (sensación de producto, NO estimación técnica).
```

## Honesty rule

Tag each feature `[con datos: <número>]` or `[hipótesis · sin datos aún: <qué lo
confirmaría>]`. Never dress a hypothesis as data. In a pre-data project, expect mostly
hypotheses — say so plainly.

## Output → `docs/growth/opportunities.md`

Write the file **after** the interactive pass, containing **only the approved
features**, each in the full block format above. Plain language, non-technical, in the
user's language. **Do not rank** — just define clearly; ordering is the next step.

```md
# Funcionalidades candidatas — <fecha>
## Estado de datos   ← usuarios / días / muestras vs umbral; qué se sabe y qué no

## Funcionalidades aprobadas
### <bloque por funcionalidad, formato de arriba>
...

## Descartadas en esta sesión   ← nombre + razón de una línea (revisable)
## Lo que la constitución promete y el producto aún no entrega
```

End with the count of approved features and how many are `[con datos]` vs
`[hipótesis]`. The next step is `prioritize-roadmap`, which **orders** these and asks
the user to approve **the order** (not the definitions again — those were approved here).
