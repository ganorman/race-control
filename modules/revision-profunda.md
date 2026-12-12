# Módulo Opt-In: Revisión Profunda (Pre-vuelo, Lectores, Poda y Deriva)

> **Estado por defecto: APAGADO.** Actívalo bajo demanda en proyectos críticos, complejos (`Multi-flujo` de alto riesgo) o cuando mantengas documentación viva de largo plazo.

## 1. Pre-vuelo ejecutable de criterios (antes de aprobar)
- Ejecuta **una vez** el método de verificación de cada criterio con las herramientas reales del auditor antes de pedir la aprobación del contrato (`Pre-vuelo: C1 ✔ · C2 ✘ → ajustar`). Elimina criterios imposibles desde el minuto cero.

## 2. Lectores de plan en contexto limpio (pre-construcción)
Invoca [el agente lector](../agents/lector.md) antes de ejecutar el plan:
- **En nivel Estándar crítico:** 1 lector con lente `simplicidad`.
- **En nivel Multi-flujo alto riesgo:** hasta 3 lectores en paralelo (`simplicidad`, `paráfrasis-ingenua` y `crítico-poda`).

## 3. Zoom-out de poda tras rondas de revisión
- Si un documento o especificación atravesó ≥2 rondas de correcciones, ejecuta una pasada corta de [lector (`crítico-poda`)](../agents/lector.md) para detectar y recortar párrafos defensivos o complejidad añadida solo para "contentar al revisor".

## 4. Informe de deriva (documentación viva vs realidad)
- Bajo demanda, compara documentos operativos/arquitectónicos contra el código o práctica actual y clasifica cada diferencia con cita verificable (`Doc: ruta:línea` vs `Realidad: ruta:línea`):
  - `Falta implementar` · `Desviación intencional` (con decisión registrada) · `Desviación sin explicar`.
