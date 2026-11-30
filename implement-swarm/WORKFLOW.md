# Script del workflow

Una ola es una invocación del tool `Workflow`. La skill declara ese uso explícitamente, lo que satisface el opt-in que el tool exige.

## Por qué `Workflow` y no llamadas sueltas a `Agent`

- `pipeline()` sin barrera: el ticket A se verifica mientras el B todavía implementa. Con `parallel()` entre etapas, los workers rápidos esperan al más lento sin razón.
- `isolation: 'worktree'`: worktree por worker, creado y limpiado solo. Sin esto, N workers escribiendo archivos se pisan.
- Control de flujo determinista: el capataz no puede "olvidarse" de verificar.
- `resumeFromRunId`: una ola caída se reanuda desde el último worker completado en vez de repetirse entera.

## Dos presupuestos distintos — no confundirlos

`budget` dentro del script mide **tokens de salida gastados** contra el objetivo que el usuario haya fijado en el turno. Es un techo de gasto.

La **ventana de contexto del capataz** es otra cosa, y es la que dispara el handoff en la Fase 4. Ningún campo del script la reporta: la juzga el capataz desde el bucle principal. Son controles independientes y ambos deben respetarse.

## Plantilla

```javascript
export const meta = {
  name: 'implement-swarm-wave',
  description: 'Implementa y verifica de forma independiente una ola de tickets del frontier',
  phases: [
    { title: 'Implement', detail: 'un worker por ticket, worktree aislado' },
    { title: 'Audit', detail: 'criterios + standards/spec, concurrentes' },
    { title: 'Fix', detail: 'un round consolidado por ticket' },
  ],
}

const IMPL = {
  type: 'object',
  required: ['ticket', 'status'],
  properties: {
    ticket: { type: 'string' },
    // IMPLEMENTED = ticket completo. Cualquier criterio con wired:false → PARTIAL.
    status: { enum: ['IMPLEMENTED', 'PARTIAL', 'BLOCKED', 'OUT_OF_SCOPE'] },
    criteria_addressed: {
      type: 'array',
      items: {
        type: 'object',
        required: ['criterion', 'wired'],
        properties: {
          criterion: { type: 'string' },
          wired: { type: 'boolean' },   // false = existe pero nunca se llama
          where: { type: 'string' },
        },
      },
    },
    files_touched: { type: 'array', items: { type: 'string' } },
    commits: { type: 'array', items: { type: 'string' } },
    deviations: { type: 'array', items: { type: 'string' } },
    findings: { type: 'array', items: { type: 'string' } },
  },
}

const VERDICT = {
  type: 'object',
  required: ['ticket', 'verdict', 'criteria'],
  properties: {
    ticket: { type: 'string' },
    verdict: { enum: ['PASS', 'FAIL', 'UNVERIFIED'] },
    criteria: {
      type: 'array',
      items: {
        type: 'object',
        required: ['criterion', 'met', 'evidence'],
        properties: {
          criterion: { type: 'string' },
          met: { type: 'boolean' },
          evidence: { type: 'string' },
        },
      },
    },
    blockers: { type: 'array', items: { type: 'string' } },
  },
}

// Ruteo de modelo por ticket. `t.complexity` lo asigna el subagente de aptitud en la
// Fase 0, con evidencia; si falta, se asume 'medium'. Haiku no implementa ni audita:
// un PASS barato y falso cuesta más que el token que ahorra.
const ROUTE = {
  low:    { impl: { model: 'sonnet', effort: 'low' },    review: { model: 'sonnet', effort: 'low' } },
  medium: { impl: { model: 'sonnet', effort: 'medium' }, review: { model: 'sonnet', effort: 'medium' } },
  high:   { impl: { model: 'opus',   effort: 'high' },   review: { model: 'opus',   effort: 'high' } },
}
const route = t => ROUTE[t.complexity] || ROUTE.medium
const VERIFY = { model: 'sonnet', effort: 'medium' }   // corre comandos y cita evidencia: no necesita más
// Escalada: un worker que queda PARTIAL o muere se reintenta UNA vez en el tier de arriba.
// BLOCKED no escala — es una decisión que falta, y un modelo más caro no la toma por vos.
const ESCALATE = r => r.model === 'opus' ? { model: 'opus', effort: 'max' } : { model: 'opus', effort: 'high' }

// args = { tickets: [{id, body, criteria, complexity}], facts, failed, verify_cmd, typecheck_cmd, prd }
const { tickets, facts, failed, verify_cmd, typecheck_cmd, prd } = args

const results = await pipeline(
  tickets,

  // Etapa 1 — implementar en worktree aislado, con una escalada de modelo como máximo
  async t => {
    const prompt = [
      `Implementa el ticket ${t.id}. Trabajás solo en este ticket.`,
      `## Qué construir\n${t.body}`,
      `## Criterios de aceptación\n${t.criteria}`,
      `## Destino (abrilo solo si lo necesitás)\n${prd}`,
      `## Hechos descubiertos en sesiones previas\n${facts}`,
      `## Enfoques ya intentados y descartados\n${failed}`,
      `## Comandos\nverify: ${verify_cmd}\ntypecheck: ${typecheck_cmd}`,
      `Usá /tdd en los seams ya acordados en el spec. No inventes seams nuevos:`,
      `si el seam acordado está mal, pará y reportalo en findings.`,
      `Slice vertical: cruzá todas las capas hasta que sea demostrable solo.`,
      `Cuando la versión completa cueste minutos más que la parcial, hacé la completa.`,
      `Lo que no quepa en el ticket va a findings como fuera de scope, no a medias.`,
      `Prohibido: tocar archivos ajenos al ticket, mergear, cerrar el ticket,`,
      `o resolver una decisión de arquitectura por tu cuenta.`,
    ].join('\n\n')
    const opts = { phase: 'Implement', schema: IMPL, isolation: 'worktree' }
    const first = route(t).impl
    const impl = await agent(prompt, { ...opts, ...first, label: `impl:${t.id}:${first.model}` })
    if (impl && impl.status !== 'PARTIAL') return impl
    const next = ESCALATE(first)
    log(`${t.id}: ${impl ? 'PARTIAL' : 'murió'} en ${first.model} → reintento en ${next.model}/${next.effort}`)
    return agent(
      [prompt, `## Intento previo en ${first.model} (quedó ${impl ? 'PARTIAL' : 'sin respuesta'})`,
       ...(impl?.findings || []).map(f => `- ${f}`)].join('\n\n'),
      { ...opts, ...next, label: `impl:${t.id}:${next.model}` }
    )
  },

  // Etapa 2 — doble auditoría CONCURRENTE: criterios + standards/spec.
  // Son read-only sobre el mismo diff. Correrlas en serie duplica el reloj sin
  // ganar nada; una barrera acá es el error que más cuesta en toda la skill.
  (impl, t) => {
    // Un verify por worker, sobre el ticket COMPLETO. Nada parcial entra a auditoría:
    // auditar trabajo a medias produce fallas fantasma y quema un round de fixes.
    const unwired = (impl?.criteria_addressed || []).filter(c => !c.wired)
    if (!impl || impl.status !== 'IMPLEMENTED' || unwired.length) {
      return {
        ticket: t.id, verdict: 'UNVERIFIED',
        blockers: [`status=${impl?.status || 'null'}`,
                   ...unwired.map(c => `sin cablear: ${c.criterion}`)],
      }
    }
    const files = (impl.files_touched || []).join('\n')
    return parallel([
      () => agent(
        [
          `Verificá el ticket ${t.id}. No escribiste este código y no vas a ver el`,
          `razonamiento de quien lo escribió. Juzgá el resultado, no la intención.`,
          `## Criterios de aceptación\n${t.criteria}`,
          `## Archivos tocados\n${files}`,
          `Corré ${verify_cmd}. Donde haya una superficie que ejercer (pantalla,`,
          `endpoint, CLI), ejercela de verdad con /verify. Leer el código no es verificar.`,
          `Cada criterio va con su evidencia: archivo:línea, nombre de test más`,
          `resultado, o salida de comando.`,
          `Si no podés citar la línea que motiva el veredicto, el veredicto es`,
          `UNVERIFIED, no PASS. Prohibido "debería funcionar" y "parece bien".`,
          `No culpes al estado previo sin recibos.`,
        ].join('\n\n'),
        { label: `verify:${t.id}`, phase: 'Audit', schema: VERDICT, ...VERIFY }
      ),
      () => agent(
        [
          `Revisá el diff del ticket ${t.id} en dos ejes con /code-review:`,
          `standards del repo, y fidelidad al spec.`,
          `## Archivos tocados\n${files}`,
          `Buscá lo que los tests estructuralmente no pueden ver: fugas de recursos,`,
          `providers sin liberar, eventos que se disparan dos veces, código muerto,`,
          `valores hardcodeados donde el repo usa tokens.`,
          `Cada hallazgo con archivo:línea. Sin cita, no es hallazgo.`,
        ].join('\n\n'),
        { label: `review:${t.id}`, phase: 'Audit', schema: VERDICT, ...route(t).review }
      ),
    ]).then(([v, r]) => ({ ticket: t.id, impl, verify: v, review: r }))
  },

  // Etapa 3 — fix round DENTRO del pipeline. Un solo worker cierra los hallazgos
  // de ambas auditorías juntos. Si esto sale del pipeline, el capataz vuelve a
  // ser el cuello de botella y el ticket paga otro arranque de agente.
  (a, t) => {
    const defects = [...(a.verify?.blockers || []), ...(a.review?.blockers || [])]
    const failed = a.verify?.criteria?.filter(c => !c.met) || []
    if (!defects.length && !failed.length) return { ...a, fixed: false }
    return agent(
      [
        `Cerrá TODOS estos defectos del ticket ${t.id} en un solo round.`,
        `## De la verificación de criterios\n${failed.map(c => `- ${c.criterion}`).join('\n')}`,
        `## De la review de standards/spec\n${defects.map(d => `- ${d}`).join('\n')}`,
        `Agregá los tests que cubran cada defecto cerrado.`,
        `No debilites ninguna aserción existente para hacer pasar la suite.`,
      ].join('\n\n'),
      { label: `fix:${t.id}`, phase: 'Fix', schema: IMPL, isolation: 'worktree', ...route(t).impl }
    ).then(f => ({ ...a, fixed: true, fix: f }))
  },

  // Etapa 4 — re-verificar solo si hubo fixes.
  (a, t) => {
    if (!a.fixed) return a.verify
    return agent(
      [
        `Re-verificá el ticket ${t.id} después del round de fixes.`,
        `## Criterios de aceptación\n${t.criteria}`,
        `Confirmá dos cosas: que cada defecto quedó cerrado, y que ninguna`,
        `aserción previa se debilitó para lograrlo. Corré ${verify_cmd}.`,
        `Misma regla: sin cita, UNVERIFIED.`,
      ].join('\n\n'),
      { label: `reverify:${t.id}`, phase: 'Audit', schema: VERDICT, ...VERIFY }
    )
  }
)

