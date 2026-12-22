# Módulo Opt-In: Revisión Profunda (Pre-vuelo, Lectores, Poda, Deriva y Árbitro Doble)

> **Estado:** el **pre-vuelo ejecutable (§1)** es obligatorio por defecto en `Multi-flujo` (y opcional en `Estándar`). Los lectores (§2), poda (§3), deriva (§4) y árbitro doble (§5) permanecen **apagados por defecto (*opt-in*)** y se activan solo en proyectos críticos o de alto riesgo.

## 1. Pre-vuelo ejecutable de criterios (antes de aprobar)
- Ejecuta **una vez** el método de verificación de cada criterio con las herramientas reales del auditor antes de pedir la aprobación del contrato (`Pre-vuelo: C1 ✔ · C2 ✘ → ajustar`). Elimina criterios imposibles o sin herramienta disponible desde el minuto cero.
- En `Multi-flujo`, repite el pre-vuelo al añadir criterios específicos a un encargo individual después de la aprobación.

## 2. Lectores de plan en contexto limpio (pre-construcción)
Invoca [el agente lector](../agents/lector.md) antes de ejecutar el plan:
- **En nivel Estándar crítico:** 1 lector con lente `simplicidad`.
- **En nivel Multi-flujo alto riesgo:** hasta 3 lectores en paralelo (`simplicidad`, `paráfrasis-ingenua` y `crítico-poda`).

## 3. Zoom-out de poda tras rondas de revisión
- Si un documento o especificación atravesó ≥2 rondas de correcciones, ejecuta una pasada corta de [lector (`crítico-poda`)](../agents/lector.md) para detectar y recortar párrafos defensivos o complejidad añadida solo para "contentar al revisor".

## 4. Informe de deriva (documentación viva vs realidad)
- Bajo demanda, compara documentos operativos/arquitectónicos contra el código o práctica actual y clasifica cada diferencia con cita verificable (`Doc: ruta:línea` vs `Realidad: ruta:línea`):
  - `Falta implementar` · `Desviación intencional` (con decisión registrada) · `Desviación sin explicar`.

## 5. Árbitro doble opt-in (entregables irreversibles críticos)
- Úsalo solo cuando el contrato lo pida explícitamente para entregables de altísimo impacto o difíciles de revertir.
- Lanza **dos instancias nuevas e independientes** de [el agente auditor](../agents/auditor.md) en la misma ronda, sin que ninguna vea el informe de la otra.
- Un criterio obtiene `PASA` únicamente si **ambos** auditores lo aprueban; cuenta como **1 ronda** del presupuesto.
