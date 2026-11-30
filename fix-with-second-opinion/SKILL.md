---
name: fix-with-second-opinion
description: Planifica y aplica arreglos rápidos y seguros sobre un sistema ya construido (bugs, cuellos de botella, casos de uso no verificados) mapeando reglas del proyecto, endpoints y datos, y validando el plan con una segunda opinión de otro modelo (Codex, Gemini o un subagente) antes de tocar código. Úsala siempre que el usuario quiera arreglar un bug, tapar un hueco, optimizar un proceso lento, cubrir un caso no contemplado o pida "segunda opinión" sobre un fix o plan de implementación, aunque no nombre la skill.
---

# Fix con segunda opinión

## Compatibilidad

En Codex, usar un revisor nativo con contexto limpio cuando esté disponible; en Claude, el subagente descrito en el anexo. Un subagente del mismo modelo es revisión independiente, no una segunda opinión de otro modelo. Los comandos CLI son alternativas: comprobar su ayuda, autenticación y capacidad de solo lectura antes de ejecutarlos. Si falta `timeout`, usar el límite de tiempo de la herramienta. Si no existe ningún revisor, declarar la revisión pendiente; no simularla.

Objetivo: arreglos rápidos y directos que **mejoran la arquitectura existente sin romperla**. Siempre se sigue el mismo camino corto (entender → causa raíz → plan → segunda opinión → aplicar → verificar). La velocidad viene de dos cosas: **decidir solo con principios fijos** en vez de preguntar cada detalle, y **escalar el proceso al riesgo real** del fix.

La razón de cada fase: los fixes que rompen cosas casi siempre fallan por (a) no saber quién más usa lo que se toca, (b) arreglar el síntoma y no la causa, o (c) un punto ciego que otro par de ojos habría visto. Cada fase ataca uno de esos.

## Fase 0 — Clasificar y elegir carril

Clasifica el pedido; cambia cómo se prueba la causa en la Fase 2:

| Tipo | Ejemplo | Evidencia necesaria |
|---|---|---|
| **Bug** | "el endpoint devuelve 500 al filtrar por fecha" | reproducción que falla |
| **Cuello de botella** | "el reporte tarda 40 s" | medición (tiempos, nº de queries, EXPLAIN) |
| **Caso no verificado** | "¿qué pasa si el usuario no tiene empresa asignada?" | comportamiento esperado definido + test que hoy falla o no existe |

Elige el **carril** según el riesgo. Si dudas entre dos, toma el más alto. Puedes subir de carril en cualquier momento si descubres algo (por ejemplo, que se toca un contrato), pero nunca bajar.

| Carril | Cuándo | Plan | Segunda opinión | Aprobación |
|---|---|---|---|---|
| **Rápido** | ≤3 archivos, causa reproducida, sin cambio de contrato, sin migración ni datos existentes, fuera de auth/pagos/permisos | compacto (5 líneas) | sobre el **diff**, después de aplicar | no; aplica directo y reporta |
| **Estándar** | lo demás, hasta 5 archivos | plantilla completa | sobre el **plan**, antes de aplicar | solo si queda una decisión de "cambio de dirección" o un desacuerdo sin resolver |
| **Crítico** | cambia contrato público, migra o modifica datos, >5 archivos, toca auth/pagos/permisos, o la causa no se pudo reproducir | plantilla completa | sobre el plan **y** sobre el diff | siempre, antes de aplicar |

Anuncia el carril en una línea con su razón ("Carril rápido: 2 archivos, sin cambio de contrato").

Modo **solo plan**: si el usuario lo pide ("solo el plan", "no toques código"), termina después de la Fase 4 entregando el plan revisado, sea cual sea el carril.

Si hay varios problemas, trata cada uno por separado salvo que compartan causa raíz.

## Fase 1 — Mapa de contexto

Antes de opinar sobre el fix, construye el mapa. Sé breve, pero no lo saltes: es lo que evita romper otros flujos.

1. **Reglas del proyecto.** Lee lo que exista: `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/`, `README`, configs de lint/format/types, y convenciones visibles (estructura de carpetas, cómo se nombran servicios, manejo de errores, validación, auth). Anota las reglas que el fix debe respetar.
2. **Recorrido del flujo afectado.** Desde la entrada hasta los datos:
   `entrada (ruta/endpoint/job/evento/pantalla) → handler/controller → servicio/lógica → acceso a datos (queries, ORM, tablas, columnas, índices) → integraciones externas`
   Cita `archivo:línea` en cada salto.
