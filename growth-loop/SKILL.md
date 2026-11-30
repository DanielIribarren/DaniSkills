---
name: growth-loop
description: Product-strategy pipeline that decides what to build next — market context, repo+data understanding, retention strategy, feature definition, then a prioritized feature plan you approve. Outputs a plain-language doc (no technical analysis, no issue tracker). Bootstraps a per-project "constitution" and config on first run. Use when the user wants to run a growth or product-strategy cycle, decide what features to build, iterate the app's focus, or says "growth loop", "qué construyo ahora", "estrategia de producto".
---

# growth-loop

Runs the growth cycle end to end and stops at a **plain-language, approved feature
plan**. It deliberately contains **no technical analysis and no issue-tracker
handoff** — that comes later, by the user, with gstack skills. The sub-skills can
also be run alone.

```
market-radar → understand repo+data → retention-strategy
   → opportunity-scan (user story per feature; you approve each one-by-one)
   → prioritize (you approve the list + order) → docs/growth/PLAN.md
```

## Governing rules (apply to the whole family)

1. **Domain specifics live in the constitution, never in the skill.** Read it; don't
   hardcode domain assumptions.
2. **Explain meaning and reason — never a rigid checklist.** Flags/states are context.
3. **Hybrid data, always honest.** Live metrics when they exist; thesis when not.
   Label claims `[con datos]` or `[hipótesis · sin datos aún]`.
4. **Plain language, non-technical.** All user-facing output is in the user's language
   (Spanish for this project), readable by a non-engineer. No stacks, no file paths,
   no architecture. Every feature uses the **Descripción / Pros / Contras** format.
5. **Auto-configure, cache, reuse** via `docs/growth/config.json`.
6. **No code, no tickets here.** This pipeline never touches the issue tracker and
   never does engineering feasibility. It ends at the approved plan.

## Step 0 — Bootstrap (run once; skip if `docs/growth/config.json` exists)

Read `docs/growth/config.json`. If missing, create it:
1. **Find the constitution** (thesis, moat, core loop, "what we are NOT"). If it's not
   markdown (e.g. `.docx`), distill it once into `docs/growth/CONSTITUTION.md`. If none
   exists, offer `/office-hours` → `/plan-ceo-review` and stop until it does.
2. **Wire the data source** — which DB/MCP holds real user data (else `type:"none"`).
3. **Write config:**
   ```json
   {
     "constitution": "docs/growth/CONSTITUTION.md",
     "constitutionSource": "<original, if distilled>",
     "category": "<one-line market category>",
     "dataSource": { "type": "supabase-mcp|none|manual", "env": "prod", "metricMap": {} },
     "artifactsDir": "docs/growth",
     "dataThresholds": { "minUsers": 20, "minDays": 30, "minSamples": 5 }
   }
   ```

## The pipeline

Run in order. Read each artifact yourself between steps and give the user the
headline before continuing.

1. **Definir mercado** — `market-radar` → `market-radar.md`. (Skip if fresh; ask.)
2. **Entender repo + data** — read the codebase / `CONTEXT.md` to know what's already
   built, and query the data source (hybrid; respect `dataThresholds`). Summarize in
   plain language: what exists, what users actually do (or "sin datos aún"). This
   context feeds every step below.
3. **Estrategia de retención** — `retention-strategy` → `retention-strategies.md`.
   Each mechanic in **Descripción / Pros / Contras** (user impact). This comes
   *before* feature definition: retention is the lens, not an afterthought.
4. **Definir funcionalidades** — `opportunity-scan` → `opportunities.md`. Turns the
   retention strategy + market + repo/data into concrete features. **Interactive and
   one feature at a time:** for each, it writes a **detailed user story** (Como… quiero…
   para…) plus acceptance criteria, explained in plain **child-simple language** (“en
   simple, como a un niño”), and **asks you to approve / adjust / discard it before
   moving to the next**. Only approved features land in `opportunities.md`. This is
   where the end result and impact of each feature get pinned down.
5. **Prioridades + tu aprobación** — `prioritize-roadmap`. Orders features by value
   given the constitution, market, current repo and data — **then presents the list
   and the order and asks you to approve or adjust before writing anything.**
6. **El doc** — once approved, write `docs/growth/PLAN.md`: the ordered features in
   plain language with Descripción / Pros / Contras and one line of *why this order*.

## After growth (NOT part of this pipeline — the user does this)

When ready to build a feature from `PLAN.md`, the user runs, on their own:
`/office-hours` or `/grill-me` to sharpen it → `/plan-eng-review` for the technical
plan → implement. Growth-loop does not do this and must not invoke it.

## Output

End with: the retention angle chosen, the approved feature list in order (plain
language), and a pointer to `docs/growth/PLAN.md`. Remind the user that the technical
next step is theirs to trigger with the gstack skills.
