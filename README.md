# Race Control v2.2.0

**Metodología general, portable y multiplataforma para dirigir trabajo complejo con IA, verificar artefactos reales, delegar en paralelo y elegir modelo y esfuerzo sin fricción.**

Race Control parte de un principio simple: **la calidad y la eficiencia van primero**. La IA con la que inicias la conversación actúa como **Director de Carrera**: mantiene el contexto global, define el contrato, coordina, integra y valida. La autoridad final nunca pasa a los ejecutores, y tu flujo no queda atado a un único proveedor ni a un plan de suscripción.

---

## Novedades en v2.2.0

Esta versión corrige fallos de seguridad, validación y coherencia interna detectados en la auditoría de la v2.1.0, e incorpora las mejores prácticas de verificación real, contención anti-bucle e integridad de bahía externa manteniendo intacta la arquitectura ligera y multiplataforma en 4 capas:

- **Integridad y privacidad endurecidas (P0):** `tests/validar_plugin.py` elimina cadenas privadas y usa solo patrones genéricos (+ lista local gitignored opcional), valida `.claude-plugin/marketplace.json`, versión en `AGENTS.md`, frontmatter de los 3 agentes y sintaxis Python (`ast.parse`); `hooks/README.md` corrige las rutas `/hooks/*.py` y `hooks/revisar_secretos_commit.py` soporta `git -C <dir> commit` sin fallar abierto.
- **Auditoría más rigurosa y sin bucles:** `agents/auditor.md` resuelve disputas con evidencia, prohíbe inventar métodos/mutantes y exige `DEFECTUOSO` con doble prueba objetiva; `agents/ejecutor.md` prohíbe rellenar, recortar o ampliar alcance y reproduce hallazgos antes de corregir; `templates/auditoria.md` evoluciona a bitácora acumulada multi-ronda con veredicto global limpio (`APROBADO | RECHAZADO`).
- **Criterios blindados y contención al tope:** método cerrado y cotejo contra dato externo, criterio de completitud `P1..Pn`, pre-vuelo ejecutable obligatorio en `Multi-flujo`, clases `producto | control | apoyo` (con sección dedicada a herramientas de control en `profiles/software.md`), pre-corrida de regresión sin gastar ronda, disputa exprés sin consumir ronda, clasificación `(a)/(b)` al tope con derivado único de 1 ronda y árbitro doble opt-in.
- **Verificación real por tipo y perfiles accionables:** nueva guía [`references/verificacion-por-tipo.md`](references/verificacion-por-tipo.md) (12 tipos), criterios de partida con método cerrado en los 5 `profiles/*.md` y nueva utilidad opt-in multiplataforma [`tools/verificar_office.py`](tools/README.md) (stdlib Python 3 + fallback LibreOffice + puente COM opcional solo en Windows).
- **Bahía externa y PII en origen:** copia de despacho de `ENCARGO.md` e inventario SHA-256 ampliado guardados fuera de la bahía, exclusión de `_borrador/`, escalada al host tras 2 fallos, delegación en tarea suelta con mini contrato, pregunta única `Delegable` y minimización de PII en conectores.
- **6 escenarios de prueba nuevos** (`E-21` a `E-26`).

Detalle completo en el [CHANGELOG](CHANGELOG.md).

---

## Instalación

### Claude Code

Dentro de Claude Code:

```text
/plugin marketplace add ganorman/race-control
/plugin install race-control@race-control
```

O desde la terminal:

```bash
claude plugin marketplace add ganorman/race-control
claude plugin install race-control@race-control
```

**Actualizar** a la última versión (después, abre una sesión nueva para que cargue los cambios):

```bash
claude plugin marketplace update race-control
claude plugin update race-control@race-control
```

### Otras plataformas

Cada adaptador explica cómo cargar el plugin y qué capacidades son nativas: [Antigravity / Gemini](adapters/antigravity.md), [OpenAI Codex](adapters/codex.md), [OpenCode](adapters/opencode.md) y [Manus AI](adapters/manus.md). Resumen en [la matriz de plataformas](adapters/matriz-plataformas.md).

---

## Cómo se usa

Pide el trabajo con normalidad o invoca el orquestador (en Claude Code, `/race-control:race-control`). El flujo se adapta al tamaño de la tarea:

1. **Triage:** `Directo` (sin archivos de control), `Estándar` (contrato breve y auditoría) o `Multi-flujo` (flujo completo con estado en disco).
2. **Contrato:** instrucciones clave literales, frontera de lo que no se hace, criterios binarios `PASA | NO PASA` y, en `Multi-flujo`, formatos y reglas compartidas con ID.
3. **Aprobación única:** apruebas una vez y el trabajo corre de corrido. Solo se detiene ante una acción irreversible, un envío externo sensible, una ruptura del plan o un encargo fuera de alcance.
4. **Delegación:** subagentes nativos, sesiones paralelas del host o bahía aislada para otra IA, con superficies de escritura disjuntas.
5. **Auditoría independiente:** un auditor nuevo en contexto limpio por ronda, máximo 3 rondas, sobre el artefacto real.
6. **Cierre:** rutas exactas, resumen de verificación y lista corta para tu revisión. Opcionalmente, retrospectiva con `aprender`.

Ejemplo trabajado: [proyecto mixto con documento operativo y script de validación](examples/proyecto-mixto.md).

---

## Arquitectura en 4 capas

