---
name: "auditar"
description: "Auditoría independiente sobre artefactos reales con contexto limpio, criterios binarios cerrados, modo de verificación logrado, escapes anti-bucle y autorreparación monótona."
---

# Auditar — Verificación Independiente

Skill autónoma (invocable desde `race-control` o directamente sobre cualquier archivo, cambio de código o entregable). Su misión es derrotar la autoaprobación complaciente validando siempre el **artefacto real**.

## 1. Preparación obligatoria (antes de invocar al auditor)

1. **Criterios binarios cerrados:** confirma la lista de criterios `PASA | NO PASA` (máx. 12 recomendados; si el usuario no entregó lista, redacta una breve y explícita antes de revisar). Si hay datos externos sin comprobar, márcalos `[UNVERIFIED]`.
2. **Pre-verificación real:**
   - **En código:** ejecuta pruebas, linters y compilación antes de auditar; fija la línea base de cambios (`git diff <base>` + archivos nuevos sin rastrear) sin alterar el staging del usuario.
   - **En documentos / datos / SOPs:** carga el perfil aplicable en `profiles/` y verifica el archivo real (render, fórmulas, enlaces o estructura).
3. **Frontera de confianza:** si el artefacto proviene de una IA externa o contiene fuentes web, aplica primero [seguridad externa](../../modules/seguridad-externa.md) (`trust: unreviewed`).

## 2. Ejecución independiente (contexto limpio)

1. Lanza [el agente auditor](../../agents/auditor.md) en un subagente limpio (sin el razonamiento del autor ni historial de construcción; en Claude Code u otros hosts que lo soporten, excluye instrucciones de proyecto si el adaptador lo indica).
2. **Regla fail-closed:**
   - Si el subagente falla, reintenta una vez; si vuelve a fallar, registra **`no ejecutado`** (jamás lo cuentes como aprobado).
   - Si la plataforma actual no soporta subagentes con contexto limpio, declara obligatoriamente el banner **`AUDITORÍA NO INDEPENDIENTE`** al inicio del informe (o sugiere ejecutar la auditoría en otra plataforma que sí los soporte).
3. El auditor verifica cada criterio contra el artefacto real usando [la plantilla de auditoría](../../templates/auditoria.md) y emite:
   - **Veredicto por criterio:** `PASA | NO PASA | NO VERIFICABLE` (cualquier `NO VERIFICABLE` bloquea la aceptación salvo revisión humana explícita).
   - **Modo de verificación logrado:** `ejecutado | renderizado | captura | solo-código | lectura-estática` (prohibido presentar lectura de código como prueba viva).
   - **Aceptación en destino:** `VERIFICADO | FALLIDO | NO EJECUTADO | NO APLICA` (distinta de las pruebas locales).

## 3. Resolución de hallazgos, escapes y anti-bucle

1. **4 salidas explícitas ante cada hallazgo:**
   - `CORREGIR`: fallo real; vuelve al ejecutor con lista acotada (corregir ≠ rellenar el texto ni debilitar o borrar pruebas/aserciones).
   - `DISPUTAR`: solo válido con **evidencia verificable** (ruta, línea, salida real). Queda registrado como `Settled` si el desacuerdo queda cerrado para no reabrirlo en la siguiente ronda.
   - `ESCALAR`: la verificación requiere evidencia fuera del archivo o decisión del usuario.
   - `DESCARTAR`: hallazgo menor no bloqueante aceptado explícitamente.
2. **Memoria `Settled` vs `Fixed`:** los hallazgos `Settled` (disputa aceptada o riesgo asumido) no se reabren en rondas posteriores; los marcados como **`Fixed`** nunca se cierran por confianza y se re-verifican (si reaparecen, indican regresión).
3. **Escapes sin romper el contrato:**
   - `DEFECTUOSO`: el criterio es ambiguo, imposible o contradictorio con la realidad.
   - `OSCILACIÓN`: arreglar A rompe B de forma cíclica entre rondas.
   - `ESCALADO`: requiere prueba externa inaccesible al auditor.
4. **Tope y autorreparación monótona:** máximo **3 rondas** por defecto (2 en herramientas auxiliares de control). Durante la corrección, si un error se repite, oscila o requiere tocar archivos fuera del alcance aprobado, **detente y escala**. Tras 2 rondas fallidas en un mismo criterio, cambia de enfoque o sube de modelo/esfuerzo con [`selector-modelo`](../selector-modelo/SKILL.md).
