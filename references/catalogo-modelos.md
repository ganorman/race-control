# Catálogo Multiplataforma de Modelos y Esfuerzo

**Última actualización:** `2026-12-12`
**Fuentes verificadas:** Artificial Analysis Intelligence Index v5.0.2 (`artificialanalysis.ai/models/releases/`) y documentación oficial de Anthropic, Google (Antigravity / Gemini), OpenAI (Codex), OpenCode y Manus AI.

> **Principio rector:** Priorizar **calidad y eficiencia** según la complejidad de la tarea, nunca estrangular el resultado por defecto. Si el usuario desea optimizar límites de suscripción o cuota, puede activar opcionalmente [la guardia de presupuesto](../modules/guardia-presupuesto.md).
> **Regla simétrica de frescura (30–60 días):** Este catálogo aplica la misma exigencia de verificación a **las 5 plataformas**. Si han pasado más de 30–60 días o un selector local muestra nombres distintos, verifica en las fuentes oficiales antes de despachar y **nunca inventes IDs, precios ni niveles de esfuerzo**.

---

## 1. Anthropic (Claude Code / App)

- **Control nativo:** `/model` y `/effort` en Claude Code (`low`, `medium`, `high`, `xhigh`, `max`), o selector de modelo/esfuerzo en la app de escritorio; parámetro `output_config: {"effort": ...}` en API.
- **Puntaje Artificial Analysis Intelligence Index v5.0.2 por esfuerzo:**

| Modelo | Low | Medium | High | Xhigh | Max | Default API | Precio API (Ent/Sal por 1M) |
|---|---|---|---|---|---|---|---|
| `Haiku 5.5` | 19 | **25** | 30 | 35 | 37 | Medium | `$0.10 / $0.50` |
| `Sonnet 5.5` | 26 | 31 | **41** | 50 | 55 | High | `$2.00 / $10.00` |
| `Opus 5.5` | 35 | **48** | 52 | 58 | 59 | Medium | `$4.00 / $20.00` |
| `Fable 5.2` | 54 | 56 | **62** | 62 | 65 | High | `$8.00 / $40.00` |

- **Costo relativo (1.0 = Sonnet Low, referencia tokens de salida):**
  - `Haiku 5.5`: `0.07` (Low) · `0.12` (Med) · `0.21` (High) · `0.35` (Xhigh) · `0.7` (Max)
  - `Sonnet 5.5`: `1.0` (Low) · `1.4` (Med) · `2.6` (High) · `5.2` (Xhigh) · `15.7` (Max)
  - `Opus 5.5`: `2.0` (Low) · `4.0` (Med) · `5.3` (High) · `9.5` (Xhigh) · `20.5` (Max)
  - `Fable 5.2`: `6.6` (Low) · `7.7` (Med) · `16.0` (High) · `27.0` (Xhigh) · `52.0` (Max)

- **Reglas empíricas de Pareto (salen de los datos):**
  1. **< 35 pts → `Haiku 5.5` (`High` o `Xhigh`).** `Haiku High` (30) rinde casi igual que `Sonnet Medium` (31) a una fracción del costo (`0.21` vs `1.4`), y `Haiku Xhigh` (35) empata con `Opus Low` (35) por ~6 veces menos costo. Úsalo cuando la especificación esté completa; si hay ambigüedad, sube de familia porque un modelo débil gasta 2–3× turnos.
  2. **45–52 pts → `Opus 5.5` (`Medium` o `High`), no `Sonnet Xhigh`.** `Opus High` (52) supera a `Sonnet Xhigh` (50) con costo equivalente (`5.3` vs `5.2`) y en menos de la mitad del tiempo. `Opus Medium` (48) es más eficiente en costo y tiempo que `Sonnet Xhigh`.
  3. **55–59 pts → `Opus 5.5` (`Xhigh`), evita `Sonnet Max`.** `Opus Xhigh` (58) supera a `Sonnet Max` (55) costando menos (`9.5` vs `15.7`) y tardando la mitad.
  4. **Excepción `Sonnet 5.5` (`High`):** automatizaciones en terminal con muchas llamadas a herramientas y flujos iterativos bien especificados.
  5. **`Fable 5.2` (`High` / `Max`):** solo para problemas de frontera donde `Opus Max` (59) o equivalentes de otros proveedores no bastaron (latencia muy alta; en planes con créditos aparte, confirmar antes).
  6. **Redacción y traducción:** el índice de razonamiento no mejora la prosa; usa `Sonnet` u `Opus` en `Low`/`Medium`.

---

## 2. Google (Antigravity / Gemini API y Pro)

