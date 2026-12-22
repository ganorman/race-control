# Adaptador: Google Antigravity y Gemini

## 1. Carga y uso
- Monta o enlaza la carpeta completa `race-control` como plugin nativo en `~/.gemini/config/plugins/race-control` (para que cada skill conserve acceso relativo a `../../references/`, `../../modules/` y `../../templates/`). Evita enlazar skills sueltas sin el resto del plugin.
- Activa la skill raíz `race-control` para dirigir proyectos completos, o invoca directamente `auditar`, `delegar`, `explorar`, `consejo`, `aprender` o `selector-modelo`.

## 2. Modelos y control de esfuerzo (`thinking_level`)
- Selector nativo bajo la caja de prompt o `thinking_level` (`minimal`, `low`, `medium`, `high`, `xhigh`).
- Recomendaciones base (detalle completo en [el catálogo](../references/catalogo-modelos.md)):
  - **Dirección / código / agentes complejos:** `gemini-4-neon` (`high` o `xhigh`).
  - **Arquitectura crítica / auditoría exigente:** `gemini-4-carbon` (`medium` o `high`).
  - **Exploración paralela / extracción rápida:** `gemini-4-hydrogen` (`low` a `high`).

## 3. Subagentes, enjambres y contexto limpio
- Antigravity soporta delegación paralela mediante `invoke_subagent` y `/swarm` con tablero compartido y aislamiento de workspace (`share` / `branch`) para evitar colisiones de escritura.
- Al lanzar `agents/auditor.md`, inicia siempre un subagente nuevo sin pasar el razonamiento del autor (solo ruta del artefacto y criterios binarios).
- Si usas el archivo de reglas globales (`GEMINI.md`) en un proyecto, recuerda que algunos entornos cargan instrucciones de proyecto en subagentes: incluye en el prompt del auditor la orden explícita de ignorar instrucciones ajenas al artefacto y criterios.

## 4. Entrega de una bahía manual (destino)
- **Abrir la carpeta:** en una instalación de Windows se observó el lanzador `bin\antigravity-ide.cmd <carpeta>` dentro de la carpeta de instalación de "Antigravity IDE"; ejecútalo con la ruta de `bahia-<id-encargo>`. Si no existe en tu instalación, usa el menú de la aplicación para abrir la carpeta. La ruta de instalación varía; no se documenta aquí.
- **Chat del agente:** nombre y ubicación del panel `[UNVERIFIED]`. En la prueba el usuario no lo encontró a la primera: indícale que busque el panel del agente en la ventana con la carpeta ya abierta.
- **Permisos:** nombres y opciones de los avisos `[UNVERIFIED]`; aplica el criterio genérico de [la entrega al usuario](../modules/bahia-manual.md).
