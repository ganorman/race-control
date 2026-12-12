# Adaptador: OpenCode (CLI / TUI)

## 1. Carga y uso
- Copia o enlaza las carpetas de `skills/` en tu ruta de skills de OpenCode (o referencia el repositorio en tu configuración).

## 2. Modelos y variantes de esfuerzo (`--variant`)
- Selecciona proveedor/modelo con `/connect` y `/models`.
- Aplica esfuerzo por línea de comandos o configuración en `opencode.json`:
  ```bash
  opencode run --variant high "Ejecuta el encargo en salida/"
  ```
- Si defines subagentes en `opencode.json`, declara explícitamente su `model` y `options.reasoningEffort` (o `variant`) para que no hereden un valor inesperado.

## 3. Modelos habituales y bahía externa
- Excelente opción para delegar volumen, código open-weight o contexto extenso en paralelo (`DeepSeek V4 Pro`, `DeepSeek V4.1 Flash`, `GLM-5.x`, `Kimi K3.1 Pro`, `Qwen4 Max`, o tus propias claves BYOK).
- Cuando opere como bahía externa, inicia OpenCode **exactamente dentro de la carpeta del encargo** (`cd "<ruta_bahia>" && opencode`) y valida el guardia de carpeta antes de escribir.
