# Procedencia de las incorporaciones

Revisión: 2026-11-30. Se auditaron las raíces locales de skills de Claude, Agents, Codex y la carpeta local dani-skills. Ver el [inventario](INVENTARIO-LOCAL.md) para todos los nombres y exclusiones. «Local» describe la copia encontrada; no constituye una afirmación de autoría original ni una licencia nueva.

| Incorporación | Fuente local | Cambios al publicar |
|---|---|---|
| handoff-implement | DaniSkills local, sin versionar | Recursos completos; contenido preservado |
| implement-swarm | DaniSkills local, sin versionar | Añadida advertencia de runtime Claude y ruta alternativa Codex |
| explain | Instalación Claude | Receta preservada; cierra la dependencia de walkthrough |
| fabrica-software | Instalación Agents | Retirados issue privado, reglas de un cliente y perfiles personales; incluida plantilla de proyecto |
| validar-con-evidencia | Instalación Agents | Generalizadas referencias a proyecto y navegador personal |
| fix-with-second-opinion | Carpeta local dani-skills | Nota de compatibilidad y revisión nativa; limitaciones CLI explícitas |
| priorizar-tareas | Carpeta local dani-skills | Retirado enlace a hoja privada; Excel con tareas reales excluido y sustituido por esquema vacío Markdown |
| video-saas-premium | Instalación Claude, obra de Rayyan Montoya | Licencia MIT y atribución conservadas, recursos copiados, Jarvis opcional e instalación Codex documentada |

Matt y gstack se referencian como fuentes de prácticas y dependencias, sin atribuir sus recetas a DaniSkills ni redistribuir sus árboles. No se asigna una licencia global nueva a materiales cuya licencia no se ha establecido. La licencia explícita del video se conserva en [video-saas-premium/LICENSE](../video-saas-premium/LICENSE).

## Pendientes razonados

- Familia Juan/Jarvis: confirmar licencia y separar dependencias de motor, hooks y rutas locales antes de incorporar.
- Cinco `daniel-mod-*`: son adaptaciones de plugins locales; portar una receta no instala sus paneles ni hooks. Requieren un trabajo de portabilidad específico.
- `modelo-negocio-propuesta`: depende de otra colección y contiene contexto comercial local; verificar sus condiciones de distribución y generalizar antes de publicar.
- `arreglo-autonomo`: acoplada a un proyecto y a despliegues concretos; no se incluye como receta genérica.
- `mvp-agent-skill`: variante que solapa `mvp-agent`; consolidar solo después de comparar sus diferencias.
- Skills sincronizadas desde plugins, Matt, gstack y HyperFrames: mantener upstream como fuente; no publicar adaptadores con enlaces a caches locales.

Los cambios preexistentes en growth-loop, opportunity-scan y README del checkout principal no se copiaron a ciegas. Esta incorporación añade las dos carpetas de implementación pendientes y reconstruye el catálogo en la rama aislada; el trabajo local anterior se conserva.
