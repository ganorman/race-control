# Changelog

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
