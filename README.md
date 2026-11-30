# DaniSkills

Colección de skills de Daniel para producto, implementación, validación y videos, usada junto a [Matt Pocock Skills](https://github.com/mattpocock/skills) y [gstack](https://github.com/garrytan/gstack). Las colecciones externas se instalan desde sus fuentes; este repositorio guarda las recetas locales y sus recursos portables.

## Catálogo

| Skill | Cuándo usarla | Dependencias / compatibilidad |
|---|---|---|
| [growth-loop](growth-loop/SKILL.md) | Orquestar descubrimiento y planificación de producto | Familia growth local |
| [market-radar](market-radar/SKILL.md) | Investigar mercado y competencia | Búsqueda web |
| [retention-strategy](retention-strategy/SKILL.md) | Diseñar estrategias de retención | Investigación y datos del producto |
| [opportunity-scan](opportunity-scan/SKILL.md) | Convertir evidencia en oportunidades | Contexto de producto y repositorio |
| [prioritize-roadmap](prioritize-roadmap/SKILL.md) | Ordenar oportunidades y escribir el plan | Salidas del ciclo growth |
| [retention-lens](retention-lens/SKILL.md) | Revisar una pantalla o feature | Contexto del flujo |
| [priorizar-tareas](priorizar-tareas/SKILL.md) | Priorizar el trabajo diario con restricción, RICE y retro | Tabla o hoja propia; esquema sin datos personales |
| [mvp-agent](mvp-agent/SKILL.md) | Diseñar agentes y separar prompt de código | Lectura y diseño |
| [fabrica-software](fabrica-software/SKILL.md) | Coordinar reporte → PRD → issues → código → evidencia | Matt Skills + validar-con-evidencia; Codex/Claude con herramientas disponibles |
| [handoff-implement](handoff-implement/SKILL.md) | Transferir el estado de una implementación entre sesiones | Git, spec y tracker del proyecto |
| [implement-swarm](implement-swarm/SKILL.md) | Ejecutar tickets por olas con verificadores independientes | Runtime Claude con Workflow y AskUserQuestion; ver limitaciones |
| [fix-with-second-opinion](fix-with-second-opinion/SKILL.md) | Corregir un bug con revisión independiente | Revisor nativo o CLI; gstack/codex opcional |
| [validar-con-evidencia](validar-con-evidencia/SKILL.md) | Probar comportamiento, capturas y CI de la revisión correcta | Suite del proyecto; Matt/tdd si se escriben pruebas |
| [explain](explain/SKILL.md) | Explicar código y arquitectura con analogías y mini-glosario; walkthrough de la Fase 5 de implement-swarm | Lectura del código o plan; incluida en este repo |
| [video-saas-premium](video-saas-premium/README.md) | Crear un video de lanzamiento SaaS | HyperFrames, Node, Python, ffmpeg; audio opcional |

## Cómo se combinan

```text
Producto: growth-loop → market-radar → retention-strategy
          → opportunity-scan → prioritize-roadmap → docs/growth/PLAN.md

Ingeniería: Matt/grilling → Matt/to-prd → Matt/to-issues
            → fabrica-software (Matt/implement + Matt/tdd + Matt/code-review)
            → validar-con-evidencia → explain

Sesiones largas: handoff-implement → implement-swarm (runtime Claude compatible)
                → handoff-implement → siguiente sesión

Cambios puntuales: fix-with-second-opinion → validar-con-evidencia
```

gstack complementa el flujo con revisión de producto, arquitectura, diseño y QA. Elegir un orquestador por trabajo: no encadenar `fabrica-software`, `implement-swarm` y `autoplan` como tres autoridades sobre los mismos tickets. Merge, publicación y deploy dependen de la autorización del usuario y las reglas del proyecto.

- [Dependencias, instalación externa y diferencias entre agentes](docs/DEPENDENCIAS.md).
- [Inventario local: 303 nombres, procedencia y decisiones de incorporación](docs/INVENTARIO-LOCAL.md).
- [Procedencia y cambios de portabilidad](docs/PROCEDENCIA.md).
- [Buenas prácticas para añadir o actualizar skills](CONTRIBUTING.md).

## Familia "implementación" (el puente planificación → código)

Este flujo requiere el runtime Claude compatible descrito en el catálogo. Cierra el hueco entre planificar y construir. Las skills de Matt Pocock y gstack cubren
ambos extremos pero nada orquesta el medio: la sesión de implementación con workers en
paralelo y el relevo entre sesiones.

```
/grill-with-docs o /wayfinder → /to-prd → /to-issues
   → /handoff-implement          (cierra la sesión de planificación)
   → /implement-swarm            (sesión nueva: olas de workers en paralelo)
   → /handoff-implement          (auto, al 25% de ventana restante) → repite
   → Fase 5 delega a /explain    (arquitectura construida, en lenguaje simple)
```

| Skill | Qué hace |
|---|---|
| `handoff-implement` | Handoff específico de implementación. Estado del viaje, nunca el plan — el spec sigue siendo el destino. Escribe `.scratch/handoffs/NNN-slug.md` con frontmatter machine-readable. Model-invocable para que `implement-swarm` lo dispare solo |
| `implement-swarm` | Capataz. Olas de workers paralelos en worktrees sobre el frontier de tickets, verificación independiente por evidencia, muestreo de control, y walkthrough final de arquitectura |

**Principios que heredan.** De Matt Pocock: el spec es el destino y los tickets el viaje;
la zona tonta arriba de 100K tokens; el paralelismo se gana arriba con aristas de bloqueo;
`the rate of feedback is your speed limit`. De Garry Tan (gstack): `AI models recommend,
users decide`; `no completion claims without fresh verification evidence`; `confidence is
not evidence`; `without a process, ten agents is ten sources of chaos`; degradar visible,
nunca en silencio.

**Las dos Leyes de Hierro.** Ningún ticket es `DONE` sin evidencia fresca producida por un
agente que no escribió ese código. Y sin loops de feedback en el repo, no hay fan-out.

## Instalar sin sobrescribir instalaciones existentes

Clona una sola vez:

```sh
git clone https://github.com/DanielIribarren/DaniSkills.git ~/workspace-projects/DaniSkills
```

Instala **una skill elegida** con sus recursos (ejemplo para Codex):

```sh
skill_name=priorizar-tareas
skill_source="$HOME/workspace-projects/DaniSkills/$skill_name"
skill_target="$HOME/.codex/skills/$skill_name"
mkdir -p "$HOME/.codex/skills"
if [ -e "$skill_target" ] || [ -L "$skill_target" ]; then
  echo "Ya existe: $skill_target. Compara antes de actualizar."
else
  cp -R "$skill_source" "$skill_target"
fi
```

Para Claude, cambia `.codex/skills` por `.claude/skills`. Para un agente que descubra `.agents/skills`, usa ese destino. Copiar toda la carpeta conserva referencias y plantillas; copiar solo `SKILL.md` no basta. Reinicia o recarga el catálogo del agente y verifica que aparezca. La instalación no instala dependencias, hooks, conectores ni autoriza servicios externos.

Las copias no se actualizan solas. Para editar desde una única fuente se puede usar un symlink al checkout estable, después de comparar y preservar la instalación anterior. Nunca apuntarlo a un worktree temporal ni reemplazar un destino existente automáticamente.

## Verificar el repositorio

Requiere Python 3.9 o posterior.

```sh
python3 scripts/validate_skills.py
git diff --check
```

La validación comprueba estructura, recursos enlazados, sintaxis Python y ausencia de rutas personales. No ejecuta los flujos, APIs de pago ni un render de video. `implement-swarm` conserva requisitos propios de Claude; no se presenta como compatible con Codex sin adaptación.
