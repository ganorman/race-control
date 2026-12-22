# Perfil de Dominio: Investigación y Análisis

Carga este perfil para comparativas, síntesis de múltiples fuentes, análisis normativos o estado del arte. Consulta el detalle de cotejo en [verificación por tipo](../references/verificacion-por-tipo.md) (§7–§8).

## 1. Reglas de ejecución
1. **Pre-vuelo de canales:** declara explícitamente qué fuentes pudiste consultar y cuáles fallaron o estuvieron bloqueadas (jamás reportar "no hay información" tras un error de acceso).
2. **Trazabilidad y copias locales estables:** guarda cada página web crítica como archivo en `fuentes/` con su índice `fuentes/LEEME.md` (`archivo → URL → fecha de consulta`) para que el auditor coteje contra evidencia estable. Todo dato no confirmado lleva `[UNVERIFIED]`.
3. **Completitud:** contrasta la cobertura de fuentes contra las instrucciones originales (`P1..Pn`) y declara vacíos o sesgos metodológicos.

## 2. Criterios de partida sugeridos (método cerrado)
| ID | Criterio | Método cerrado |
|---|---|---|
| `INV1` | Cada afirmación factual remite a una fuente guardada o trazable | Tabla afirmación → archivo en `fuentes/` |
| `INV2` | Hechos separados explícitamente de inferencias y opiniones | Muestra de 10 afirmaciones (o todas si son menos) |
| `INV3` | Cada conclusión declara nivel de confianza (`alto | medio | bajo`) y motivo | Lista de conclusiones |
| `INV4` | Contradicciones entre fuentes expuestas, no ocultadas | Lista de discrepancias encontradas vs documento |
| `INV5` | Todas las fuentes incluyen fecha de consulta | Revisión de `fuentes/LEEME.md` |
