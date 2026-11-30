# Formato del handoff de implementación

Un archivo por sesión: `.scratch/handoffs/NNN-<slug>.md`. `NNN` arranca en `001` y solo incrementa.

El frontmatter es **machine-readable** — `/implement-swarm` lo parsea sin leer la prosa, y eso es lo que le permite arrancar sin gastar contexto. Las claves son canónicas en inglés; la prosa va en el idioma del usuario.

## Plantilla

```markdown
---
mode: plan→impl | impl→impl
session: NNN
prd: "<id o URL del PRD/spec — la fuente del destino>"
handoff_path: "<ruta ABSOLUTA de este archivo>"

# Un entry por repo donde se escribe código. Un solo repo = un solo entry.
# El repo donde vive el plan NO va acá salvo que también se toque.
targets:
  - repo: <nombre>
    path: <ruta absoluta del workspace>
    base_sha: <sha completo de HEAD>
    branch: <rama>
    verify_cmd: "<el comando que corrí y vi pasar, o vacío>"
    typecheck_cmd: "<idem, o vacío>"
    tickets: ["<ids que se implementan en este repo>"]

frontier: ["<solo tomables: abiertos, SIN bloqueos abiertos, sin reclamar>"]
in_flight: ["<ids reclamados con trabajo a medias>"]
blocked: [{ ticket: "<id>", blocked_by: ["<ids>"] }]
parked_hitl: ["<ids que requieren decisión humana>"]
done: ["<ids cerrados con evidencia>"]
unverified: ["<ids implementados sin evidencia — deuda>"]
orchestrator_budget_pct: <% de la ventana del orquestador consumido al cortar>
---

# Sesión NNN — <título corto>

## Dónde estamos

Dos o tres frases. Qué se logró en esta sesión y qué es lo siguiente. Sin repetir el
plan — el lector puede abrir el PRD.

## Ledger de tickets

| Ticket | Estado | Evidencia |
|---|---|---|
| #144 | DONE | `pnpm test src/auth` 12 passed · `auth.ts:47` |
| #151 | IN_FLIGHT | rama `feat/151`, migración escrita, UI sin empezar |
| #149 | PARKED_HITL | necesita decisión: ¿sesión en cookie o en header? |
| #153 | UNVERIFIED | implementado, suite no corrió (ver riesgos) |

Estados canónicos: `DONE` · `IN_FLIGHT` · `BLOCKED` · `PARKED_HITL` · `UNVERIFIED`.
`DONE` exige la columna de evidencia llena. Sin evidencia es `UNVERIFIED`.

## Hechos descubiertos

Solo lo que resultó distinto de lo que el plan asumía, y que costaría más de cinco
minutos re-descubrir.

- El seam real de auth no es `AuthService` sino `SessionStore` — el plan asumía mal.
- `pnpm test` completo tarda 8 min; para iterar usar `pnpm test <archivo>`.
- Las migraciones necesitan `supabase db reset` antes de correr, no solo `db push`.

## Enfoques que fallaron

Con la razón. Sin esto la próxima sesión repite el error.

- Intentado: mockear `SessionStore` en los tests → los tests quedaron acoplados a la
  implementación y se rompían con cualquier refactor. Se usa la DB de test en su lugar.

## Deuda de review

Hallazgos aceptados a sabiendas, con el ticket donde se pagan.

- `#146` dejó validación duplicada en dos handlers. Se limpia en `#158`.

## Riesgos y estado sucio

Lo que puede morder a la próxima sesión, en este orden de prioridad:

1. **Secretos vivos en el repo.** Credenciales, tokens o claves commiteadas van siempre
   primero, con el archivo y el alcance de la exposición. No es un pendiente entre otros:
   es un incidente activo que corre en paralelo a la feature y necesita rotación más
   limpieza de historial, no solo un `.gitignore`.
2. **Artefactos sin commitear que se pierden al cambiar de rama.** Un PRD untracked en
   `develop` desaparece cuando la próxima sesión hace checkout. Nombrarlo explícitamente.
3. **Código a medias en worktrees.** Qué worktree, qué ticket, y si se recupera o descarta.

Ejemplo:

- **Credenciales BVC vivas en `apps/api/.env`, commiteadas.** Rotar y limpiar historial.
  Independiente de la feature; ya en vuelo en `chore/untrack-api-env-secrets`.
- PRD sin commitear en `develop` — preservar antes de cambiar de rama.
- `#151` tiene cambios sin commitear en su worktree. Recuperar o descartar antes de
  reclamar el ticket de nuevo.

## Next session contract

- **Modo de la sesión:** implementación
- **Skill a invocar:** `/implement-swarm .scratch/handoffs/NNN-<slug>.md`
- **Tickets elegibles:** los de `frontier`
- **Decisiones que te esperan:** los de `parked_hitl`
- **Primer chequeo:** confirmar que `git rev-parse HEAD` == `base_sha`
```

## Reglas del formato

**`frontier` y `blocked` son excluyentes.** Un ticket con cualquier bloqueo abierto va en `blocked` con sus bloqueadores, nunca en `frontier`. `frontier` es el campo del que `/implement-swarm` despacha workers: un bloqueado ahí significa un worker lanzado sobre trabajo que todavía no se puede hacer. La prosa no rescata esto — el frontmatter se lee primero y se obedece.

**El plan no es un target.** `targets` lista solo los repos donde se escribe código. Si el plan vive en un repo que no se toca, va en `prd` como puntero y nada más. Confundirlos hace que el chequeo de anclas compare el sha equivocado y aborte la sesión por una deriva que no existe.

**Toda ruta que cruce repos es absoluta.** `handoff_path`, `targets[].path` y la ruta del contrato final. Una ruta relativa resuelve solo desde el repo donde se escribió el handoff, que casi nunca es donde corre la implementación.

**Secciones vacías se omiten, no se rellenan.** Un "Enfoques que fallaron: ninguno" es un no-op. Si no hay nada, la sección no existe.

**La columna de evidencia no admite prosa.** Va `archivo:línea`, nombre de test más resultado, o salida de comando. "Verificado manualmente" no es evidencia.

**`prd` es obligatorio y es un puntero.** Si no hay PRD ni spec, el handoff no debería existir todavía — falta correr `/to-prd` o `/to-spec` primero.

**Nada de rutas de archivo en la prosa** salvo cuando la ruta *es* el hecho descubierto. Las rutas envejecen rápido; los ids de ticket no.

## Modo `plan→impl`

Primera sesión de relevo, sin código todavía. El ledger existe pero todos los tickets
están en `frontier` o `blocked`, y las secciones de hechos descubiertos, enfoques
fallidos y deuda de review normalmente se omiten enteras.

Lo que sí lleva: `verify_cmd` y `typecheck_cmd` **verificados corriéndolos**, porque es
el chequeo de aptitud que `/implement-swarm` exige antes de hacer fan-out. Si no corren
en la sesión de planificación, la sesión de implementación se entera cuando ya lanzó
workers.

## Modo `impl→impl`

Relevo entre olas. Lleva todo. El campo `orchestrator_budget_pct` registra en qué punto
se cortó, para calibrar cuántas olas caben por sesión en este repo.
