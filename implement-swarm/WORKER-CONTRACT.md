# Contrato de worker y de verificador

Dos roles, siempre separados. El que implementa nunca verifica su propio trabajo — es la Ley de Hierro de esta skill y la razón por la que el paralelismo no degrada la calidad.

## Bootstrap del worktree — primero, o nada funciona

Un worktree nuevo recibe **solo archivos trackeados**. Todo lo que está en `.gitignore` no existe ahí: `.env`, `node_modules`, credenciales locales, caches de build. Un worker que arranca sin eso no puede correr `verify_cmd`, devuelve `FAIL` o `UNVERIFIED`, y la ola entera se quema sin producir un solo `PASS`.

**El capataz calcula la lista antes de despachar** y la pasa en el prompt. El worker la ejecuta como paso 0, antes de leer una sola línea de código:

```bash
# 1. Archivos ignorados pero requeridos — copiados desde el workspace padre
#    El capataz enumera con: git status --porcelain --ignored, filtrado a config/secretos
cp "$PARENT/apps/api/.env" apps/api/.env

# 2. Dependencias — enlazadas, no reinstaladas
#    Un npm ci por worker cuesta ~1 min y cientos de MB. El enlace es instantáneo.
for d in $(cd "$PARENT" && find . -maxdepth 3 -name node_modules -maxdepth 3 -type d); do
  mkdir -p "$(dirname "$d")" && ln -sfn "$PARENT/${d#./}" "$d"
done

# 3. Verificar que el bootstrap sirvió, antes de tocar código
<typecheck_cmd>
```

**Si el paso 3 falla, el worker para y reporta `[bootstrap-failed]`.** No implementa a ciegas sobre un entorno roto — sería trabajo perdido que además contamina el veredicto.

**Excepción al enlace:** un ticket que modifica `package.json` no puede compartir `node_modules` con sus hermanos. Ese ticket hace instalación real y, si toca dependencias compartidas, entra a la ola de fundación en vez de a una ola paralela.

## Worker de implementación

Un ticket. Un worktree. Contexto fresco.

**Qué recibe** (y nada más — cada línea extra le come ventana):

- El cuerpo del ticket: qué construir y criterios de aceptación.
- El `prd` como puntero, para que pueda abrirlo si necesita el destino.
- La sección **Hechos descubiertos** del handoff. Esto es lo que más rinde: le ahorra re-descubrir el seam real, el comando de test que funciona, el gotcha de las migraciones.
- La sección **Enfoques que fallaron**, para que no repita el error.
- `verify_cmd` y `typecheck_cmd`.

**Qué se le exige:**

- TDD en los seams ya acordados en el spec, vía `/tdd`. **No inventa seams nuevos** — si el seam acordado resulta equivocado, para y lo reporta como hallazgo; no lo cambia por su cuenta.
- Slice vertical: el ticket cruza todas las capas hasta ser demostrable solo. No entrega una capa aislada.
- Completitud sobre atajo. Cuando la versión completa cuesta minutos más que la parcial, hace la completa. Lo que no cabe en el ticket lo reporta como fuera de scope, no lo deja a medias.
- **Durante el ciclo TDD corre solo el archivo de test relevante.** La suite completa y el analyze van una vez al cerrar, no en cada vuelta del loop. En repos con suites lentas (Flutter, e2e, monorepos grandes) esto es la diferencia entre minutos y horas: correr todo en cada iteración es el gasto de reloj más grande y más evitable de la sesión.
- Commits atómicos, cada uno independientemente entendible y revertible.

**Qué devuelve** (estructurado, no prosa libre):

```
ticket, status: IMPLEMENTED | PARTIAL | BLOCKED | OUT_OF_SCOPE,
criteria_addressed: [{ criterion, wired: bool, where }],
files_touched[], commits[],
evidence: { command, result, files_and_lines[] },
deviations[]     // en qué se apartó del ticket y por qué
findings[]       // seams equivocados, supuestos del plan que no se sostuvieron
```

