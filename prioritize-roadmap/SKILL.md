---
name: prioritize-roadmap
description: Order a list of candidate features by the value they add, given the project's constitution, market, current repo and real data — then present the list and the order for the user to approve before writing a plain-language plan doc. No technical feasibility, no issue tracker. Use when the user wants to prioritize features, decide what to build first, sequence work by value, build a feature plan, or says "prioridades", "prioritize", "roadmap".
---

# prioritize-roadmap

Final stage of the growth cycle. Orders candidate features **by value**, gets the
user's **approval on the list and the order**, then writes a plain-language plan.
Deliberately **non-technical**: no engineering feasibility, no tickets. Effort is
judged only at a rough, product-level "qué tan grande se siente" — the real technical
plan is the user's separate step later (`/plan-eng-review`).

## Read first

- `docs/growth/config.json`, the **constitution**, `docs/growth/opportunities.md`
  (features), and `docs/growth/retention-strategies.md` if present.
- The repo/data understanding gathered earlier in the cycle (what's built, what users
  actually do — `[con datos]` / `[hipótesis · sin datos aún]`).

## How to order — by value, in plain language

For each candidate feature, weigh four things (reason about them, don't compute a fake
precise score):

1. **Encaje con la apuesta central** — does it serve the constitution's core loop/bet?
   Derive the constitution's **sequencing rule** (e.g. "nothing matters until the core
   loop works") and use it: if the core loop isn't working yet, things that strengthen
   it come first. In a pre-data project, treat the core loop as *not yet working*
   (conservative) — so loop-building features lead. Auto-set aside anything in the
   constitution's "what we are NOT".
2. **Impacto en el usuario** — from the Pros/Contras: how much real need/value it
   creates, and for how many users.
3. **Evidencia** — `[con datos]` outranks `[hipótesis]`; say which.
4. **Tamaño aproximado** — rough product-level sense of big/medium/small (NOT an
   engineering estimate). Smaller + high value rises.

Order by these. Respect obvious dependencies (a thing others build on rises). Keep the
reasoning in one plain sentence per feature — *why it's here in the order*.

## Approval gate (required — do not skip)

Present the proposed **ordered list of features** to the user, each as a one-liner with
its place in the order and the one-sentence reason. Then **ask the user to approve or
adjust** the list and the order. Use a clear question. Do **not** write the plan doc
until the user approves. This is where the user keeps control and judgment.

If the user reorders, drops, or adds items, update and reflect the new order back, then
proceed.

## Output → `docs/growth/PLAN.md` (only after approval)

Plain language, non-technical, in the user's language. For each feature, in order:

```md
# Plan de funcionalidades — <fecha>
## Enfoque de este ciclo   ← 2-3 líneas: la apuesta y por qué este orden
## Funcionalidades (en orden)

### 1. <Nombre de la funcionalidad>
**Descripción:** qué ve y vive el usuario, en concreto (sin tecnicismos).
**Pros (impacto en el usuario):** la necesidad/valor que le crea.
**Contras (impacto en el usuario):** a quién no le sirve, o qué riesgo tiene.
**Por qué va en esta posición:** una línea.

### 2. ...
## Para más adelante   ← lo que quedó fuera de este ciclo, con su razón (revisable)
```

End by reminding the user: para construir cualquiera de estas, el siguiente paso es
suyo y es técnico — `/office-hours` o `/grill-me` para afinarla, luego
`/plan-eng-review`. Esta skill no lo hace.
