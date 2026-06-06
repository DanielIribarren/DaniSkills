---
name: opportunity-scan
description: Define concrete candidate features by turning the retention strategy, market context, the actual repo state, and real data into a clear list — each described in plain language with Pros and Cons of its impact on the user. Tags each as data-backed or hypothesis. No technical analysis. Use when the user wants to define features to build, turn strategy into concrete functionality, decide what to work on, or says "definir funcionalidades", "opportunity scan", "oportunidades", "qué construir".
---

# opportunity-scan

The "define the features" stage. Turns the retention strategy + market + repo/data
into **concrete candidate features**, each in plain language with **Pros / Contras**
for the user. It does **not** prioritize (that's `prioritize-roadmap`) and does **not**
do any technical analysis. Generic across products; the constitution supplies the domain.

## Read first

- `docs/growth/config.json`, the **constitution**.
- `docs/growth/retention-strategies.md` — the retention mechanics already proposed
  (run `retention-strategy` first if missing; many features come straight from here).
- `docs/growth/market-radar.md` — gaps and wedge.
- The repo/data understanding from earlier in the cycle: what's already built, and what
  users actually do (`[con datos]` / `[hipótesis · sin datos aún]`).

## What to do

Cross-reference four sources and write concrete features:

1. **Retention strategy** — the biggest source; turn each chosen mechanic into a feature.
2. **Constitution** — every feature must serve the thesis/core loop. Anything in
   "what we are NOT" is dropped.
3. **Repo reality** — what's built vs. what the constitution promises but the code
   doesn't deliver yet. Gaps there are features.
4. **Market gaps** — the undone jobs / wedge from `market-radar.md`.

Define each feature **from the user's point of view** — what they see and live, not
how it's built. If you can't describe it without tech, you're going too deep; stop.

## Honesty rule

Tag each feature `[con datos: <número>]` or `[hipótesis · sin datos aún: <qué lo
confirmaría>]`. Never dress a hypothesis as data. In a pre-data project, expect mostly
hypotheses — say so plainly.

## Output → `docs/growth/opportunities.md`

Plain language, non-technical, user's language. **Do not rank** — just define clearly.

```md
# Funcionalidades candidatas — <fecha>
## Estado de datos   ← usuarios / días / muestras vs umbral; qué se sabe y qué no

## Funcionalidades

### <Nombre de la funcionalidad>
**Descripción:** qué ve y vive el usuario, concreto y sin tecnicismos.
**Pros (impacto en el usuario):** la necesidad/valor que le crea.
**Contras (impacto en el usuario):** a quién no le sirve, o qué riesgo/costo tiene.
**Evidencia:** [con datos: <número>] | [hipótesis · sin datos aún: <qué lo confirmaría>]
**Refuerza:** qué parte del loop / objetivo (1 línea, no técnica).
**Tamaño aproximado:** grande / mediano / chico (sensación de producto, NO estimación técnica).

## Lo que la constitución promete y el producto aún no entrega
```

End with the count of features and how many are `[con datos]` vs `[hipótesis]`. The next
step is `prioritize-roadmap`, which orders these and asks the user to approve.
