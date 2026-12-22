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
- `<exclusión o restricción explícita>`

## 3. Supuestos sin comprobar (`[UNVERIFIED]`)
- `[UNVERIFIED]` `<supuesto o dato externo pendiente de verificar>`

## 4. Criterios binarios de aceptación (`PASA | NO PASA`)
| ID | Criterio (método cerrado y fuente real) | Clase | Verificación |
|---|---|---|---|
| `C1` | `<criterio verificable y completo respecto a P1..Pn>` | `producto` | `<comando / inspección / render>` |
| `C2` | `<criterio>` | `producto | control | apoyo` | `<método>` |

## 5. Formatos y reglas compartidas (obligatoria en `Multi-flujo`)
Fíjalas antes de abrir encargos paralelos; los encargos las citan por ID y no las reescriben.

| ID | Regla o formato (columnas, unidades, moneda, bordes de rangos, nombres, fechas) | Dueño |
|---|---|---|
| `F1` | `<regla o formato compartido>` | `<quién la mantiene>` |

## 6. Decisiones
- `D1:` `<decisión tomada durante el trabajo, con motivo y fecha>`

## 7. Plan de encargos
| ID | Entregable | Ejecución (`paralela \| secuencial \| exclusiva-director`) | Verificación (`estándar \| estricta`) | Quién (plataforma · modelo · esfuerzo) |
|---|---|---|---|---|
| `E01` | `<entregable>` | `<eje>` | `<eje>` | `<ejecutor>` |

## 8. Aprobación única
- **Estado:** `BORRADOR | APROBADO`
- **Paradas permitidas tras aprobar:** solo acción irreversible, envío externo sensible, ruptura del plan o encargo fuera de alcance.
