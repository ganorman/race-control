# Contrato de Trabajo

- **Proyecto / Tarea:** `<nombre corto>`
- **Nivel de triage:** `Estándar | Multi-flujo`
- **Perfil(es) de dominio:** `<software | investigacion | documentos-oficina | propuestas | operaciones-sop>`
- **Director de Carrera:** `<plataforma/modelo actual>`
- **Fecha / Idioma de entrega:** `<YYYY-MM-DD> · <idioma>`

## 1. Instrucciones originales (literales)
- `P1:` `<instrucción literal del usuario>`
- `P2:` `<instrucción literal del usuario>`

## 2. Frontera (qué NO hacer y exclusiones)
- `<exclusión, restricción explícita o máscara de campos PII si aplica un conector>`

## 3. Supuestos sin comprobar (`[UNVERIFIED]`)
- `[UNVERIFIED]` `<supuesto o dato externo pendiente de verificar>`

## 4. Criterios binarios de aceptación (`PASA | NO PASA`)
Preferir cotejo contra **dato externo** antes que contra afirmaciones del propio entregable. Prohibidos métodos abiertos ("cubre todos los casos", "resiste cualquier…"). Techo recomendado: 12 criterios de producto (+ coherencia en `Multi-flujo`).

| ID | Criterio (método cerrado y fuente real) | Clase | Verificación |
|---|---|---|---|
| `C1` | **Completitud:** todo punto `P1..Pn` aparece en el entregable o su ausencia consta en Decisiones | `producto` | `<tabla P# → ubicación o decisión>` |
| `C2` | `<criterio binario verificable>` | `producto \| control \| apoyo` | `<comando / cotejo / render>` |

- **Revisión humana (no bloquea al auditor):** `<IDs o "Ninguno">`
- **Pre-vuelo (obligatorio en `Multi-flujo`):** `C1 ✔ · C2 ✔ · ...` (si hay `✘`, ajustar método o pasar a revisión humana antes de aprobar)

## 5. Formatos y reglas compartidas (obligatoria en `Multi-flujo`)
Fíjalas antes de abrir encargos paralelos; los encargos las citan por ID y no las reescriben.

| ID | Regla o formato (columnas, unidades, moneda, bordes de rangos, nombres, fechas) | Dueño |
|---|---|---|
| `F1` | `<regla o formato compartido>` | `<quién la mantiene>` |

## 6. Fecha límite y ruta crítica (opcional)
- **Fecha fija:** `<YYYY-MM-DD o "No aplica">` · **Ruta crítica y holgura:** `<pasos críticos y reserva antes del límite>`

## 7. Decisiones
- `D1:` `<decisión tomada durante el trabajo, con motivo y fecha>`

## 8. Plan de encargos
| ID | Entregable | Clase (`producto \| control \| apoyo`) | Ejecución (`paralela \| secuencial \| exclusiva-director`) | Verificación (`estándar \| estricta`) | Quién (plataforma · modelo · esfuerzo) | Delegable (`sí — opción \| no — motivo`) |
|---|---|---|---|---|---|---|
| `E01` | `<entregable>` | `producto` | `<eje>` | `<eje>` | `<ejecutor>` | `<sí/no>` |

## 9. Aprobación única
- **Estado:** `BORRADOR | APROBADO`
- **Nota de veto:** lee *Instrucciones originales* y *Criterios* antes de aprobar: es tu único veto.
- **Paradas permitidas tras aprobar:** solo acción irreversible, envío externo sensible, ruptura del plan o encargo fuera de alcance.
