# Inventario local de skills — 2026-11-30

Ámbito: carpetas de primer nivel con `SKILL.md` en Claude, Agents, Codex y la colección local dani-skills. Deduplicación por nombre; se excluyen caches/plugins anidados. No se incluyen rutas privadas ni credenciales. La procedencia se apoya en el registro local de instalación, enlaces y contenido. Los aliases cuentan como nombres distintos; esto no representa 303 recetas independientes.

- gstack: 123
- Ecosistema Juan/Jarvis: 8
- Plugin o skill sincronizada: 78
- Flujo específico de proyecto: 1
- Externa: 61
- Borghei: 7
- Adaptación local Codex: 5
- Local seleccionada: 7
- Herramientas externas: 3
- DaniSkills: 8
- Orquestación local: 1
- Variante local Codex: 1

| Skill | Ubicaciones | Familia | Procedencia | Decisión |
|---|---|---|---|---|
| `_gstack-command` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `agente-de-prueba-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `analyze` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `analyze-pitch-deck` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `apply-mental-models` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `arreglo-autonomo` | Claude | Flujo específico de proyecto | Instalación local Claude | Excluir: proyecto, despliegue y scripts específicos |
| `ask-matt` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `autoplan` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `batch-grill-me` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `benchmark` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `benchmark-models` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `brand-and-naming` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `browse` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `build-dashboard` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `built-in-browser` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `business-model-canvas` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `canary` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `cap-table-waterfall` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `capture-learning` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `careful` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `caveman` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `chrome-browser` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `claude-handoff` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `code-review` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `codebase-design` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `codex` | Claude, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `cofounder-and-equity` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cold-email-brief` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cold-email-check` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cold-email-hooks` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cold-email-review` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cold-email-write` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `competitive-brief` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `computer-use` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `connect-chrome` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `consumer-product-testing` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `context-restore` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `context-save` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `contract-and-proposal-writer` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `cowork-plugin-customizer` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `create-cowork-plugin` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `create-viz` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `cso` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `customer-interviews` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `daniel-mod-agentes` | Codex | Adaptación local Codex | daniel-mods (plugins locales) | Pendiente: quitar enlaces a plugins locales; no portar hooks |
| `daniel-mod-pantalla` | Codex | Adaptación local Codex | daniel-mods (plugins locales) | Pendiente: quitar enlaces a plugins locales; no portar hooks |
| `daniel-mod-session-architect` | Codex | Adaptación local Codex | daniel-mods (plugins locales) | Pendiente: quitar enlaces a plugins locales; no portar hooks |
| `daniel-mod-token-saver` | Codex | Adaptación local Codex | daniel-mods (plugins locales) | Pendiente: quitar enlaces a plugins locales; no portar hooks |
| `daniel-mod-videos` | Codex | Adaptación local Codex | daniel-mods (plugins locales) | Pendiente: quitar enlaces a plugins locales; no portar hooks |
| `data-context-extractor` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `data-visualization` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `deal-sourcing-signals` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `deep-research` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `demo-con-maquetas-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `design-an-interface` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `design-consultation` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `design-html` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `design-motion` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `design-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `design-shotgun` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `deslop-shared-libs` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `devex-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `diagnose` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `diagnosing-bugs` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `diagram` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `document-generate` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `document-release` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `docx` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `docx-toolkit` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `domain-modeling` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `edit-article` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `eval-plan` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `explain` | Claude, Codex | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `explain-equity-terms` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `explore-data` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `fabrica-software` | Agents, Codex | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `figma-implement-design` | Codex | Herramientas externas | Distribución local de skills; revisar NOTICE/LICENSE | Usar upstream, no duplicar |
| `financial-model` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `find-first-customers` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `find-skills` | Claude, Agents | Externa | vercel-labs/skills | Referenciar upstream, no duplicar |
| `first-hire` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `fix-with-second-opinion` | local-dani-skills | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `founderos-prompt-scaffold` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `freeze` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `fund-operations` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `git-guardrails-claude-code` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `google-workspace` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `grabar-una-historia-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `grill-me` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `grill-with-docs` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `grilling` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `growth-loop` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `gstack` | Claude, Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-autoplan` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-benchmark` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-benchmark-models` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-browse` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-canary` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-careful` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-claude-code` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-context-restore` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-context-save` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-cso` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-design-consultation` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-design-html` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-design-motion` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-design-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-design-shotgun` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-deslop-shared-libs` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-devex-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-diagram` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-document-generate` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-document-release` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-eval-plan` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-freeze` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-guard` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-health` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ios-clean` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ios-design-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ios-fix` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ios-qa` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ios-sync` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-land-and-deploy` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-landing-report` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-learn` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-make-pdf` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-modernize` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-office-hours` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-open-gstack-browser` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-pair-agent` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-plan-ceo-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-plan-design-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-plan-devex-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-plan-eng-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-plan-tune` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-qa` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-qa-only` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-retro` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-review` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-runaway-stopper` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-scrape` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-setup-browser-cookies` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-setup-deploy` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-setup-gbrain` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ship` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-skillify` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-spec` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-sync-gbrain` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-test-audit` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-ubicloud` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-unfreeze` | Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-upgrade` | Claude, Agents, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-verify` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `gstack-write-skill` | Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `guard` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `guion-que-enamora-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `handoff` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `handoff-implement` | Claude, Codex | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `hard-screening-startup` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `health` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `hyperframes` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-animation` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-audio` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-cli` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-core` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-creative` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-keyframes` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-registry` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `hyperframes-studio` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `implement` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `implement-swarm` | Claude, Codex | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `import-memory` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `improve-codebase-architecture` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `investor-pipeline` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `ios-clean` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `ios-design-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `ios-fix` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `ios-qa` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `ios-sync` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `land-and-deploy` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `landing-page-copy` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `landing-report` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `launch-plan` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `lean-canvas` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `learn` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `leeme-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `legal-and-incorporation` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `loop-me` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `make-pdf` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `market-radar` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `market-size` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `media-use` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `memory-management` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `metrics-review` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `migrate-to-shoehorn` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `modelo-negocio-propuesta` | Codex | Orquestación local | Adaptación de borghei/Claude-Skills (declara MIT + Commons Clause) | Pendiente: referencias externas, datos de clientes y portabilidad |
| `modernize` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `morning` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `mvp-agent` | Claude | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `mvp-agent-skill` | Codex | Variante local Codex | Procedencia local; sin licencia individual | No duplicar mvp-agent; consolidación futura |
| `narrar-un-proceso-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `north-star-metrics` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `obsidian-vault` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `office-hours` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `open-gstack-browser` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `opportunity-scan` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `pair-agent` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `pdf` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `pitch-deck` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `pivot-decision` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `plan-ceo-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `plan-design-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `plan-devex-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `plan-eng-review` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `plan-tune` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `playwright` | Codex | Herramientas externas | Distribución local de skills; revisar NOTICE/LICENSE | Usar upstream, no duplicar |
| `positioning-and-gtm` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `pptx` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `pricing-strategy` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `prioritize-roadmap` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `priorizar-tareas` | local-dani-skills | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `product-brainstorming` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-launch-video` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `product-tracking-audit-current-tracking` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-business-case` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-design-tracking-plan` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-generate-implementation-guide` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-implement-tracking` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-instrument-new-feature` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `product-tracking-model-product` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `prototype` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `qa` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `qa-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `qa-only` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `reels-por-receta-juan-skill` | Claude, Codex | Ecosistema Juan/Jarvis | Instalación local; autoría/licencia individual no verificada | Excluir hasta verificar licencia y dependencias Jarvis |
| `request-refactor-plan` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `research` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `resolving-merge-conflicts` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `retention-lens` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `retention-strategy` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `retro` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `reverse-any-video` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `review` | Claude, Codex | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `roadmap-update` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `runaway-stopper` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `runway-and-unit-economics` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `saas-metrics-coach` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `scaffold-exercises` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `scope-mvp` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `scrape` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `sensory-testing` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `setup-browser-cookies` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `setup-deploy` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `setup-gbrain` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `setup-matt-pocock-skills` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `setup-pre-commit` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `setup-ts-deep-modules` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `ship` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `skillify` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `soft-screening-startup` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `spec` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `sprint-planning` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `sql-queries` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `stakeholder-update` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `start` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `start-here` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `statistical-analysis` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `style-sampling` | Claude, Agents | Externa | heygen-com/hyperframes | Referenciar upstream, no duplicar |
| `sync-gbrain` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `synthesize-research` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `task-management` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `tdd` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `teach` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `test-audit` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `to-issues` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `to-prd` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `to-questionnaire` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `to-spec` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `to-tickets` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `triage` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `ubicloud` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `ubiquitous-language` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `unfreeze` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `update` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `validar-con-evidencia` | Agents, Codex | Local seleccionada | Colección local de Daniel | Incorporar tras generalizar |
| `validate-data` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `validate-idea` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `value-proposition-canvas` | Claude, Codex | Borghei | borghei/Claude-Skills; frontmatter MIT + Commons Clause | Referenciar upstream y condiciones; no duplicar |
| `vercel-deploy` | Codex | Herramientas externas | Distribución local de skills; revisar NOTICE/LICENSE | Usar upstream, no duplicar |
| `verify` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `video-saas-premium` | Claude, Codex | DaniSkills | DaniSkills / licencia incluida cuando corresponde | Ya presente |
| `wayfinder` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `wizard` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `write-a-skill` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `write-query` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `write-skill` | Claude | gstack | garrytan/gstack o wrapper local | Referenciar upstream, no duplicar |
| `write-spec` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `writing-beats` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `writing-fragments` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `writing-great-skills` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `writing-shape` | Claude, Agents, Codex | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
| `xlsx` | Codex | Plugin o skill sincronizada | Plugin externo sincronizado (procedencia local) | Referenciar proveedor; no copiar adaptador ni recursos locales |
| `zoom-out` | Claude, Agents | Externa | mattpocock/skills | Referenciar upstream, no duplicar |