**`IMPLEMENTED` significa el ticket completo, no el ticket avanzado.** Cada criterio de
aceptación va en `criteria_addressed` con `wired: true` y el lugar donde quedó conectado.
Un criterio implementado pero **nunca llamado desde el código de producción** es
`wired: false` — existe la función y no dispara nunca. Si algún criterio queda en
`wired: false`, el status es `PARTIAL`, no `IMPLEMENTED`.

Esa distinción es la que evita el fallo más caro del pipeline: un `IMPLEMENTED` al 70%
dispara la auditoría sobre trabajo incompleto, la auditoría reporta fallas que en realidad
son "todavía no lo hice", y el round de fixes se gasta en trabajo que nunca se empezó.
`PARTIAL` vuelve al frontier con lo que falta; no entra a auditoría.

**Prohibido:** tocar archivos fuera del alcance de su ticket, mergear a la rama base, cerrar el ticket en el tracker, o resolver una decisión de arquitectura. Lo último se reporta y para.

## Worker de verificación

Contexto fresco, **sin haber visto el trabajo del implementador**. Recibe el ticket y el diff, no el razonamiento del que lo escribió. Esa independencia es el punto.

**Su pregunta única:** ¿los criterios de aceptación de este ticket se cumplen, comprobado ejecutando, no leyendo?

**Qué se le exige:**

- Ejecutar. Corre `verify_cmd`, y donde haya una superficie que manejar (una pantalla, un endpoint, un CLI) la ejerce de verdad vía `/verify`. Leer el código no es verificar.
- **Citar o degradar.** Cada afirmación va con su prueba: `archivo:línea` para una garantía de código, nombre de test más resultado para cobertura, salida de comando para comportamiento. Si no puede citar la línea que motiva el veredicto, el veredicto es `UNVERIFIED`, no `PASS`.
- Nunca escribir "debería funcionar", "probablemente cubierto" ni "parece bien". Cita evidencia o marca desconocido.
- Nunca culpar al estado previo sin pruebas. "Ya estaba roto" sin recibos es una afirmación perezosa.

**Qué devuelve:**

```
ticket, verdict: PASS | FAIL | UNVERIFIED,
criteria: [{ criterion, met: bool, evidence }],
evidence: { command, output_excerpt },
blockers[]
```

Un `PASS` con algún criterio sin evidencia se convierte automáticamente en `UNVERIFIED` al llegar al capataz.

## Muestreo de control

Al menos un `PASS` por ola se re-verifica. Lo elige el capataz, no el verificador, y lo ejecuta un tercer agente que tampoco vio el trabajo anterior.

Existe porque el fallo más caro del paralelismo no es un worker que implementa mal — es un verificador que aprueba de goma, replicado N veces. Un `PASS` desmentido por el muestreo invalida la ola completa: todos sus veredictos vuelven a verificación.

## Degradación

Nunca silenciosa. Cada uno de estos entra al reporte con su tag:

| Tag | Situación |
|---|---|
| `[worker-died]` | El worker murió o devolvió vacío. El ticket vuelve al frontier, no se pierde. |
| `[tests-unavailable]` | `verify_cmd` no corrió. Ningún ticket de la ola puede ser `DONE`. |
| `[unverified]` | Veredicto sin evidencia citable. |
| `[sample-failed]` | El muestreo desmintió un `PASS`. Ola completa a re-verificar. |
| `[out-of-scope]` | El worker encontró trabajo real más allá del ticket. Va al gate final, no se implementa. |
| `[no-tracker]` | El repo no tiene issue tracker. Tickets derivados del plan, aristas de bloqueo inferidas, sin protocolo de claim — **sesiones concurrentes no son seguras**. |
| `[bootstrap-failed]` | El worktree quedó sin `.env` o sin dependencias y el typecheck no pasó. El worker paró antes de implementar. Se arregla la lista de bootstrap, no se reintenta a ciegas. |

Un tag no es un fallo de la sesión — es información. Lo que sí es fallo es esconderlo.