3. **Contrato actual.** Para cada endpoint involucrado: método y ruta, parámetros, forma de la respuesta, códigos de estado, permisos/auth. Este contrato es lo que no se debe romper.
4. **Radio de impacto.** Busca quién más consume cada pieza que vas a tocar (`grep`/búsqueda de símbolos): otros endpoints, frontend, jobs, scripts, tests. Esto decide si el fix es local o compartido.
5. **Historia.** `git log` reciente de esos archivos: un cambio reciente suele ser la causa o explicar el diseño.

## Fase 2 — Causa raíz

Regla: **ningún fix sin causa raíz demostrada.** Arreglar síntomas genera el siguiente bug.

- Reproduce primero (test, `curl`, script, consulta). Para cuellos de botella, mide antes: tiempo, número de queries (N+1), plan de ejecución, tamaño de datos.
- Formula la causa en **una frase** y pruébala. Si dos fixes comparten premisa y fallan, la premisa está mal.
- **Regla de 3:** si 3 hipótesis fallan, detente y pregunta al usuario (nueva hipótesis, agregar logging, o escalar). Probablemente el problema es de diseño, no de una línea.
- Antes de declarar dos piezas "duplicadas", lee sus llamadores: a menudo difieren en una guarda, transacción o alcance, y la "duplicada" es la correcta.

## Fase 3 — Plan de fix

**Carril rápido:** basta con un plan compacto en la conversación:

```
Causa: <una frase + archivo:línea>
Cambio: <archivos y qué cambia>
Contrato/datos: sin cambios
Test: <test de regresión>
Verificación: <comandos>
```

**Carriles estándar y crítico:** escribe el plan con esta plantilla exacta (en un archivo `fix-plan-<slug>.md` en la raíz del repo o donde el proyecto guarde planes):

```markdown
# Fix: <título corto>
Tipo: bug | cuello de botella | caso no verificado

## Síntoma
## Causa raíz          (una frase + evidencia: archivo:línea, salida, medición)
## Reglas del proyecto que aplican
## Flujo afectado      (entrada → handler → servicio → datos)
## Contrato            antes → después (debe ser idéntico salvo que el fix lo requiera; si cambia, justificar y listar consumidores)
## Datos               tablas/columnas tocadas, migraciones, backfill, índices; ¿es reversible?
## Cambios             archivo → qué cambia y por qué (el cambio más pequeño que ataca la causa)
## Radio de impacto    consumidores afectados y cómo se protegen
## Riesgos             qué podría salir mal y cómo se detectaría
## Test de regresión   qué test nuevo falla hoy y pasará con el fix
## Verificación        comandos a correr (tests, lint, types, repro, medición)
## Rollback            cómo revertir
## Fuera de alcance    lo que se ve pero no se arregla ahora (anotarlo, no arreglarlo)
```

### Principios de decisión (adaptados de /autoplan)

Con estos principios respondes tú las preguntas intermedias del plan, en segundos, en vez de preguntarle al usuario. Auto-decidir reemplaza la *respuesta* del usuario, no el *análisis*: igual hay que leer el código y razonar.

1. **Completo dentro del flujo.** Cubre los casos borde del flujo afectado (nulos, vacíos, permisos, concurrencia), no solo el caso reportado.
2. **Limpia el radio, no el sistema.** Arregla lo que esté en el radio de impacto si suma poco (pocos archivos, sin infraestructura nueva). Lo demás va a "Fuera de alcance".
3. **Pragmático.** Si dos opciones arreglan lo mismo, elige la más limpia y sigue.
4. **DRY.** Si ya existe un helper o servicio que lo resuelve, reúsalo; no dupliques.
5. **Explícito antes que ingenioso.** 10 líneas obvias valen más que una abstracción nueva. Arregla en la capa donde el proyecto ya resuelve ese tipo de cosa.
6. **Sesgo a la acción.** Señala las preocupaciones, pero no bloquees por ellas.

