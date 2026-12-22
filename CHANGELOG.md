# Changelog

## 2.1.0 — 2026-12-21
Cambios derivados de la evaluación de la v2.0.0 en un trabajo real (9 recomendaciones):
- **Auditor y lector de solo verificación:** `agents/auditor.md` (con `Bash` para ejecutar pruebas) y `agents/lector.md` declaran `tools` sin herramientas de edición; el validador exige una lista blanca exacta (auditor: `Read, Grep, Glob, Bash`; lector: `Read, Grep, Glob`), sin duplicados, y `adapters/claude-code.md` explica el campo.
- **Carril 1b de `delegar`:** sesiones paralelas del host (cuándo usar sesión frente a subagente, reanudación y respaldo si el host no deja abrirla); `adapters/claude-code.md` documenta las sesiones de la app de escritorio y el bloqueo en turnos automáticos.
- **Plantilla de contrato:** nuevas secciones "Formatos y reglas compartidas" (obligatoria en `Multi-flujo`, con IDs), "Decisiones" y "Plan de encargos"; la plantilla de encargo cita las reglas por ID sin reescribirlas.
- **Un worktree por ejecutor** cuando comparten pruebas, build o git (`delegar` §1, con comando `git worktree add`).
- **Entrega al usuario en el carril 2:** pasos para abrir la carpeta en la herramienta externa, dónde pegar el prompt, qué permisos aceptar o rechazar y qué avisar al terminar (`modules/bahia-manual.md` §3).
- **Estado vivo del proyecto** antes del contrato en `Estándar` y `Multi-flujo` (o `explorar`).
- **Convivencia con otros orquestadores** y precedencia frente al archivo de instrucciones del proyecto.
- **Documentación:** README con novedades, instalación y actualización en Claude Code, flujo de uso y tabla de los 3 agentes; comando de instalación corregido en el README y en `adapters/claude-code.md`.
- **Coherencia cruzada** extendida a archivos de control y documentación del producto; el **límite de uso** se trata como pausa (`Pausa/Replan`, `BLOQUEADO` desde cualquier estado activo) con reanudación del mismo agente, o de uno nuevo con el estado en disco si el host no lo permite, y planeando la auditoría final con la guardia de presupuesto.
- `[UNVERIFIED]` en `omitClaudeMd: true` de los adaptadores y pasos verificables de apertura de la bahía en `adapters/antigravity.md`.
- Nuevos escenarios `E-11` a `E-20` en `tests/escenarios.md`.

## 2.0.0 — 2026-12-12
- Reconstrucción completa en **4 capas** (*Núcleo universal*, *Adaptadores de plataforma*, *Módulos opt-in* y *Perfiles de dominio*), 100 % en español y generalista.
- Consolidación de las 14 skills originales en **7 skills operativas**: `race-control`, `auditar`, `delegar`, `explorar`, `consejo`, `aprender` y `selector-modelo`.
- Incorporación de criterios binarios cerrados, triage proporcional (`Directo | Estándar | Multi-flujo`), bucle adversarial de auditoría con escapes (`ESCALADO`, `OSCILACIÓN`, `DEFECTUOSO`), memoria `Settled` vs `Fixed` y autorreparación monótona sin debilitar pruebas.
- Incorporación de frontera de confianza `trust: unreviewed`, saneamiento de salidas externas, separación de ejes (*ejecución* vs *verificación*) y delegación en dos carriles (subagentes nativos y bahía aislada manual).
- Incorporación de `selector-modelo` multiplataforma con catálogo verificado en `references/catalogo-modelos.md` (Anthropic, Google Antigravity/Gemini, OpenAI Codex, OpenCode y Manus AI).
- Inclusión de manifiestos nativos para Claude Code (`.claude-plugin/plugin.json`), Codex (`.codex-plugin/plugin.json`) y estándar abierto (`plugin.json`), más adaptadores para Antigravity, OpenCode y Manus.
- Inclusión de validador automático (`tests/validar_plugin.py`) con control estricto de bytes/líneas, enlaces, versiones e higiene de privacidad.

## 0.1.1 — 2026-11-30
- Expanded the repository README and added installation, workflow, delegation and FAQ guides.
- Clarified platform/model/effort selection as a dynamic recommendation requiring current verification.
- Added explicit portability, limitation and contribution documentation.

## 0.1.0 — 2026-11-30
- Initial skills-only release.
- Added mandatory delegation analysis and platform/model/effort recommendations.
- Added session lifecycle, incident flags, external handoff and quality gates.
