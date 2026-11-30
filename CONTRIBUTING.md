# Añadir y mantener skills

1. Identificar fuente, autoría, licencia y dependencias. No asumir que estar instalada permite redistribuir una skill de terceros.
2. Preferir referencias a upstream para Matt, gstack, HyperFrames y plugins. Importar una receta local cuando aporte un flujo propio, o una externa con licencia y atribución verificadas.
3. Añadir una carpeta con `SKILL.md`, `name`, `description` y todos los recursos relativos que use. No incluir symlinks a equipos personales, caches, credenciales, hojas reales ni resultados de proyectos.
4. Describir herramientas necesarias, compatibilidad Codex/Claude, entradas, salida esperada y comportamiento cuando falta una dependencia. No prometer ejecución de hooks o APIs que no existen.
5. Actualizar README, dependencias y procedencia. Separar requisitos de alternativas opcionales; distinguir revisión de un segundo modelo de revisión de otro agente del mismo modelo.
6. Ejecutar `python3 scripts/validate_skills.py` y `git diff --check`; revisar el diff y los archivos binarios antes de publicar. Para cambios ejecutables, probar el comportamiento afectado. Una validación estructural no equivale a un flujo real aprobado.
7. Trabajar en una rama, conservar cambios ajenos y usar worktrees independientes para agentes que editen en paralelo. Integrar secuencialmente y repetir la validación conjunta. No hacer merge, push ni deploy sin alcance autorizado.

Los ejemplos deben usar datos ficticios. Los artefactos con datos de clientes se quedan fuera aunque el archivo se llame «plantilla». No añadir licencias globales que reetiqueten obras ajenas.