// Degradación explícita: PASS sin evidencia en todo criterio no es PASS.
const graded = results.map((r, i) => {
  if (!r) return { ticket: tickets[i].id, verdict: 'UNVERIFIED', tag: '[worker-died]' }
  const complete = r.criteria?.length && r.criteria.every(c => c.evidence?.trim())
  if (r.verdict === 'PASS' && !complete) return { ...r, verdict: 'UNVERIFIED', tag: '[unverified]' }
  return r
})

return { graded, passed: graded.filter(r => r.verdict === 'PASS').map(r => r.ticket) }
```

## Ruteo de modelo

El capataz corre en el modelo de la sesión y solo decide; el trabajo se paga en el tier que el ticket necesita.

| Etapa | low | medium | high |
|---|---|---|---|
| Implementar | sonnet / low | sonnet / medium | opus / high |
| Verificar criterios | sonnet / medium | sonnet / medium | sonnet / medium |
| Review standards/spec | sonnet / low | sonnet / medium | opus / high |
| Fix | igual que implementar | | |
| Re-verificar | sonnet / medium | | |

**Escalada:** `PARTIAL` o worker muerto → un reintento en opus (opus/max si ya estaba en opus). `BLOCKED` no escala. El `log()` de cada escalada queda visible en `/workflows`; si una ola escala más de la mitad de sus tickets, la clasificación de la Fase 0 está mal calibrada y lo digo en el reporte.

**Verificación del ruteo:** el label de cada worker lleva el modelo (`impl:T-12:sonnet`). Si el uso de la cuenta no refleja ese modelo, el runtime está ignorando `model` — paro y lo reporto en vez de seguir pagando opus por todo.

## Muestreo de control

Va **fuera** del script, en el bucle del capataz, y por diseño: el que elige la muestra no puede ser el mismo proceso que produjo los veredictos.

`Math.random()` no existe dentro de un script de workflow — rompería el resume. La muestra se elige de forma determinista pero no predecible por el verificador: índice `numero_de_ola % cantidad_de_PASS`. Rota entre olas y no la controla nadie del pipeline.

## Observabilidad

`Workflow` corre en background y aparece como **una sola tarea**, no como N subagentes visibles. El progreso vivo se ve con `/workflows`; los retornos de cada agente quedan en `journal.jsonl` dentro del directorio de transcript del run.

Eso obliga al capataz a narrar lo que el usuario no puede ver: cuántos workers salieron, qué ticket lleva cada uno, y dónde mirar. Un fan-out invisible es indistinguible de un cuelgue, y el usuario no debería tener que preguntar si sigue vivo.

Cuando la visibilidad importa más que el determinismo — pocas tareas, el usuario quiere leer cada output — `Agent` × N en un solo mensaje aparece como N agentes observables y sigue soportando `isolation: 'worktree'`. Se pierde el control de flujo determinista y el resume. Es un tradeoff legítimo, no un downgrade.

## Notas de ejecución

**Ola de fundación:** un solo `agent()` con `isolation: 'worktree'` y `model: 'opus', effort: 'high'`, sin `pipeline` — un error de schema se multiplica por cada ola siguiente. Schema, tipos compartidos y migraciones entran acá. Las olas paralelas arrancan después de mergearla.

**Tope de concurrencia:** el runtime limita a `min(16, núcleos - 2)` workers simultáneos. Podés pasar más tickets: encolan y corren al liberarse un slot.

**Un ticket que lanza excepción** cae a `null` y se salta sus etapas restantes. De ahí el `[worker-died]` y el retorno al frontier — nunca se pierde en silencio.

**Reanudar:** `Workflow({ scriptPath, resumeFromRunId })`. Con script y args idénticos, todo lo completado vuelve de caché y solo corre lo que falta.
