---
name: "explorar"
description: "Investigación previa, búsqueda estructurada, validación de supuestos y diseño de implementación con lista blanca de archivos antes de construir."
---

# Explorar — Investigación y Diseño Previo

Skill para reducir incertidumbre antes de escribir código o redactar entregables complejos. Evita reinventar piezas existentes y previene alucinaciones sobre archivos, APIs o fuentes.

## 1. Paso 0: pre-vuelo de disponibilidad de canales

Antes de buscar o investigar, verifica qué fuentes y herramientas están realmente disponibles en la sesión (repositorio local, búsqueda web, conectores, archivos adjuntos). **Regla dura:** si un canal falla o no está disponible, decláralo explícitamente en el resultado; **jamás reportes "no se encontró nada" cuando un canal no pudo consultarse**.

## 2. Búsqueda primero (matriz de reutilización)

Antes de proponer crear algo nuevo, revisa en orden:
1. Repositorio o carpeta actual (código, plantillas, utilidades y patrones ya existentes).
2. Librerías, estándares o herramientas consolidadas del ecosistema.
3. Documentación oficial verificada.

Clasifica cada pieza en la matriz: **`Adoptar | Extender | Componer | Construir`** (construir desde cero solo si las tres primeras no cubren el caso).

## 3. Recuperación iterativa acotada (máx. 3 ciclos)

Cuando explores un repositorio o corpus grande (directamente o mediante subagente):
1. **Despacha** consulta inicial con términos amplios.
2. **Evalúa** relevancia de lo hallado (escala `0–1`, descartando `<0.2`) y redacta una **lista explícita de brechas**.
3. **Refina** adoptando la terminología exacta encontrada en el proyecto y repite como máximo **3 ciclos**. Si tras 3 ciclos persiste una incógnita, márcala como supuesto sin verificar en lugar de adivinar.

## 4. Higiene de supuestos y diseño accionable

1. **Etiquetado obligatorio:** todo dato, contrato externo, comportamiento de API o restricción no probada directamente lleva la etiqueta **`[UNVERIFIED]`** (pasa a **`[ACK]`** solo tras verificación empírica).
2. **Regla de cero decisiones abiertas:** si el destino es ejecución o implementación, resuelve primero las disyuntivas arquitectónicas (usando [`consejo`](../consejo/SKILL.md) si hay ambigüedad real) para que el ejecutor no improvise.
3. **Lista blanca explícita de escritura:** entrega una tabla exacta de **`Crear | Modificar | Eliminar`** con rutas reales verificadas y cita de símbolos/secciones existentes comprobados (no supuestos).
4. **Revisión profunda opcional:** para proyectos críticos o muy grandes, carga [revisión profunda](../../modules/revision-profunda.md) (lectores en contexto limpio y pre-vuelo de criterios) antes de aprobar.
