---
name: retention-lens
description: Evaluate any feature, screen, or flow through behavioral-science retention frameworks (Hook model, Fogg B=MAP, the habit loop, plus an extended menu) with an anti-dark-pattern guardrail. Works standalone on a single screen/feature and is also called by opportunity-scan. Use when the user wants a retention or psychology audit, habit-loop analysis, "why don't users stick", engagement/activation design, or says "retention lens".
---

# retention-lens

A reasoning lens, not a checklist. Given a feature, screen, flow, or opportunity,
diagnose where it stands on the frameworks below, find the **weakest link**, and
propose concrete changes. Generic across products — pull domain nuance (and any
"no judgment / no anxiety" style rules) from the constitution if one exists.

## Step 0 — Frame the behavior

State the **one specific behavior** you're designing for, and whether the problem is
**activation** (get them to do it the first times) or **retention** (keep them doing
it). The right framework differs:
- Activation problem → lead with **Fogg**.
- Retention problem → lead with the **Hook model**.

## Core frameworks (apply the relevant ones, explain your reasoning)

**Hook model (Nir Eyal)** — the loop that builds habits:
- **Trigger** — external (push, email, icon) vs internal (an emotion/situation the
  product becomes the answer to). Durable retention = the internal trigger forms.
- **Action** — the simplest behavior in anticipation of reward. Reduce friction here.
- **Variable reward** — reward with uncertainty (of the tribe / hunt / self). Fixed
  rewards stop motivating; variability sustains.
- **Investment** — the user puts something in (data, effort, content) that makes the
  next loop better and raises switching cost.
Find which of the four is missing or weakest — that's the leak.

**Fogg Behavior Model (B = MAP)** — a behavior fires only when **Motivation**,
**Ability**, and a **Prompt** converge at the same moment.
- Low adoption is usually an **Ability** problem (too hard), not motivation. Make it
  easier before trying to motivate.
- A prompt with no ability, or ability with no prompt at the right moment, both fail.
- Diagnose: at the moment of the behavior, which of M/A/P is the binding constraint?

**Habit loop (cue → routine → reward)** — does the product *own the cue*? Habits
form when the cue is reliable and the reward is immediate. A product that waits for
the user to remember is not in the loop.

## Extended menu (reach for when relevant)

- **Variable reward / intermittent reinforcement** — vary feedback, not spam it.
- **Loss aversion · streaks · endowed progress** — people protect progress they feel
  they own; "head start" framing beats starting from zero. (Define streaks so they
  reward the *real* behavior, not a perfectionist one.)
- **Self-Determination Theory (autonomy · competence · relatedness)** — sustainable
  motivation is intrinsic. Coercion and pure extrinsic rewards decay.
- **Peak-end rule** — people remember the peak and the end of an experience; design those.
- **Defaults & friction** — the default is what most people do; remove steps before adding nudges.
- **Commitment devices · social proof** — use sparingly and honestly.

## Guardrail — sustainable retention vs manipulative engagement (always check)

Distinguish habit formation that serves the user's own goal from engagement that
serves only the product's metrics. Flag it when a candidate:
- manufactures anxiety, guilt, or FOMO to drive opens;
- rewards a vanity behavior instead of the behavior the user actually wants;
- makes leaving costly by trapping data rather than by delivering value;
- optimizes time-in-app when the user's goal is served by *less* time.
Healthy retention = the user is glad you pulled them back. If a constitution sets
tone rules (e.g. "no judgment"), enforce them here.

## Output

For each lens you applied: where the thing stands, the **weakest link**, and 1–3
**concrete changes** (not abstractions) that strengthen it. End with: the single
highest-leverage change, and whether it passes the guardrail.
