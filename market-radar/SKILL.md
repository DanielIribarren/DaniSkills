---
name: market-radar
description: Map the competitive and market landscape for a product and find where it can be uniquely and durably defensible (the moat). Reads the project's constitution, researches real competitors on the web, and writes a market-context artifact. Use when the user wants market context, competitor analysis, differentiation, positioning, "where can we win", "market radar", or "contexto de mercado".
---

# market-radar

Stage 1 of the growth pipeline. Produces the market context everything else reasons
from. Generic across products — the sharpness comes from the **constitution**, not
from this file.

## Read first

- `docs/growth/config.json` → `constitution`, `category`. If no config exists, run
  the `growth-loop` bootstrap first (or create a minimal config inline).
- The **constitution**: extract the thesis, the intended moat, the core loop, the
  target user, and the "what we are NOT" list. The market analysis must serve *this*
  positioning — not a generic SWOT.

## What to do

1. **Define the category precisely.** Not "fitness app" but the real arena the
   product competes in (e.g. "AI nutrition coaching for Spanish-speaking LATAM").
   Narrow categories reveal real gaps; broad ones hide them.

2. **Research real competitors — do not answer from memory.** Use `WebSearch` /
   `WebFetch` (or `/browse`) to pull current facts: pricing, positioning, recent
   reviews, what users praise and complain about. Cover the obvious leaders *and*
   the adjacent/indirect players that solve the same job differently.

3. **For each competitor, capture:** strength, critical weakness, and — most
   important — **the job they leave undone**. The gap is in the undone jobs.

4. **Find the moat candidates.** A real moat is something that gets *harder for
   competitors to copy over time*, not a feature. Test each candidate against:
   - Does it compound with usage/time/data? (data network effects, behavioral memory)
   - Is it expensive or unattractive for incumbents to replicate? (geography,
     language, segment they ignore, business-model conflict)
   - Does it match the constitution's stated moat? If the constitution claims a moat
     the market doesn't support, **say so** — that is a finding, not an error to hide.

5. **Name the wedge.** One sentence: the specific gap × specific user where this
   product wins first, before expanding.

## Output → `docs/growth/market-radar.md`

```md
# Market Radar — <date>
## Category & arena
## Competitor map        ← table: player | strength | critical weakness | job left undone
## Gaps (jobs nobody does well)
## Moat candidates       ← each scored: compounds? · hard to copy? · matches constitution?
## The wedge             ← one sentence
## Honest risks          ← where the constitution's positioning is NOT yet supported
```

Keep claims sourced. Mark anything you couldn't verify as `[unverified]`. End with
the wedge sentence and the single biggest risk to the positioning.
