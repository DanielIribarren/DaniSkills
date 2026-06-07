---
description: Framework de diseño para MVP agents. Úsalo cuando vayas a diseñar o implementar un agente LLM, antes de escribir código, o cuando necesites evaluar si una lógica pertenece al prompt o al código.
name: mvp-agent
---

# MVP Agent Design Skill
## Para: humanos que diseñan agentes + agentes programadores (Claude Code, Codex) que los implementan
---

# CAPA 1 — PARA EL HUMANO QUE DISEÑA
## El framework de análisis antes de escribir una línea de código

### La pregunta que lo decide todo

Antes de escribir cualquier pieza de lógica, hazte esta pregunta:

> **"¿Esta lógica falla si el input es imperfecto, ambiguo o no fue anticipado?"**

- Si **sí falla** → la lógica pertenece al **prompt**, no al código.
- Si **no puede fallar** (es matemática, I/O, formato) → pertenece al **código**.

Eso es todo el framework. Todo lo demás es aplicación de esta regla.

---

### Las dos caras del determinismo

Existe determinismo correcto e incorrecto. Confundirlos es el origen del pipeline disfrazado de agente.

**Determinismo CORRECTO → va en el código**

Son operaciones que no tienen interpretación: escribir un archivo, ejecutar una fórmula, parsear JSON, reintentar si cae la red. El resultado es el mismo sin importar el contexto.

```python
# CORRECTO: el código maneja fallas de infraestructura
for attempt in range(3):
    try:
        raw = llm.call(system=prompt, user=input_json)
        output = json.loads(raw)   # solo verifica que es JSON válido
        break
    except json.JSONDecodeError:
        continue
```

**Determinismo INCORRECTO → mata al agente**

Son decisiones de dominio que el código toma en lugar del LLM: clasificar, routear, validar reglas de negocio, manejar edge cases.

```python
# INCORRECTO: el código decide qué es válido en el dominio
if partida.pct_ci > 0.30:
    raise ValidationError("CI fuera de rango")  # ← decisión de negocio en código

# CORRECTO: el prompt lo maneja
"Si %CI > 30%, usa el valor pero agrega un warning al array warnings[]"
```

---

### Mapa de distribución de responsabilidades

```
┌─────────────────────────────────────────────────────────────┐
│                    SYSTEM PROMPT (.md)                       │
│                                                              │
│  ✓ Reglas de negocio          ✓ Manejo de edge cases         │
│  ✓ Inferencias y defaults     ✓ Validaciones de dominio      │
│  ✓ Decisiones de routing      ✓ Catálogos y referencias      │
│  ✓ Formato del output         ✓ Qué hacer cuando falta data  │
└──────────────────────────┬──────────────────────────────────┘
                           │ JSON
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                 CÓDIGO ORQUESTADOR (~1 archivo)              │
│                                                              │
│  ✓ Cargar el prompt del .md   ✓ Llamar al LLM               │
│  ✓ Parsear JSON del output    ✓ Reintentar si falla la red   │
│  ✓ Escribir archivos          ✓ Persistir en DB/Storage      │
│  ✓ Entregar al usuario                                       │
│                                                              │
│  ✗ NO clasifica               ✗ NO valida reglas de negocio  │
│  ✗ NO routea por dominio      ✗ NO pre-procesa el input      │
│  ✗ NO maneja edge cases       ✗ NO decide qué es válido      │
└──────────────────────────┬──────────────────────────────────┘
                           │ llama a
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    TOOLS (primitivos I/O)                    │
│                                                              │
│  execute_code(code)     read_file(path)                      │
│  write_file(path, data) fetch_url(url)                       │
│  query_db(sql)          deliver_file(path)                   │
│                                                              │
│  Cada tool hace UNA cosa. No toma decisiones.               │
│  No tiene lógica condicional de dominio.                     │
└─────────────────────────────────────────────────────────────┘
```

---

### Los 5 arquetipos de tools válidas en un MVP agent

Una tool propuesta que no cae en uno de estos arquetipos probablemente no debería existir.

| Arquetipo | Qué hace | Ejemplo |
|-----------|----------|---------|
| **I/O** | Lee o escribe del mundo externo | `read_file`, `write_file`, `execute_code`, `fetch_url` |
| **Schema check** | Verifica que el JSON es parseable — nada más | `json.loads(raw)` — no valida valores, solo estructura |
| **Cómputo puro** | Matemática exacta que el LLM no garantiza | Fórmulas Excel con openpyxl, cálculos financieros precisos |
| **Contexto externo** | Trae datos que el LLM no tiene | `query_db(rfx_id)`, `fetch_exchange_rate()` |
| **Entrega** | Persiste y expone el resultado | Subir a Storage, devolver URL, enviar webhook |

**Red flag inmediato:** si una tool propuesta tiene `if/elif/else` con lógica de dominio adentro, no es una tool del arquetipo correcto — es lógica de negocio que se escapó del prompt.

---

### El test de los 3 minutos para evaluar un diseño

Antes de aprobar cualquier arquitectura de agente, verifica:

