# Adaptador: Anthropic Claude Code

## 1. Carga como plugin
- El repositorio incluye [`../.claude-plugin/plugin.json`](../.claude-plugin/plugin.json) y [`../.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json), exponiendo automáticamente las 7 skills y los 3 agentes.
- Instalación dentro de Claude Code:
  ```text
  /plugin marketplace add ganorman/race-control
  /plugin install race-control@race-control
  ```
- Desde terminal: `claude plugin marketplace add ganorman/race-control` y `claude plugin install race-control@race-control`, o enlaza una copia local.
- Actualizar: `claude plugin marketplace update race-control` y `claude plugin update race-control@race-control`; abre una sesión nueva para que cargue la versión instalada (las sesiones abiertas conservan la anterior).

## 2. Modelos y control de esfuerzo
- Comandos nativos: `/model` y `/effort` (`low`, `medium`, `high`, `xhigh`, `max`), o selector en la app de escritorio.
- Advertencia de variables de entorno: si `CLAUDE_CODE_EFFORT_LEVEL` o `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` están activas en `settings.json`, anulan el enrutamiento por agente. Verifica y avisa al usuario antes de asumir que aplicaron.

## 3. Subagentes y contexto limpio
- Lanza `agents/auditor.md` mediante la herramienta de subagente configurando aislamiento de contexto limpio (en definiciones específicas de Claude Code se recomienda `omitClaudeMd: true` `[UNVERIFIED]` (no se pudo confirmar en el host) y herramientas de solo lectura/verificación).
- Para corregir tras un fallo de auditoría, puedes reanudar al agente ejecutor existente manteniendo su contexto de trabajo, pero **cada ronda de auditoría usa un auditor nuevo**.
- **Campo `tools`:** `agents/auditor.md` (`Read, Grep, Glob, Bash`) y `agents/lector.md` (`Read, Grep, Glob`) lo declaran en el frontmatter como lista separada por comas, el mismo formato de otros agentes de plugins de Claude Code. Limita las herramientas del subagente en lugar de depender solo del prompt: sin `Write`, `Edit` ni `NotebookEdit`. `Bash` se mantiene en el auditor para ejecutar pruebas y aun así puede escribir en disco, por eso conserva su regla de solo verificación. Otras plataformas pueden ignorar o traducir el campo `[UNVERIFIED]`; sin él, la restricción depende solo del prompt.

## 4. Sesiones de la app de escritorio (carril 1b de `delegar`)
- El Director puede abrir una sesión aparte (con su carpeta o rama) mediante la herramienta de sesiones del host y escribirle después por su identificador; los nombres exactos de las herramientas pueden variar según la versión de la app. La sesión no hereda el historial: pásale un prompt autosuficiente.
- **Reanudar:** envía el seguimiento a la misma sesión (o al mismo subagente) por su identificador; no abras una nueva para corregir.
- **Bloqueo en turnos automáticos:** en un turno disparado por un evento automático (por ejemplo, el aviso de fin de un subagente) el host puede rechazar abrir sesiones; ocurre justo en "auditar → despachar el siguiente". Respaldo: ejecutar el encargo en un subagente, o dejar al usuario una propuesta de sesión con el prompt listo. Si necesitas sesiones, ábrelas en el turno del usuario, antes de entrar en ese ciclo.

## 5. Hooks quirúrgicos opt-in (apagados por defecto)
- Si deseas refuerzo determinista en proyectos de código con Claude Code, revisa [la guía de hooks opcionales](../hooks/README.md) (`proteger_config_linter.py` y `revisar_secretos_commit.py`). Nunca son obligatorios para usar Race Control.
- Si usas conectores que vuelcan archivos temporales locales con PII, recuerda limpiarlo al cierre según [seguridad externa](../modules/seguridad-externa.md).
