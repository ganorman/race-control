---
name: "consejo"
description: "Consejo de 4 voces independientes (Arquitecto, Escéptico, Pragmático, Crítico) con postura previa anti-anclaje para resolver decisiones ambiguas de alto impacto."
---

# Consejo — Decisión de 4 Voces

Skill bajo demanda para disyuntivas de arquitectura, alcance, producto o estrategia donde no existe una respuesta obvia y conviene contrastar perspectivas antes de comprometer recursos.

## 1. Cuándo invocarla

- Hay 2 o más alternativas reales con compromisos difíciles (*tradeoffs*).
- El costo de elegir mal es alto o difícil de revertir.
- No la uses para tareas triviales ni para sustituir una búsqueda factual en [`explorar`](skills/explorar/SKILL.md).

## 2. Protocolo en 5 pasos (con barrera anti-anclaje)

1. **Encuadre neutral del dilema:** resume en ≤10 líneas el problema, restricciones reales, supuestos `[UNVERIFIED]` y criterios de decisión (sin insinuar cuál prefieres).
2. **Postura inicial previa del Arquitecto (obligatoria antes de leer a los demás):**
   - Escribe la posición del **Arquitecto** (*diseño óptimo, mantenibilidad, coherencia estructural y condiciones de fallo*) **antes** de invocar o consultar las otras 3 voces. Esto evita el sesgo de anclaje.
3. **3 voces independientes en paralelo y contexto limpio** (cuando el host soporte subagentes; si no, declara modo simulado secuencial con separación estricta):
   - **Escéptico:** busca puntos ciegos, fallos silenciosos, suposiciones falsas y riesgos de operación/seguridad.
   - **Pragmático:** optimiza velocidad de entrega, simplicidad (*YAGNI*), costo de mantenimiento y reutilización de lo ya existente.
   - **Crítico (abogado del usuario/negocio):** cuestiona si el problema está bien planteado, compara contra "no construir nada" y señala costos ocultos o fricción de uso.
4. **Reglas anti-complacencia para todas las voces:**
   - Prohibidos elogios vacíos o suavizar defectos reales.
   - Todo argumento fuerte debe incluir qué evidencia o condición lo invalidaría.
5. **Síntesis y decisión del usuario:**
   - Presenta máximo **3 opciones concretas sin sesgo**, con ventajas, riesgos y **condición de fallo** de cada una.
   - Si una opción domina objetivamente por evidencia verificada, indícalo con hechos; si hay empate de prioridades (velocidad vs rigor, costo vs autonomía), **el usuario decide** sin forzar una respuesta automática.