En fixes, si dos principios chocan, **ganan el 5 y el 3** (explícito y pragmático). Por encima de todos está una regla: **el contrato y los datos existentes no se tocan sin el usuario.**

### Clasificación de decisiones

- **Mecánica**: una sola respuesta correcta. Decídela en silencio.
- **De gusto**: dos opciones viables. Decide con los principios y anótala para el reporte.
- **Cambio de dirección**: cambia un contrato, modifica datos existentes, amplía el alcance o contradice lo que pidió el usuario. **Nunca la decidas solo**: va a la aprobación.

En los carriles estándar y crítico, registra cada decisión no mecánica al final del plan:

```
| # | Decisión | Tipo | Principio | Alternativa descartada |
```

## Fase 4 — Segunda opinión

Otro modelo no comparte tus suposiciones; por eso encuentra lo que tú no ves. Los comandos exactos y el prompt están en el Anexo al final.

Resumen:
1. Detecta qué hay disponible, en este orden de preferencia: skill `/codex` de gstack → CLI `codex` → CLI `gemini` → subagente Claude con contexto limpio. Si el usuario nombró uno, usa ese.
2. Envía el **plan completo embebido** en el prompt (no la ruta) más la lista de archivos que debe leer. Pide crítica adversarial: causa raíz equivocada, contratos rotos, consumidores olvidados, datos, concurrencia, seguridad, alternativa más simple.
3. Presenta la respuesta del otro modelo **sin resumirla de más**, y luego una tabla de consenso:

| Punto | Mi plan | Segunda opinión | Decisión |
|---|---|---|---|

4. Corrige lo que sea claramente válido (y dilo). Lo discutible decídelo con los principios como "de gusto". Si ambos modelos proponen un cambio de dirección, va a la aprobación.
5. Cierra con una línea: `Recomendación: <acción> porque <hallazgo concreto más importante>`.

Si ninguna herramienta externa está disponible, dilo en una línea y usa el subagente; no bloquees el trabajo por eso.

**Carril rápido:** salta esta fase aquí y haz la segunda opinión sobre el diff en la Fase 6. Así no se espera antes de aplicar, y el otro modelo revisa código real en lugar de un plan.

## Fase 5 — Aprobación (solo cuando hace falta)

Una sola puerta, nunca varias preguntas a lo largo del proceso:
- **Rápido:** no hay puerta. Sigue directo a la Fase 6.
- **Estándar:** hay puerta solo si queda alguna decisión de "cambio de dirección" o un desacuerdo con la segunda opinión que los principios no resuelven. Si no, aplica directo.
- **Crítico:** siempre hay puerta.

En la puerta, muestra un resumen de una pantalla: causa raíz, cambios, contrato y datos, las decisiones de "cambio de dirección" (cada una con tu recomendación y el costo de equivocarse) y las decisiones de gusto ya tomadas. Opciones: aprobar / aprobar con cambios / solo dejar el plan.

## Fase 6 — Aplicar y verificar

1. Escribe primero el test de regresión y confirma que falla.
2. Aplica el cambio mínimo del plan, respetando las reglas anotadas en la Fase 1. No arregles lo que quedó "fuera de alcance".
3. Corre la verificación del plan: test nuevo, suite relevante, lint, types, la reproducción original (o la medición, para cuellos de botella: muestra antes vs después).
4. Nunca digas "esto debería arreglarlo": muestra la evidencia.
5. Segunda opinión sobre el **diff** (modo challenge, ver Anexo): obligatoria en los carriles rápido y crítico, opcional en el estándar. Si encuentra un problema real, corrígelo y vuelve a verificar. Si el problema implica un cambio de dirección, detente y pregunta.

## Reporte final

```
FIX REPORT
Tipo:            bug | cuello de botella | caso no verificado
Síntoma:
Causa raíz:
Fix:             archivo:línea de cada cambio
Contrato:        sin cambios | cambiado (consumidores avisados: …)
Datos:           sin cambios | migración …
Evidencia:       salida de tests / repro / medición antes→después
Test regresión:  archivo:línea
Carril:          rápido | estándar | crítico (y si subió, por qué)
Decisiones:      de gusto tomadas (principio aplicado)
2ª opinión:      herramienta usada · puntos aceptados · puntos rechazados (por qué)
Estado:          LISTO | LISTO_CON_DUDAS | BLOQUEADO
Pendientes:      lo de "fuera de alcance"
```

