---
name: "auditar"
description: "Auditoría independiente sobre artefactos reales con contexto limpio, criterios binarios cerrados, clases de entregable, disputa exprés, escapes anti-bucle y contención al tope."
---

# Auditar — Verificación Independiente

Skill autónoma (invocable desde `race-control` o directamente sobre cualquier archivo, cambio de código o entregable). Su misión es derrotar la autoaprobación complaciente validando siempre el **artefacto real**.

## 1. Preparación obligatoria (antes de invocar al auditor)

1. **Clases y techo de criterios:**
   - **`producto`:** entregable pedido o hacia terceros; techo recomendado **12 criterios** (+ coherencia en `Multi-flujo`), máx. **3 rondas**.
   - **`control`:** script/herramienta que solo verifica al producto; **3–5 casos de aceptación cerrados**, máx. **2 rondas**. Nunca apliques criterios del producto a la herramienta que lo mide ([`software.md`](../../profiles/software.md) §0).
   - **`apoyo`:** documento interno auxiliar; máx. **5 criterios**.
2. **Pre-verificación y pre-corrida sin gastar ronda:**
   - **En código:** corre pruebas, linters y el comando de regresión antes de invocar al auditor; si fallan, devuelve al ejecutor **sin consumir ronda**. Fija la línea base (`git diff <base>` + archivos nuevos sin rastrear) sin alterar el staging.
   - **En documentos / datos / SOPs:** carga el perfil aplicable en `profiles/` y sigue [verificación por tipo](../../references/verificacion-por-tipo.md) (si hay fuentes web, exige copia en `fuentes/LEEME.md`).
3. **Frontera de confianza:** si el artefacto proviene de una IA externa o contiene fuentes web, aplica primero [seguridad externa](../../modules/seguridad-externa.md) (`trust: unreviewed`).

## 2. Ejecución independiente (contexto limpio)

1. Lanza [el agente auditor](../../agents/auditor.md) en un subagente limpio (sin razonamiento del autor ni historial). Desde la **ronda 2**, entrega un **foco** (criterios fallidos + cambios), delega la regresión al comando de regresión cuando exista y fija un tope acotado de alcance/tiempo (si se agota, reporta qué verificó y qué faltó sin desperdiciar ronda). Para entregables irreversibles críticos, evalúa **árbitro doble** ([revisión profunda](../../modules/revision-profunda.md) §5).
2. **Regla fail-closed:** si el subagente falla, reintenta una vez; si vuelve a fallar, registra **`no ejecutado`** (jamás aprobado). Si el host no soporta subagentes limpios, exige banner **`AUDITORÍA NO INDEPENDIENTE`**.
3. El auditor actualiza [la bitácora de auditoría](../../templates/auditoria.md) con `Veredicto global: APROBADO | RECHAZADO`, veredicto por criterio (`PASA | NO PASA | NO VERIFICABLE | DEFECTUOSO`), **modo logrado** (`ejecutado | renderizado | captura | solo-código | lectura-estática`) y **aceptación en destino** (`VERIFICADO | FALLIDO | NO EJECUTADO | NO APLICA`).

## 3. Resolución, escapes y contención al tope

1. **4 salidas explícitas (corregir ≠ rellenar, recortar ni ampliar):**
   - `CORREGIR`: solo arregla los `NO PASA` (no observaciones ni borrar contenido pedido ni debilitar tests).
   - `DISPUTAR`: solo con **evidencia abrible** (ruta, línea, salida real). Si **solo** quedan disputas y el entregable no cambió, lanza un auditor nuevo en **disputa exprés** sin consumir ronda.
   - `ESCALAR`: cuando la prueba es verbal o inaccesible al auditor (nunca disputes lo no abrible) o requiere decisión humana.
   - `DESCARTAR`: observación menor no bloqueante aceptada explícitamente.
2. **Memoria `Settled` vs `Fixed`:** `Settled` no se reabre; `Fixed` siempre se re-verifica.
3. **Escapes fuera del loop (sin consumir rondas ni escalada de modelo; van primero en revisión humana):**
   - `DEFECTUOSO` (solo lo declara el auditor con prueba objetiva de dos lecturas opuestas o imposibilidad).
   - `OSCILACIÓN` (arreglar A rompe B cíclicamente).
   - `ESCALADO` (evidencia externa/verbal fuera del alcance del auditor).
4. **Tope y contención de derivados:** tras 2 fallos seguidos en un criterio, cambia de enfoque o sube de modelo ([`selector-modelo`](../selector-modelo/SKILL.md)). Al llegar al tope de rondas, clasifica cada pendiente en **(a) bloquea el producto** o **(b) no bloquea** (va a *Pendientes aceptados*). Presenta los `(a)` con **costo acumulado** y 3 opciones: aceptar con salvaguarda, **1 encargo derivado** o replanificar. Un derivado exige OK humano, tiene **1 ronda**, cubre solo los `(a)` y **no engendra otro derivado**.