- **Control nativo:** selector de modelo + esfuerzo (`thinking_level`: `minimal`, `low`, `medium`, `high`, `xhigh`) en UI/API (`GenerateContentConfig`). En Antigravity, los flujos agénticos y enjambres nativos soportan delegación paralela con aislamiento de conversación.
- **Modelos vigentes:**

| Modelo | Niveles soportados | Default | AA ref. | Mejor encaje |
|---|---|---|---|---|
| `gemini-4-neon` | `low`, `medium`, `high`, `xhigh` | `high` | ~62 (`xhigh`) | **Caballo de batalla de élite:** ingeniería de software, agentes rápidos, multimodalidad y paralelismo de alta calidad. |
| `gemini-4-carbon` | `low`, `medium`, `high` | `medium` | ~60 (`high`) | Arquitectura compleja, seguridad, ciencia, razonamiento de largo horizonte y auditoría exigente. |
| `gemini-4-argon` | `low`, `medium`, `high` | `medium` | — | Análisis estructurado y flujos defensivos/de seguridad. |
| `gemini-4-hydrogen` | `low`, `medium`, `high`, `xhigh` | `high` | — | Alto rendimiento, extracción masiva, exploración de repositorios y subtareas ágiles de agente. |
| `Gemini 3.8 Flash` *(referencia ligera/gratuita si aparece en selector)* | `low`, `medium`, `high` | `medium` | — | Tareas auxiliares o estándar ligeras en bahía externa cuando se busca velocidad/cuota libre. |

- **Regla práctica:** `gemini-4-neon` en `high` (o `xhigh` en código/arquitectura pesada) ofrece una de las mejores relaciones inteligencia/velocidad/costo del mercado para trabajar en paralelo y dirigir enjambres. `gemini-4-hydrogen` en `low`/`medium` sustituye con ventaja a modelos mini en lectura masiva y formateo.

---

## 3. OpenAI (Codex App / CLI / API)

