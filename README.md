# Race Control v2.1.0

**Metodología general, portable y multiplataforma para dirigir trabajo complejo con IA, verificar artefactos reales, delegar en paralelo y elegir modelo y esfuerzo sin fricción.**

Race Control parte de un principio simple: **la calidad y la eficiencia van primero**. La IA con la que inicias la conversación actúa como **Director de Carrera** (mantiene el contexto global, define el contrato, coordina, integra y valida), sin transferir la autoridad final a los ejecutores ni atar tu flujo a un único proveedor o plan de suscripción.

---

## Arquitectura en 4 capas

1. **Núcleo universal (`skills/`, `agents/`, `templates/`):** 100 % Markdown, cero dependencias obligatorias, neutral de plataforma y de sistema operativo.
2. **Adaptadores de plataforma (`adapters/`):** guías ligeras y manifiestos nativos para **Google Antigravity / Gemini**, **Claude Code**, **OpenAI Codex**, **OpenCode** y **Manus AI**.
3. **Módulos opcionales (`modules/`):** apagados por defecto (*opt-in*). Actívalos solo cuando los necesites: control de cuota/presupuesto, bahía manual aislada, revisión profunda previa y seguridad/saneamiento de contenido externo.
4. **Perfiles de dominio (`profiles/`):** guías bajo demanda según el entregable (`software`, `investigacion`, `documentos-oficina`, `propuestas`, `operaciones-sop`).

---

## Las 7 skills del plugin

| Skill | Propósito | Cuándo usarla |
|---|---|---|
| [`race-control`](skills/race-control/SKILL.md) | **Orquestador principal.** Triage proporcional (`Directo \| Estándar \| Multi-flujo`), contrato único, estado en disco, recuperación y cierre. | Flujo completo de cualquier proyecto o tarea compleja. |
| [`auditar`](skills/auditar/SKILL.md) | **Verificación independiente.** Contexto limpio, criterios binarios, modo de verificación logrado, escapes anti-bucle y autorreparación monótona. | Al validar entregables o de forma independiente sobre cualquier archivo/cambio. |
| [`delegar`](skills/delegar/SKILL.md) | **Delegación en 2 carriles.** Subagentes/enjambres nativos del host o bahía aislada externa con saneamiento `trust: unreviewed`. | Al repartir trabajo en paralelo o enviar un encargo a otra IA. |
| [`explorar`](skills/explorar/SKILL.md) | **Investigación y diseño previo.** Búsqueda primero, pre-vuelo de canales, recuperación iterativa (máx. 3 ciclos) y lista blanca de cambios. | Antes de construir cuando hay incertidumbre técnica o documental. |
| [`consejo`](skills/consejo/SKILL.md) | **Decisión de 4 voces.** *Arquitecto*, *Escéptico*, *Pragmático* y *Crítico* con postura previa anti-anclaje para decisiones ambiguas. | Bajo demanda ante disyuntivas arquitectónicas o estratégicas. |
| [`aprender`](skills/aprender/SKILL.md) | **Retrospectiva controlada.** Extrae patrones al cierre (`guardar \| mejorar \| absorber \| descartar`) y promueve a tu configuración solo con tu aprobación. | Al terminar trabajos medianos/grandes o tras incidencias relevantes. |
| [`selector-modelo`](skills/selector-modelo/SKILL.md) | **Selector multiplataforma de modelo y esfuerzo.** Ordena un encargo en bruto, recomienda plataforma/modelo/esfuerzo y genera el prompt autosuficiente listo para ejecutar o delegar en paralelo. | Antes de lanzar tareas pesadas, elegir proveedor o repartir trabajo en bahías externas. |

---

## Compatibilidad multiplataforma

Consulta [la matriz de plataformas](adapters/matriz-plataformas.md) para ver qué capacidades son nativas en cada entorno:

- **Google Antigravity / Gemini:** [adaptador](adapters/antigravity.md) (soporte de subagentes/enjambres nativos y niveles `thinking_level`).
- **Claude Code:** [adaptador](adapters/claude-code.md) + manifiestos [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) / [`marketplace.json`](.claude-plugin/marketplace.json) + [hooks opt-in opcionales](hooks/README.md). Instalación directa: `/plugin install race-control --marketplace ganorman/race-control`.
- **OpenAI Codex:** [adaptador](adapters/codex.md) + manifiesto [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json).
- **OpenCode:** [adaptador](adapters/opencode.md).
- **Manus AI:** [adaptador](adapters/manus.md).
- **Estándar abierto (`agent-plugins.org`):** [`plugin.json`](plugin.json).

---

## Personalización sin tocar el plugin

Si quieres aplicar reglas personales (idioma fijo, guía de marca, reglas base de formato, preferencias de presupuesto o catálogo propio de cuentas), copia [la plantilla de configuración de usuario](templates/config-usuario.ejemplo.md) fuera del repositorio (por ejemplo `~/.race-control.md` o `.race-control.md` en tu proyecto). El plugin la leerá si existe sin comprometer su portabilidad.

---

## Validación del repositorio

```bash
python tests/validar_plugin.py
```

Verifica la coherencia de versiones (`2.1.0`), validez JSON de manifiestos, frontmatter de las 7 skills, límites estrictos de bytes/líneas, integridad de todos los enlaces internos y ausencia de rutas o datos privados. Los escenarios de cumplimiento están en [los escenarios de prueba](tests/escenarios.md).