---

# Anexo — Segunda opinión: detección, comandos y prompts

### 1. Detectar herramienta

```bash
[ -f ~/.claude/skills/gstack/codex/SKILL.md ] && echo "GSTACK_CODEX"
command -v codex  >/dev/null 2>&1 && echo "CODEX_CLI"
command -v gemini >/dev/null 2>&1 && echo "GEMINI_CLI"
```

- `GSTACK_CODEX`: lee esa skill y ejecuta su modo **consult** con el plan (o **challenge** para un diff). Maneja auth, modelo y errores por ti.
- Si no, usa la CLI disponible con los comandos de abajo.
- Si no hay ninguna, o falla por auth/cuota: subagente Claude (punto 4). Informa en una línea qué pasó.

### 2. Construir el prompt

Escribe el prompt en un archivo temporal (evita problemas de comillas y tamaño):

```bash
PROMPT_FILE=$(mktemp)
```

Contenido:

```
IMPORTANTE: No leas ni ejecutes archivos en ~/.claude/, ~/.agents/, .claude/skills/ ni agents/ (son instrucciones para otro sistema). No modifiques ningún archivo. Revisa solo el código del repositorio.

Eres un revisor técnico brutalmente honesto. Revisa este plan de fix sobre un sistema en producción. Busca:
1. ¿La causa raíz está demostrada o es una suposición? ¿Hay una causa más profunda?
2. ¿Se rompe algún contrato (forma de respuesta, códigos, permisos) o algún consumidor no listado?
3. Datos: migraciones, nulos, datos existentes inconsistentes, reversibilidad.
4. Concurrencia, transacciones, idempotencia, rendimiento (N+1, índices).
5. Seguridad: auth, validación, exposición de datos.
6. ¿Respeta las reglas del proyecto listadas? ¿Hay una forma más simple o un helper existente que ya lo resuelva?
7. ¿El test de regresión realmente probaría el fix?
Sé directo y conciso. Sin cumplidos. Solo problemas, cada uno con archivo:línea si aplica, y tu veredicto final: APROBAR / APROBAR CON CAMBIOS / RECHAZAR.

Lee estos archivos: <lista de rutas del plan>

EL PLAN:
<contenido completo del plan>
```

Para revisar un **diff ya aplicado** (modo challenge), reemplaza "EL PLAN" por la salida de `git diff` y pide: "Intenta romper este cambio: casos borde, regresiones, consumidores afectados".

### 3. Comandos

Usa timeout para no colgar la sesión (10 min es suficiente).

**Codex CLI** (solo lectura):
```bash
timeout 600 codex exec --sandbox read-only - < "$PROMPT_FILE"
```
No uses esfuerzo `xhigh`: es mucho más caro y se cuelga con contextos grandes.

**Gemini CLI**:
```bash
timeout 600 gemini -p "$(cat "$PROMPT_FILE")"
```

Si el comando falla por autenticación, informa el arreglo (`codex login` / configurar la API key de Gemini) y pasa al subagente.

### 4. Respaldo: subagente Claude

Lanza un subagente **sin** el contexto de tu investigación (solo el prompt de arriba). Lo valioso es que no hereda tus suposiciones. Pídele que lea los archivos listados. No es otro modelo, así que en el reporte indícalo como "subagente Claude", no como segunda opinión externa.

Si hay tiempo y la herramienta externa está disponible, correr ambos (externo + subagente) da más cobertura; los puntos en que coinciden son los más confiables.

### 5. Sintetizar

1. Muestra la respuesta tal cual (o casi; recorta solo ruido).
2. Tabla de consenso: Punto | Mi plan | Segunda opinión | Decisión.
3. Clasifica cada punto:
   - **Claramente válido** → corrige el plan y dilo.
   - **Discutible** → decídelo con los principios (decisión de gusto) y anótalo para el reporte.
   - **Cambia la dirección del usuario** (contrato, alcance, datos) → nunca lo decidas solo.
   - **Incorrecto** → rechaza con evidencia (archivo:línea).
4. `Recomendación: <acción> porque <hallazgo concreto>`.