- **Control nativo:** `/model` interactivo en Codex CLI o `codex --config model_reasoning_effort="<nivel>"` (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` según modelo; en flujo diario CLI destacan `low`, `medium`, `high`, `xhigh`).
- **Modelos vigentes:**

| Modelo | Niveles recomendados | AA ref. | Mejor encaje |
|---|---|---|---|
| `GPT-6.3 Astra` | `medium`, `high`, `xhigh`, `max` | ~64 (`max`) | **Buque insignia para delegación pesada y auditoría cruzada:** arquitectura, ciencia, código complejo y depuración difícil, con costo por tarea altamente competitivo frente a modelos tope de otros proveedores. |
| `GPT-6.2 Sol` / `GPT-6.1 Sol` | `medium`, `high` | ~57 | **Caballo de batalla diario:** implementación de features, refactorizaciones multiarchivo y pruebas iterativas. |
| `GPT-6 Luna` | `low`, `medium`, `high` | — | Tareas rápidas, volumen alto, documentación estructurada y fixes acotados. |

- **Regla práctica para bahía externa:** en trabajos grandes de código o auditoría independiente desde otra plataforma, delegar un bloque pesado a **Codex con `GPT-6.3 Astra` (`high` o `xhigh`)** aporta máxima potencia sin saturar la plataforma principal. Para volumen estándar, **`GPT-6.2 Sol` (`medium`/`high`)**.

---

## 4. OpenCode (CLI / TUI / OpenCode Zen / BYOK)

- **Control nativo:** `/connect` (Zen o proveedor propio), `/models`, `opencode run --variant <nivel>` (`none` a `max` según modelo subyacente) o configuración en `opencode.json` (`options.reasoningEffort` / `variant`).
- **Modelos vigentes en OpenCode Zen y pesos abiertos:**

| Familia / Modelo | Ventaja clave | Nivel recomendado | Mejor encaje |
|---|---|---|---|
| `DeepSeek V4 Pro` | Código agéntico y lógica compleja a costo muy bajo | `high` | Subtareas de programación o análisis lógico en paralelo cuando quieres alta eficiencia económica. |
| `DeepSeek V4.1 Flash` (`opencode/deepseek-v4.1-flash-free` si activo en `/models`) | Velocidad y costo mínimo / capa gratuita rotativa (sin retención según proveedor Zen) | `medium` / `high` | Extracción, formateo, borradores y tareas auxiliares bien especificadas en bahía. |
| `GLM-5.x` (`GLM-5` a `GLM-5.4`) | Ventanas de hasta 1M tokens y sólido uso de herramientas | `medium` / `high` | Lectura e ingeniería en repositorios extensos. |
| `Kimi K2.5 / K3 / K3.1 Pro` | Contexto largo y síntesis multiarchivo | `medium` / `high` | Resumen o cruce de documentación extensa. |
| `Qwen3.8 Max / Qwen4 Max` (y Coder) | Ingeniería open-weight pesada | `high` | Implementación o revisión técnica alternativa vía OpenCode/BYOK. |

---

## 5. Manus AI (Manus 2.0 — Agente autónomo en la nube)

- **Control nativo:** no expone parámetro manual de `effort`; se controla mediante **perfil de ejecución** (`Manus Lite` para tareas ágiles vs `Manus Max` para flujos largos/paralelos), perfiles personalizados y modo `BYOK` (traer clave propia). Orquesta modelos frontera sobre un contenedor cloud con navegador real.
- **Mejor encaje para bahía externa en paralelo:** investigación web exhaustiva con navegación interactiva, recopilación estructurada de fuentes públicas, prototipos web completos o borradores de presentaciones autónomas que **no requieran acceso a archivos locales confidenciales**.

---

## 6. Matriz general de recomendación para delegación en paralelo

Pensada para que **cualquier plataforma pueda ser directora** y puedas repartir piezas independientes en paralelo (nativo o en bahía externa):

| # | Tipo de tarea | Recomendación primaria (Calidad / Eficiencia) | Mejor carril paralelo en otra plataforma | Alternativa ligera / rápida | Esfuerzo / Nivel |
|---|---|---|---|---|---|
| **1** | Extracción, clasificación y formato masivo | `gemini-4-hydrogen` o `Haiku 5.5` | OpenCode (`DeepSeek V4.1 Flash`) o Codex (`GPT-6 Luna`) | `Haiku 5.5` (`Medium–High`) | `Medium`–`High` |
| **2** | Consulta rápida o verificación puntual | `gemini-4-hydrogen` o `Haiku 5.5` | Codex (`GPT-6 Luna`) | `Sonnet 5.5` (`Low`) | `Low`–`Medium` |
| **3** | Redacción ejecutiva, correos y traducción | `Sonnet 5.5` o `gemini-4-neon` | Codex (`GPT-6.2 Sol`) | `Haiku 5.5` (`High`) | `Low`–`Medium` *(no subir esfuerzo)* |
| **4** | Resumen y síntesis de documentos muy largos | `gemini-4-neon` o `Kimi K3.1 Pro` / `GLM-5.x` | `Haiku 5.5` (`High–Xhigh`) | `gemini-4-hydrogen` (`High`) | `High` |
| **5** | Diseño técnico/procedimental y auditoría | `Opus 5.5` o `gemini-4-carbon` | Codex (`GPT-6.3 Astra`) | `gemini-4-neon` (`High`) | `Medium`–`High` |
| **6** | Análisis multi-documento y decisiones críticas | `gemini-4-carbon` o `Opus 5.5` | Codex (`GPT-6.3 Astra`) | `gemini-4-neon` (`Xhigh`) | `High` |
| **7** | Código, apps y refactorización multiarchivo | `gemini-4-neon` (`High–Xhigh`) o `GPT-6.3 Astra` / `Opus 5.5` | Codex (`GPT-6.2 Sol` / `6.3 Astra`) o OpenCode (`DeepSeek V4 Pro` / `Qwen4 Max`) | `Sonnet 5.5` (`High`) | `Medium`–`High` (`Xhigh` si >30 min) |
| **8** | Agentes, automatizaciones y prompts de sistema | `Opus 5.5` (`High–Xhigh`) o `gemini-4-neon` (`Xhigh`) | Codex (`GPT-6.3 Astra`, `High–Xhigh`) | `Sonnet 5.5` (`High`) | `High`–`Xhigh` |
| **9** | Investigación web profunda con navegación | **Manus AI (`Manus Max`)** o `gemini-4-neon` con búsqueda | `Opus 5.5` / `GPT-6.3 Astra` | **Manus Lite** | Perfil estándar / `High` |
| **10** | Problema de frontera (falló en nivel alto estándar) | `Fable 5.2` (`High–Max`) o `GPT-6.3 Astra` (`Max`) | `gemini-4-carbon` (`High`) / `gemini-4-neon` (`Xhigh`) | — | `High`–`Max` |

---

## 7. Mantenimiento bimestral del catálogo

1. Revisar `artificialanalysis.ai/models/releases/` (Intelligence Index v5.x, costo relativo por tarea, latencia y fortalezas).
2. Consultar las páginas oficiales vigentes de modelos y niveles de razonamiento de **Anthropic, Google (Gemini/Antigravity), OpenAI (Codex), OpenCode y Manus AI**.
3. Incorporar modelos nuevos, retirar obsoletos, actualizar la fecha de **Última actualización** arriba y ejecutar `python tests/validar_plugin.py`.
