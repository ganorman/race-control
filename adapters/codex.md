# Adaptador: OpenAI Codex (App y CLI)

## 1. Carga como plugin
- Incluye [`.codex-plugin/plugin.json`](../.codex-plugin/plugin.json) apuntando a `./skills` y el estándar abierto [`plugin.json`](../plugin.json) con extensión `com.openai`.

## 2. Modelos y razonamiento (`model_reasoning_effort`)
- En sesión interactiva: `/model` para elegir modelo y nivel de esfuerzo.
- Desde CLI:
  ```bash
  codex --config model_reasoning_effort="high"
  ```
- Referencia vigente en [el catálogo](../references/catalogo-modelos.md): `GPT-6.3 Astra` (arquitectura, auditoría difícil, ciencia), `GPT-6.2 Sol` (ingeniería diaria) y `GPT-6 Luna` (tareas rápidas o auxiliares).

## 3. Subagentes y bahía externa
- En Codex con subagentes habilitados, lanza el auditor con contexto limpio (`fork_context: false` / sin historial de construcción).
- Si usas Codex únicamente desde la app de escritorio sin CLI ni acceso directo al repo principal, opéralo como **bahía externa** con [`delegar`](../skills/delegar/SKILL.md) y [el módulo de bahía manual](../modules/bahia-manual.md).
