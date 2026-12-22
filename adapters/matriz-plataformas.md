# Matriz Honesta de Capacidades por Plataforma

Race Control no promete paridad mágica: distingue explícitamente qué funciones son **nativas**, cuáles van por **adaptador/manifiesto** y cuáles son **instructivas**.

| Capacidad | Antigravity / Gemini | Claude Code | OpenAI Codex | OpenCode | Manus AI |
|---|---|---|---|---|---|
| **Director de Carrera (Núcleo 7 skills)** | Nativo (instructivo + skills) | Nativo (`.claude-plugin/`) | Nativo (`.codex-plugin/`) | Nativo (skills) | Instructivo (prompt/perfil) |
| **Subagentes / Enjambre paralelo nativo** | **Nativo** (subagentes y `/swarm`) | **Nativo** (herramienta Agent) | **Nativo** (subagentes) | **Nativo** (subagentes en `opencode.json`) | Interno en nube (no expuesto como subagente local) |
| **Aislamiento estricto de auditor (`contexto limpio`)** | Subagente nuevo (sin historial padre) | Subagente nuevo (`omitClaudeMd: true` si aplica `[UNVERIFIED]`) | Subagente nuevo (`fork_context: false`) | Subagente separado | **Degradado** (requiere nueva tarea o banner `AUDITORÍA NO INDEPENDIENTE`) |
| **Control de esfuerzo / razonamiento** | Selector + `thinking_level` | `/model` + `/effort` | `/model` + `model_reasoning_effort` | `/models` + `--variant` | Perfil `Manus Lite` / `Manus Max` |
| **Hooks locales en runtime** | Opcional (limitado a CLI) | **Nativo** (2 hooks opt-in en `hooks/`) | No nativo en núcleo | No nativo | No aplica (contenedor cloud) |
| **Bahía manual externa (`delegar`)** | Sí (origen o destino) | Sí (origen o destino) | Sí (origen o destino) | Sí (origen o destino) | Sí (solo destino cloud; sin acceso local directo) |
