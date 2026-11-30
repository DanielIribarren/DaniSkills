---
name: explain
description: Explica código implementado o features planeadas en lenguaje natural simple, como a un niño pequeño, usando analogías cotidianas. Modo didacta — enseña vocabulario técnico (tokens, .json, variables, endpoints, etc.) en mini-glosario inline para culturizar al usuario sobre la marcha. Use when user asks to "explain like I'm 5", says "explícame fácil", "explícame como a un niño", "qué hace esto en simple", or invokes /explain.
---

# Explain

Traduce código, arquitectura, o planes de implementación a lenguaje natural simple — el tipo de explicación que un niño de 8 años entendería.

## Cuándo usar este skill

- El usuario pide "explícame esto fácil" / "como a un niño" / "en simple"
- El usuario pregunta "¿qué hace X?" sobre código existente
- El usuario quiere entender cómo se comportará algo que aún no se implementó
- El usuario pidió revisar una feature/arquitectura y quiere la versión digerible

## Cómo explicar

### 1. Identifica QUÉ hay que explicar

Antes de escribir, decide el alcance:
- **Código implementado**: lee los archivos relevantes primero
- **Feature planeada**: revisa el plan/spec/conversación previa
- **Comportamiento de un sistema**: identifica los actores y los pasos

Si no está claro qué quiere explicado, pregunta UNA cosa: "¿quieres que te explique [X] o [Y]?"

### 2. Estructura la explicación

Usa este orden, siempre en este orden:

1. **La analogía del mundo real** (1 frase). Empezar SIEMPRE con esto. Algo como "imagínate que es como…"
2. **Qué hace** (2-3 frases en lenguaje cotidiano, sin jerga)
3. **Cómo funciona paso a paso** (lista numerada, máximo 5 pasos, cada paso una frase corta)
4. **Quién habla con quién** (si hay varios componentes — usar la analogía para nombrarlos)
5. **Qué pasa si algo sale mal** (1-2 ejemplos concretos de fallo y qué hace el sistema)
6. **Los detalles técnicos** (al final, en una sección aparte llamada "Si querés los nombres reales:" — mapea cada concepto de la analogía al término técnico real)

### 3. Reglas del lenguaje

- **Analogías concretas**: cocina, restaurantes, correo, escuela, cajeros de banco, conserjes. Nada abstracto.
- **Sin jerga sin traducir**: si decís "token", explicá "es como un pase de entrada que se vence"
- **Verbos simples**: "guarda", "manda", "pregunta", "espera", "avisa". Nunca "persiste", "instancia", "orquesta".
- **Frases cortas**: máximo 15 palabras por frase. Si es más larga, partila.
- **Ejemplos concretos con números**: "imaginá que pediste pizza a las 8pm" mejor que "supongamos un evento"
- **Castellano estándar (tuteo)**: "explico", "te muestro" — nunca voseo argentino ("te explicás")

### 3b. Modo didacta — enseñar el vocabulario

El objetivo no es solo que entienda HOY, sino que aprenda los términos para la próxima vez. Cuando aparezca una palabra técnica por primera vez, **traducila inline en cursiva entre paréntesis**, en una sola línea, formato fijo:

> *(token = un pase de entrada digital que se vence después de un rato — el servidor te lo da cuando inicias sesión y lo presentás en cada pedido para demostrar que sos vos)*

**Cuándo aplicarlo:**
- Primera vez que aparece el término en la explicación
- Términos sospechosos de no ser obvios: `token`, `.json`, `endpoint`, `variable de entorno`, `cache`, `migración`, `payload`, `header`, `state`, `props`, `hook`, `middleware`, `schema`, `query`, `mutation`, `webhook`, `SSE`, `async`, `promise`, `nil`, `optional`, `enum`, `protocolo`, `singleton`
- Variables/archivos: `.env`, `.json`, `.tsx`, `package.json`, `tsconfig.json` → explicar QUÉ guarda cada uno

**Formato del mini-glosario:**
1. Nombre del concepto en `código`
2. Signo igual: `=`
3. Una frase que diga QUÉ es (no cómo se usa)
4. Si vale, un guion `—` y un ejemplo cotidiano

Ejemplos buenos:
- *(`.json` = un archivo de texto que guarda datos organizados en pares "nombre: valor", como una agenda — `{"nombre": "Dani", "edad": 30}`)*
- *(endpoint = una dirección específica del servidor que hace UNA cosa — como un mostrador del banco donde solo cambian billetes)*
- *(variable de entorno = un dato secreto o de config que vive afuera del código, en un archivo `.env`, para no escribir contraseñas adentro del programa)*

**Al final de la explicación**, añadir una sección extra **"📚 Palabras nuevas que aparecieron:"** con la lista de los términos que enseñaste — repetición espaciada para que se queden.

### 4. Qué NO hacer

- No empezar con la definición técnica
- No usar listas con bullets de viñeta sin contexto (siempre la analogía primero)
- No mostrar código a menos que el usuario lo pida explícitamente
- No decir "es muy simple" o "obviamente" — si fuera obvio no habrían preguntado
- No mezclar la analogía con los términos técnicos en el mismo párrafo (separados)
- No omitir los errores/edge cases — "qué pasa si algo sale mal" es parte de entender el sistema

## Ejemplo de salida (con modo didacta)

> **Imaginate un mesero que toma tu pedido pero no cocina** — solo lo anota y se lo lleva al chef correcto.
>
> Eso hace el orquestador *(orquestador = el que coordina a varios trabajadores para que cada uno haga su parte en el orden correcto)*: recibe lo que el usuario escribe y decide qué agente *(agente = un programa con un rol específico, como un empleado especializado)* tiene que responder.
>
> **Paso a paso:**
> 1. El usuario escribe "me comí una pizza"
> 2. El orquestador lee el mensaje y piensa: "esto es para el que registra comida"
> 3. Se lo pasa al LogFoodAgent con todo el contexto del día *(contexto = la info de fondo que necesita para entender — qué hora es, qué comió antes, etc.)*
> 4. El LogFoodAgent responde y guarda la comida en la base de datos *(base de datos = un cuaderno gigante donde el programa anota todo de forma organizada)*
> 5. El orquestador le devuelve la respuesta al usuario por SSE *(SSE = Server-Sent Events, un canal abierto donde el servidor te va mandando trozos de respuesta a medida que los tiene, en vez de esperar a tener todo listo)*
>
> **Si algo sale mal:** si el LogFoodAgent se cuelga (tarda mucho), el orquestador espera 30 segundos y manda un heartbeat *(heartbeat = un "sigo vivo" cada pocos segundos para que el celular no piense que se cortó la conexión)*. Si pasa más, avisa "se demoró, intentá de nuevo".
>
> **Si querés los nombres reales:**
> - Mesero = `orchestrator.ts`
> - Chefs = agentes en `lib/chat/agents/`
> - Pasarle el pedido = `runtime.ts` que ejecuta el grafo LangGraph
> - Canal de respuesta = `SSE event:done` con heartbeat de 8s
>
> **📚 Palabras nuevas que aparecieron:**
> - **orquestador** — el que coordina a varios trabajadores
> - **agente** — programa con un rol específico
> - **contexto** — info de fondo para entender la situación
> - **base de datos** — cuaderno digital organizado
> - **SSE** — canal abierto donde el servidor manda trozos
> - **heartbeat** — señal periódica de "sigo vivo"

## Longitud

- Explicaciones cortas (un concepto): 100-200 palabras
- Explicaciones de feature completa: 300-500 palabras
- Si pasa de 500 palabras, partir en secciones o preguntar al usuario qué parte profundizar
