# Adaptador: Anthropic Claude Code

## 1. Carga como plugin
- El repositorio incluye [`../.claude-plugin/plugin.json`](../.claude-plugin/plugin.json) y [`../.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json), exponiendo automáticamente las 7 skills y los 3 agentes.
- Instalación directa en Claude Code:
  ```text
  /plugin install race-control --marketplace ganorman/race-control
  ```
- También puedes añadirlo desde terminal (`claude plugin marketplace add ganorman/race-control` y `claude plugin install race-control@race-control`) o enlazar una copia local.

## 2. Modelos y control de esfuerzo
- Comandos nativos: `/model` y `/effort` (`low`, `medium`, `high`, `xhigh`, `max`), o selector en la app de escritorio.
- Advertencia de variables de entorno: si `CLAUDE_CODE_EFFORT_LEVEL` o `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` están activas en `settings.json`, anulan el enrutamiento por agente. Verifica y avisa al usuario antes de asumir que aplicaron.

## 3. Subagentes y contexto limpio
- Lanza `agents/auditor.md` mediante la herramienta de subagente configurando aislamiento de contexto limpio (en definiciones específicas de Claude Code se recomienda `omitClaudeMd: true` y herramientas de solo lectura/verificación).
- Para corregir tras un fallo de auditoría, puedes reanudar al agente ejecutor existente manteniendo su contexto de trabajo, pero **cada ronda de auditoría usa un auditor nuevo**.

## 4. Hooks quirúrgicos opt-in (apagados por defecto)
- Si deseas refuerzo determinista en proyectos de código con Claude Code, revisa [la guía de hooks opcionales](../hooks/README.md) (`proteger_config_linter.py` y `revisar_secretos_commit.py`). Nunca son obligatorios para usar Race Control.
- Si usas conectores que vuelcan archivos temporales locales con PII, recuerda limpiarlo al cierre según [seguridad externa](../modules/seguridad-externa.md).