1. **Núcleo universal (`skills/`, `agents/`, `templates/`):** 100 % Markdown, cero dependencias obligatorias, neutral de plataforma y de sistema operativo.
2. **Adaptadores de plataforma (`adapters/`):** guías ligeras y manifiestos nativos para **Google Antigravity / Gemini**, **Claude Code**, **OpenAI Codex**, **OpenCode** y **Manus AI**.
3. **Módulos opcionales (`modules/`):** apagados por defecto (*opt-in*). Actívalos solo cuando los necesites: control de cuota o presupuesto, bahía manual aislada, revisión profunda previa y seguridad o saneamiento de contenido externo.
4. **Perfiles de dominio (`profiles/`):** guías bajo demanda según el entregable (`software`, `investigacion`, `documentos-oficina`, `propuestas`, `operaciones-sop`), complementadas por [verificación por tipo](references/verificacion-por-tipo.md) y utilidades opt-in en [`tools/`](tools/README.md).

---

## Las 7 skills del plugin

| Skill | Propósito | Cuándo usarla |
|---|---|---|
| [`race-control`](skills/race-control/SKILL.md) | **Orquestador principal.** Triage proporcional, revisión del estado vivo, contrato único, estado en disco, recuperación (incluido el límite de uso) y cierre. | Flujo completo de cualquier proyecto o tarea compleja. |
| [`auditar`](skills/auditar/SKILL.md) | **Verificación independiente.** Contexto limpio, criterios binarios, modo de verificación logrado, escapes anti-bucle y autorreparación monótona. | Al validar entregables o, de forma independiente, sobre cualquier archivo o cambio. |
| [`delegar`](skills/delegar/SKILL.md) | **Delegación en 3 vías:** subagentes nativos, sesiones paralelas del host (carril 1b) y bahía aislada externa con saneamiento `trust: unreviewed`. | Al repartir trabajo en paralelo o enviar un encargo a otra IA. |
| [`explorar`](skills/explorar/SKILL.md) | **Investigación y diseño previo.** Búsqueda primero, pre-vuelo de canales, recuperación iterativa (máx. 3 ciclos) y lista blanca de cambios. | Antes de construir cuando hay incertidumbre técnica o documental. |
| [`consejo`](skills/consejo/SKILL.md) | **Decisión de 4 voces.** *Arquitecto*, *Escéptico*, *Pragmático* y *Crítico*, con postura previa anti-anclaje. | Ante disyuntivas arquitectónicas o estratégicas ambiguas. |
| [`aprender`](skills/aprender/SKILL.md) | **Retrospectiva controlada.** Extrae patrones al cierre (`guardar \| mejorar \| absorber \| descartar`) y promueve a tu configuración solo con tu aprobación. | Al terminar trabajos medianos o grandes, o tras incidencias relevantes. |
| [`selector-modelo`](skills/selector-modelo/SKILL.md) | **Selector multiplataforma de modelo y esfuerzo.** Recomienda plataforma, modelo y esfuerzo, y genera el prompt autosuficiente. | Antes de lanzar tareas pesadas, elegir proveedor o repartir trabajo en bahías externas. |

## Los 3 agentes

| Agente | Rol | Herramientas |
|---|---|---|
| [`ejecutor`](agents/ejecutor.md) | Trabaja un encargo acotado respetando fronteras, pruebas y entrega concisa. Modelo y esfuerzo parametrizables. | Todas las del host |
| [`auditor`](agents/auditor.md) | Verificación independiente en contexto limpio, sin elogios y con escapes claros. | `Read, Grep, Glob, Bash` (Bash para ejecutar pruebas) |
| [`lector`](agents/lector.md) | Lectura previa de planes y contratos con tres lentes: simplicidad, paráfrasis ingenua y poda. | `Read, Grep, Glob` |

---

## Compatibilidad multiplataforma

- **Google Antigravity / Gemini:** [adaptador](adapters/antigravity.md) (subagentes y enjambres nativos, niveles `thinking_level`, lanzador para bahías manuales).
- **Claude Code:** [adaptador](adapters/claude-code.md) + manifiestos [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) y [`marketplace.json`](.claude-plugin/marketplace.json) + [hooks opcionales](hooks/README.md). Incluye sesiones de la app de escritorio y el campo `tools` de los agentes.
- **OpenAI Codex:** [adaptador](adapters/codex.md) + manifiesto [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json).
- **OpenCode:** [adaptador](adapters/opencode.md).
- **Manus AI:** [adaptador](adapters/manus.md).
- **Estándar abierto (`agent-plugins.org`):** [`plugin.json`](plugin.json).

---

## Personalización sin tocar el plugin

Si quieres aplicar reglas personales (idioma fijo, guía de marca, reglas de formato, preferencias de presupuesto o catálogo propio de cuentas), copia [la plantilla de configuración de usuario](templates/config-usuario.ejemplo.md) fuera del repositorio (por ejemplo `~/.race-control.md` o `.race-control.md` en tu proyecto). El plugin la leerá si existe, sin comprometer su portabilidad.

---

## Validación del repositorio

```bash
python tests/validar_plugin.py
```

Verifica:
- la coherencia de versiones (`2.2.0`) y la validez JSON de los manifiestos (incluido `marketplace.json`);
- el frontmatter de las 7 skills y los 3 agentes, más la lista blanca exacta de `tools` del auditor y del lector;
- los límites de bytes y líneas de cada skill y la sintaxis Python (`ast.parse`) de `hooks/`, `tools/` y `tests/`;
- que todos los enlaces internos funcionen;
- que no haya rutas locales ni datos privados (patrones genéricos + blocklist local opcional gitignored).

Los escenarios de cumplimiento (`E-01` a `E-26`) están en [los escenarios de prueba](tests/escenarios.md).

---

## Contribuir y licencia

Las reglas para proponer cambios están en [CONTRIBUTING.md](CONTRIBUTING.md) y las invariantes de mantenimiento en [AGENTS.md](AGENTS.md). Licencia [MIT](LICENSE).
