---
name: retention-strategy
description: Generate retention and engagement strategies by mining proven mechanics from market leaders (Duolingo, Whoop, etc.), decoding the psychology behind each, and adapting them to this product's context and market. Cross-category pattern transfer. The generative twin of retention-lens (which evaluates). Use when the user wants retention strategies, engagement/habit features, "ideas like Duolingo/Whoop", mechanics that create user need/craving, "how do we retain users", or "estrategias de retención".
---

# retention-strategy

Proposes retention mechanics adapted to *your* product — it does not evaluate ones you
already have (that's `retention-lens`). Generic across products; the constitution and
market context supply the domain. Pairs with `retention-lens`: this **generates**,
`retention-lens` **validates**.

## Read first

- `docs/growth/config.json`, the **constitution** (thesis, core loop, target user,
  "what we are NOT", any tone rules like "no judgment").
- `docs/growth/market-radar.md` if present (positioning, moat, what competitors do).
- The pattern catalog: **[PATTERNS.md](PATTERNS.md)** — canonical, proven mechanics
  with their psychology, exemplars, fit, and risks. Read it before proposing.

## Method

1. **Diagnose the retention-need profile.** From the constitution + any metrics,
   decide which stage is the binding constraint — don't propose everything:
   - **Activation** — first session / first week (new user who doesn't know the app).
   - **Daily habit** — forming the recurring loop.
   - **Long-term retention** — keeping committed users past the novelty.
   - **Resurrection** — winning back lapsed users.
   Name the 1–2 stages that matter most right now and design for those.

2. **Identify the internal trigger to own.** Durable retention forms when the product
   becomes the reflexive answer to a recurring emotion/situation (Whoop owns "how do
   I train today?"). State the one internal trigger this product should own.

3. **Select mechanics by relevance, cross-category.** Pull candidates from PATTERNS.md
   that fit the need profile + trigger — *regardless of industry*. The best transfers
   come from outside the category (Duolingo streaks → a nutrition app). Avoid copying
   only same-category competitors; the constitution's "what we are NOT" usually forbids it.

4. **Research live for the specifics (hybrid).** Use `WebSearch`/`WebFetch` to (a)
   pull current, concrete numbers on a mechanic's impact, and (b) find mechanics
   newer or more niche than the catalog. Cite sources. Prefer primary/measured data
   ("streak freeze cut churn 21%") over generic advice.

5. **Adapt each mechanic to context — this is the actual work.** For every candidate
   produce: how it concretely looks in *this* product, for *this* user, in *this*
   market; which **core-loop step** it strengthens; and the **psychological principle**
   named explicitly.

6. **Apply the guardrail.** Sustainable habit vs manipulative engagement (see
   PATTERNS.md → Guardrail). Reject or reshape anything that manufactures
   anxiety/guilt/FOMO, rewards a vanity metric, or traps rather than serves —
   especially under any tone rules in the constitution.

## Output → `docs/growth/retention-strategies.md`

Write in the user's language (Spanish for this project), **plain and non-technical** —
readable by a non-engineer. No stacks, no architecture. Each mechanic uses the
**Descripción / Pros / Contras** format so the user can judge user-impact directly:

```md
# Estrategias de retención — <fecha>
## Para qué etapa diseñamos   ← activación / hábito diario / largo plazo, y por qué
## El gatillo interno a poseer ← la pregunta/emoción recurrente que la app debe responder

## Mecánicas candidatas

### <Nombre>  (ej. "Racha de conversación, no de perfección")
**Descripción:** qué ve y vive el usuario, concreto. (ej. "Se le muestra en un icono
la racha de días seguidos hablando con Vera; si falla un día la puede recuperar — no
puede fallar dos días seguidos, o tiene X recuperaciones al mes; la animación hace
sentir la importancia de la racha.")
**Pros (impacto en el usuario):** la necesidad/valor que crea.
**Contras (impacto en el usuario):** a quién no le sirve o qué riesgo trae.
**De dónde viene:** exemplar(s), cross-categoría [fuente].
**Psicología:** el principio, en una línea simple.
**Refuerza:** qué parte del loop / objetivo (1 línea, no técnica).
**Cuándo:** ahora | siguiente | después.

## Notas de evidencia        ← impactos medidos encontrados, con fuentes
```

These are **candidates**, not a plan. Hand off:
- to `opportunity-scan` / `prioritize-roadmap` to turn into ordered features, and/or
- to `retention-lens` to pressure-test the top picks on Hook/Fogg before committing.

End with the top 3 mechanics for the named stage and the single internal trigger to own.