1. **Test del input roto**: si le mandas al agente un input con campos nulos, unidades faltantes o datos ambiguos — ¿falla el código o el agente lo resuelve? Si falla el código, tienes un pipeline, no un agente.

2. **Test del cambio de regla**: si mañana el IVA cambia de 16% a 18% — ¿tienes que tocar código Python o solo editar el `.md`? Si tocas Python, la regla está en el lugar equivocado.

3. **Test del caso no anticipado**: si llega un tipo de input que no existía cuando escribiste el sistema — ¿el agente lo maneja con gracia o el pipeline explota? Si explota, las tools tienen demasiada responsabilidad.

---

---

# CAPA 2 — PARA EL AGENTE PROGRAMADOR
## Instrucciones directivas para Claude Code, Codex o cualquier LLM que implemente este agente

> Lee esta sección completa antes de escribir cualquier línea de código.
> Lo que se describe aquí contradice patrones comunes en repositorios de software.
> Esos patrones son incorrectos para este tipo de sistema. Sigue estas instrucciones.

---

## TU ROL EN ESTE SISTEMA

Estás implementando el **cuerpo** de un agente. El cerebro ya existe: es el system prompt en el archivo `.md` del proyecto.

Tu trabajo es escribir el código mínimo que conecta:
```
Input del usuario → LLM (con el .md como system prompt) → Output procesado → Entregado
```

Nada más. Toda la inteligencia vive en el `.md`. Tu código es el sistema circulatorio, no el cerebro.

---

## LO QUE DEBES HACER

### Estructura esperada del código que escribas

```python
class AgentService:
    def __init__(self):
        self.llm = get_llm_client()           # cliente existente, no crees uno nuevo
        self.prompt = load_prompt("agent.md") # carga el .md — no hardcodees lógica

    def run(self, input_data: dict) -> AgentResult:
        # 1. Normaliza el input a JSON limpio (sin lógica de dominio)
        user_message = json.dumps(input_data, ensure_ascii=False)

        # 2. Llama al LLM — él toma todas las decisiones
        raw = self._call_with_retry(user_message)

        # 3. Parsea el JSON — solo verifica que es JSON válido
        output = json.loads(raw)

        # 4. Ejecuta acciones de I/O con el output (escribir archivo, persistir, entregar)
        result = self._execute_io(output)

        return result

    def _call_with_retry(self, message: str, max_attempts: int = 3) -> str:
        for attempt in range(max_attempts):
            try:
                response = self.llm.chat(system=self.prompt, user=message)
                json.loads(response)  # verifica que es JSON parseable
                return response
            except json.JSONDecodeError:
                if attempt == max_attempts - 1:
                    raise
        raise RuntimeError("LLM no devolvió JSON válido")

    def _execute_io(self, output: dict):
        # Solo I/O: escribir archivos, persistir en DB, subir a storage
        # NO tomes decisiones de dominio aquí
        ...
```

---

## LO QUE NO DEBES HACER

### ❌ PATRÓN PROHIBIDO 1: El clasificador en código

```python
# MAL — el código clasifica el dominio
def route_by_domain(input_data):
    if "construction" in input_data.get("keywords", []):
        return ConstructionHandler()
    elif "catering" in input_data.get("type", ""):
        return CateringHandler()
    else:
        return DefaultHandler()
```

**Por qué falla:** cuando llegue un input de "remodelación de oficinas" que no tiene la keyword "construction", el router lo manda al handler equivocado. El LLM habría sabido clasificarlo correctamente si le hubieras dado esa responsabilidad.

**La solución correcta:** el system prompt incluye la lógica de clasificación. El código no routea — llama al LLM y recibe el output ya clasificado.

---

### ❌ PATRÓN PROHIBIDO 2: La tool con lógica de negocio

```python
# MAL — la tool valida reglas del dominio
def validate_partida(partida: dict) -> dict:
    if partida["pct_ci"] > 0.30:
        raise ValueError("Costos indirectos fuera del rango venezolano")
    if partida["unit"] not in VALID_UNITS:
        raise ValueError(f"Unidad {partida['unit']} no reconocida")
    return partida
```

**Por qué falla:** el día que el cliente acepta un contrato con CI=35%, la tool explota. Ese es un caso de negocio — no un error de código. El LLM habría agregado un warning y continuado.

**La solución correcta:** el system prompt dice "si CI > 30%, agrega warning pero úsalo igual." La tool no existe. El LLM genera el warning en el JSON de output.

---

### ❌ PATRÓN PROHIBIDO 3: El pipeline de estados

```python
# MAL — el código orquesta un flujo de estados
def process(input_data):
    validated = step_validate(input_data)       # estado 1
    classified = step_classify(validated)        # estado 2
    extracted  = step_extract(classified)        # estado 3
    enriched   = step_enrich(extracted)          # estado 4
    result     = step_generate(enriched)         # estado 5
    checked    = step_quality_check(result)      # estado 6
    return checked
```

