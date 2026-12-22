# Bitácora de Auditoría (`<ID o entregable>`)

- **Artefacto(s) auditado(s):** `<rutas>`
- **Clase:** `producto | control | apoyo`
- **Independencia:** `Contexto limpio` | `AUDITORÍA NO INDEPENDIENTE`
- **Modo de verificación logrado:** `ejecutado | renderizado | captura | solo-código | lectura-estática`
- **Aceptación en destino:** `VERIFICADO | FALLIDO | NO EJECUTADO | NO APLICA`
- **Rondas ejecutadas / tope:** `<X/3 o X/2 en control>`
- **Veredicto global actual:** `APROBADO | RECHAZADO`

## Ronda 1

| Criterio | Veredicto (`PASA \| NO PASA \| NO VERIFICABLE \| DEFECTUOSO`) | Evidencia exacta (`archivo:línea` o salida real) | Salida / Estado (`CORREGIR \| DISPUTAR \| ESCALAR \| DESCARTAR` · `Settled/Fixed`) |
|---|---|---|---|
| `C1` | `<veredicto>` | `<cita comprobable>` | `<acción>` |

### Hallazgos priorizados (defectos primero)
1. **[Bloqueante / Mayor / Menor]** `<ubicación exacta, qué hay, qué debe haber y qué falta para pasar>`

### Fallos de ronda anterior (desde Ronda 2)
- `<ID: corregido | persiste (evidencia)>`

### Observaciones fuera del listón (no bloquean)
- `<observación o contenido desaparecido>`

## Disputas (resueltas por auditor nuevo o disputa exprés)
- `<ID · postura ejecutor · evidencia abrible · resolución auditor>`

## Escalados, Defectuosos y Oscilaciones (decisión humana — primero en cierre)
- `<ID · tipo (ESCALADO | DEFECTUOSO | OSCILACIÓN) · evidencia / lecturas opuestas · qué decide el usuario>`

## Exclusiones `Settled` (no reabrir en siguientes rondas)
- `<ID / tema · motivo verificable>`

## Pendientes al tope (si aplica)
- **Costo acumulado:** `<rondas · tiempo/cuota estimada>`
- **Clase (a) bloquean el producto:** `<lista y 3 opciones: aceptar con salvaguarda | 1 encargo derivado (1 ronda) | replanificar>`
- **Clase (b) aceptados / no bloquean:** `<lista>`
