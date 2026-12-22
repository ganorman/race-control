---
name: "delegar"
description: "Delegación segura en 3 vías: subagentes o enjambres nativos, sesiones paralelas del host y bahías externas multiplataforma con saneamiento trust: unreviewed y auditoría al retorno."
---

# Delegar — Ejecución en 3 Vías

Skill para repartir trabajo en paralelo o delegar bloques pesados hacia otra plataforma sin perder control, coherencia ni calidad. Puede invocarse desde `race-control` o de forma independiente (incluida tarea suelta).

## 1. Precondiciones obligatorias antes de delegar

1. **Clasificación en 2 ejes y elegibilidad:**
   - **Ejecución:** `paralela` | `secuencial` | `exclusiva-director` (arquitectura crítica, integración o decisión final).
   - **Verificación:** `estándar` | `estricta` (auditoría limpia completa al retorno).
   - **Pregunta única (`Delegable`):** al aprobar un plan, marca cada encargo `sí/no + motivo` y pregunta **una sola vez** cuáles delega el usuario, avisando el costo fijo de armar bahía y auditar.
2. **Superficies disjuntas:** dos ejecutores paralelos jamás editan el mismo archivo en el mismo directorio; si **comparten pruebas, build o git**, asigna un worktree/rama aislada por ejecutor (`git worktree add ../<repo>-<id-encargo> -b encargo/<id-encargo>`), prueba ahí y retíralo al integrar (`git worktree remove`).
3. **Modelo y esfuerzo:** consulta [`selector-modelo`](../selector-modelo/SKILL.md) y [el catálogo](../../references/catalogo-modelos.md).
4. **Privacidad:** minimiza datos antes de delegar (cero secretos, credenciales ni PII innecesaria).

## 2. Carril 1 — Subagentes o enjambres nativos (misma plataforma)

1. **Prompt autosuficiente:** el subagente parte sin historial; pasa contexto, rutas exactas, frontera y criterios binarios.
2. **Contrato de cierre (3 reglas):** el mensaje/artefacto final **es el entregable** (sin hijos huérfanos); quien delega **recoge, verifica e integra**; descompón solo si hay independencia real.
3. **Correcciones y auditoría:** valida con [`auditar`](../auditar/SKILL.md); para corregir `NO PASA`, **reanuda el mismo subagente ejecutor** si el host lo permite (conserva contexto), y lanza uno nuevo solo si falla o sube de modelo.

## 2b. Carril 1b — Sesiones paralelas del host

1. **Sesión o subagente:** sesión si el trabajo es largo, requiere visibilidad/dirección humana, carpeta propia o sobrevivir al turno; subagente si es acotado e integrable en este turno.
2. **Aislamiento y reanudación:** mismo prompt autosuficiente, contrato de cierre y superficies disjuntas; los seguimientos van a la misma sesión por su ID. Si el host rechaza abrirla (turno automático, tope, permisos), cae a subagente o entrega propuesta con prompt listo y regístralo en el estado.

## 3. Carril 2 — Bahía externa multiplataforma (otra IA en paralelo)

Carga [el protocolo de bahía manual](../../modules/bahia-manual.md) y sigue este flujo:

1. **Prepara el encargo:** usa [la plantilla](../../templates/encargo.md) (7 bloques + retorno de 8 puntos en [`retorno.md`](../../templates/retorno.md)). Si es una **tarea suelta** fuera de `race-control`, incluye primero un **mini contrato de 3–5 criterios binarios con método cerrado y pre-vuelo**.
2. **Aísla e inventaría:** copias de solo lectura en `entrada/`, salida en `salida/`, copia de despacho de `ENCARGO.md` e inventario SHA-256 **guardados fuera de la bahía** ([bahía manual](../../modules/bahia-manual.md) §2).
3. **Entrega al usuario:** plataforma, modelo y esfuerzo + ruta/comando + prompt con guardia de carpeta + 4 pasos de entrega (abrir, pegar, permisos y aviso al terminar).
4. **Al retorno (obligatorio):** verifica inventario y copia de despacho, copia `salida/` sin `_borrador/` **sin editar**, sanea con [seguridad externa](../../modules/seguridad-externa.md) (`trust: unreviewed`) y ejecuta [`auditar`](../auditar/SKILL.md). Si un criterio falla **2 rondas seguidas**, escala la ejecución al host principal retomando desde `salida/` y `RETORNO.md`.
