# Encargo `E0x` — Paquete de Delegación

- **Plataforma / Modelo / Esfuerzo recomendado:** `<ej. Codex · GPT-6.3 Astra · high>`
- **Ejes:** Ejecución `<paralela | secuencial>` · Verificación `<estándar | estricta>`
- **Superficie de escritura exclusiva:** `<ruta(s) o bahia/salida/>` (prohibido editar fuera de aquí)

## Prompt autosuficiente

```text
GUARDIA DE CARPETA (si aplica bahía local): Verifica primero tu carpeta actual. Si no coincide exactamente con "<ruta_esperada>", detente sin crear ni editar archivos.

ROL: <quién eres>
CONTEXTO: <datos clave suficientes; nada implícito>
TAREA: <pasos concretos>
ENTRADAS: <rutas de solo lectura en entrada/ o repo>
RESTRICCIONES: <idioma, formato, prohibido inventar datos, prohibido modificar fuera de salida/>
REGLAS COMPARTIDAS: <cita por ID (F1, F2, D1…) las del contrato; no las reescribas ni las parafrasees. Si una regla falta o se contradice, detente e informa>
ENTREGABLE: <archivos exactos en salida/ + RETORNO.md siguiendo los 8 puntos de retorno>
CRITERIO DE CALIDAD:
- C1: <criterio binario verificable>
- C2: <criterio binario verificable>
```
