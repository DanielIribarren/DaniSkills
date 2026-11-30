# DaniSkills

Mis skills de Claude Code, **genéricas y reusables** en cualquier proyecto. Esta es la
**copia fuente real** (`~/workspace-projects/DaniSkills`); `~/.claude/skills/<nombre>`
son symlinks que apuntan acá, así Claude Code las lee igual y yo edito en un solo lugar
versionado.

## Familia "growth" (proceso de producto, no técnico)

```
market-radar → entender repo+data → retention-strategy → opportunity-scan
   → prioritize-roadmap (apruebas lista+orden) → docs/growth/PLAN.md
```

| Skill | Qué hace |
|---|---|
| `growth-loop` | Orquesta el ciclo completo; bootstrap; termina en `PLAN.md` tras tu aprobación |
| `market-radar` | Mercado, competidores, gaps, moat |
| `retention-strategy` | Mina mecánicas de líderes (Duolingo/Whoop) + research → las adapta (Pros/Contras). Catálogo en `PATTERNS.md` |
| `opportunity-scan` | Convierte estrategia+mercado+repo+data en funcionalidades (Pros/Contras) |
| `prioritize-roadmap` | Ordena por valor, te pide aprobar, escribe el doc |
| `retention-lens` | Evalúa una pantalla/feature por psicología (Hook/Fogg/habit loop) |

El proceso NO toca GitHub ni hace análisis técnico — eso lo corres tú después con
gstack (`/office-hours` o `/grill-me` → `/plan-eng-review`).

## Otras skills

| Skill | Qué hace |
|---|---|
| `mvp-agent` | Framework de diseño para agentes LLM: decide qué lógica va en el prompt vs. en el código |

## Videos de producto

| Skill | Qué hace |
|---|---|
| [`video-saas-premium`](video-saas-premium/README.md) | Videos de lanzamiento SaaS con HyperFrames, GSAP, Three.js y audio opcional de ElevenLabs; compatible con Claude Code y Codex |

Incluye scripts, kit visual, referencias y plantilla. Obra original de Rayyan Montoya, distribuida con su licencia MIT.

## Setup en una compu nueva

```bash
git clone https://github.com/DanielIribarren/DaniSkills.git ~/workspace-projects/DaniSkills
for s in ~/workspace-projects/DaniSkills/*/; do
  name=$(basename "$s")
  [ -f "$s/SKILL.md" ] && ln -sfn "$s" "$HOME/.claude/skills/$name"
done
```

## Editar

Edita los `SKILL.md` acá (o vía el symlink, es el mismo archivo). `git commit` para
versionar. Claude Code toma los cambios al reiniciar la sesión.