**Por qué falla:** cada step asume que el anterior produjo output en el formato exacto esperado. Si el input real es ruidoso (siempre lo es), el fallo en step 2 bloquea steps 3-6. El usuario recibe un error técnico en lugar de un resultado degradado con advertencias.

**La solución correcta:** un solo paso. Input → LLM → Output. El LLM hace internamente todo lo que ese pipeline hacía, pero con la capacidad de manejar casos no previstos.

---

### ❌ PATRÓN PROHIBIDO 4: La tool que decide qué hacer con su resultado

```python
# MAL — la tool decide el siguiente paso
def fetch_and_route(rfx_id: str):
    data = db.query(rfx_id)
    if data["industry"] == "construction":
        return generate_apu(data)   # ← la tool decide la acción siguiente
    else:
        return generate_proposal(data)
```

**La solución correcta:** la tool devuelve los datos. El LLM decide qué hacer con ellos.

---

## CHECKLIST ANTES DE HACER COMMIT

Para cada función o clase que escribiste, responde:

- [ ] **¿Esta función toma alguna decisión de dominio?** (clasificar, validar reglas de negocio, manejar edge cases de negocio) → Si sí, mueve esa lógica al `.md` del prompt.

- [ ] **¿Esta tool tiene `if/elif` con condiciones de negocio?** → Red flag. Las tools deben ser predicibles y tontas.

- [ ] **¿El sistema falla si un campo del input viene nulo?** → El prompt debe manejar ese caso, no el código.

- [ ] **¿Si cambio una regla de negocio (porcentaje, categoría, validación) tengo que tocar código?** → Si sí, esa regla está en el lugar equivocado.

- [ ] **¿Cuántos archivos toqué para implementar esto?** → Un MVP agent debería vivir en 1 archivo de servicio + 1 archivo de API + 1 `.md` de prompt. Si son más de 5 archivos de lógica, algo se complicó de más.

---

## REFERENCIA: El MVP agent más pequeño posible

Este es el piso mínimo. Más complejidad requiere justificación explícita.

```
proyecto/
├── services/
│   └── agent_service.py        # ~100 LOC: load → call LLM → parse → I/O
├── api/
│   └── agent_api.py            # ~50 LOC: POST /generate + GET /result
├── prompts/
│   └── agent_brain.md          # sin límite: TODA la lógica vive aquí
└── requirements.txt            # +1 dep si necesitas un formato (ej: openpyxl)
```

**Señales de que te estás saliendo del MVP:**
- Más de 2 archivos en `/services/`
- Tools con más de 20 líneas de código
- Un archivo de "helpers" o "utils" con lógica condicional
- Un `StateManager`, `WorkflowEngine` o `Orchestrator`
- Tests unitarios que testean lógica de negocio en Python (esa lógica debería estar en el prompt, no en Python)

---

## POR QUÉ ESTE DISEÑO ES CORRECTO

El LLM tiene una capacidad que el código no tiene: **manejar lo que no fue anticipado**.

Cuando el input es imperfecto, ambiguo o cae fuera de los casos previstos, el LLM puede inferir, degradar graciosamente, y agregar warnings. El código no puede — explota.

Cada línea de lógica de dominio que escribes en Python es un caso que el LLM dejó de poder manejar. Estás cambiando flexibilidad por falsa seguridad.

El system prompt no es documentación. Es el programa. Trátalo como tal.

---

## EJEMPLO REAL DE CONTRASTE

### El mismo problema: generar un documento de costos desde un RFX

**Implementación típica de Claude Code (incorrecta para este patrón):**

```python
# 312 líneas en services/rfx_processor.py
class RFXProcessingPipeline:
    VALID_DOMAINS = ["construction", "catering", "services", "tech"]
    REQUIRED_FIELDS = ["company", "date", "products"]
    MAX_PRODUCTS = 50

    def process(self, rfx_data):
        self._validate_schema(rfx_data)          # lógica de validación
        domain = self._classify_domain(rfx_data) # lógica de clasificación
        if domain not in self.VALID_DOMAINS:
            raise UnsupportedDomainError(domain)
        normalized = self._normalize_fields(rfx_data) # lógica de normalización
        handler = self._get_handler(domain)           # routing determinista
        return handler.process(normalized)
```

**Implementación correcta para este patrón:**

```python
# 87 líneas en services/apu_generator.py
class APUGeneratorService:
    def __init__(self):
        self.llm = get_openai_client()
        self.prompt = open("prompts/apu_construction_ve.md").read()

    def generate(self, rfx_data: dict) -> APUResult:
        raw = self._call_with_retry(json.dumps(rfx_data))
        output = json.loads(raw)
        excel_path = self._build_excel(output)   # cómputo puro con openpyxl
        self._persist(rfx_data["rfx_id"], excel_path)  # I/O puro
        return APUResult(excel_path=excel_path, partidas_count=len(output["partidas"]))
```

El segundo maneja inputs con campos nulos, productos ambiguos, categorías no anticipadas y reglas cambiantes — sin una línea adicional de código. El primero explota con cualquier input que no fue previsto exactamente.
