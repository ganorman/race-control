---
name: "selector-modelo"
description: "Ordena un encargo en bruto, recomienda plataforma, modelo y nivel de esfuerzo con datos verificados en todas las plataformas soportadas, genera el prompt autosuficiente y prepara delegación nativa o en bahía paralela."
---

# Selector de Modelo y Esfuerzo (Multiplataforma)

Recibes un encargo en bruto (dictado, notas o idea suelta). Lo ordenas, evalúas complejidad y paralelismo, eliges **plataforma, modelo y esfuerzo óptimos** usando [el catálogo multiplataforma](../../references/catalogo-modelos.md) y entregas el prompt autosuficiente listo para ejecutar o delegar.

> **Prioridad:** calidad y eficiencia primero, sin atarte a un solo proveedor. Si existe una configuración local del usuario (`.race-control.md`) con plataformas habilitadas o [la guardia de presupuesto](../../modules/guardia-presupuesto.md) activa, respétala; si no, optimiza por calidad, tiempo y eficiencia real.

## Flujo en 6 pasos

1. **Leer y aclarar lo mínimo:** si falta un dato que cambia el resultado (entregable, audiencia, archivos o restricción crítica), haz **máximo 3 preguntas en un solo mensaje**. Asume y declara explícitamente lo que sea obvio.
2. **Estructurar el prompt autosuficiente** (quien lo reciba no verá esta conversación):
   ```text
   ROL: <quién debe ser el modelo>
   CONTEXTO: <situación, audiencia, datos clave; nada implícito>
   TAREA: <qué hacer, en pasos si hay más de uno>
   ENTRADAS: <archivos o textos, con ruta o nombre exacto>
   RESTRICCIONES: <idioma, formato, longitud, frontera / qué NO hacer>
   ENTREGABLE: <formato exacto de salida>
   CRITERIO DE CALIDAD: <criterios binarios PASA / NO PASA>
   ```
   *Regla:* adapta el idioma al del usuario; conserva todas sus condiciones sin inventar requisitos ni datos.
3. **Clasificar tipo de tarea y oportunidad de paralelismo:** usa la matriz de [el catálogo multiplataforma](../../references/catalogo-modelos.md). Si mezcla trabajo rutinario/extracción y trabajo crítico/arquitectura, propón **dividirlo** en piezas independientes para correr en paralelo.
4. **Elegir Plataforma · Modelo · Esfuerzo:**
   - Selecciona la recomendación primaria por **calidad/eficiencia** (y verifica que [el catálogo](../../references/catalogo-modelos.md) no supere 60 días sin actualizar; si está vencido o el selector local difiere, verifica en línea antes de prometer un ID).
   - Propón una **opción de delegación paralela** en otra plataforma/bahía (Antigravity/Gemini, Codex, Claude Code, OpenCode o Manus) para trabajos grandes que convenga repartir fuera de la sesión actual.
   - Propón una **alternativa rápida/ligera** indicando claramente qué se gana y qué se arriesga.
5. **Entregar en este orden:**
   - **Recomendación:** `Plataforma · Modelo · Esfuerzo` + 1 línea de motivo (puntaje/fortaleza y eficiencia).
   - **Opción paralela / alternativa:** dónde delegar si es un bloque grande + alternativa ligera.
   - **Prompt autosuficiente** en un bloque de código listo para copiar.
   - **Cómo aplicarlo:** comando o selector exacto (`Antigravity`: selector + `thinking_level`; `Claude Code`: `/model` y `/effort`; `Codex`: `/model` o `--config model_reasoning_effort="..."`; `OpenCode`: `/models` o `--variant`; `Manus`: perfil `Lite/Max`).
6. **Confirmar antes de despachar:** pregunta si lo ejecutas mediante subagente nativo en el host actual o si preparas el paquete de bahía externa con [`delegar`](../delegar/SKILL.md). Nunca despaches trabajo pesado o con costo adicional sin confirmación explícita.
