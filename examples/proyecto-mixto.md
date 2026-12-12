# Ejemplo Trabajado: Proyecto Mixto (Documento Operativo + Script de Validación)

Este caso ilustra el flujo completo de Race Control v2 en un proyecto real genérico con trabajo en paralelo y verificación independiente.

## 1. Entrada y Triage
- **Solicitud:** *"Necesito redactar un procedimiento técnico de respaldo y restauración para nuestro servicio interno (DOCX/Markdown) junto con un script Python que valide los backups y una comparativa de herramientas open-source."*
- **Triage (`race-control`):** **Multi-flujo** (3 entregables interconectados, requiere investigación web, código con pruebas y documento operativo).

## 2. Contrato y Plan (`templates/contrato.md` + `templates/estado.md`)
- `P1:` Procedimiento paso a paso de respaldo y restauración con verificación de integridad.
- `P2:` Script Python verificador de checksums y antigüedad de backups con pruebas.
- `P3:` Comparativa de 3 herramientas open-source con fuentes verificadas.
- **Frontera:** No modificar servidores en producción; cero credenciales reales en ejemplos.
- **Criterios binarios (`C1..C4`):** `C1` procedimiento completo sin ambigüedad · `C2` script pasa pruebas unitarias sin errores silenciosos · `C3` comparativa con fuentes y `[UNVERIFIED]` cerrado · `C4` coherencia de rutas/comandos entre documento y script.
- **Aprobación:** el usuario aprueba contrato + plan de delegación en **un solo bloque**.

## 3. Selección de Modelo y Delegación en Paralelo (`selector-modelo` + `delegar`)
Usando [el catálogo multiplataforma](../references/catalogo-modelos.md):
- **`E01` (Investigación comparativa web):** `Manus Max` (o `gemini-4-neon` `high` con búsqueda), ejecución `paralela`, verificación `estándar`, bahía aislada `bahia-e01/`.
- **`E02` (Script Python + tests):** `Codex · GPT-6.2 Sol · medium-high` (o `gemini-4-neon · high` en subagente nativo con worktree), ejecución `paralela`, verificación `estricta`, superficie exclusiva `scripts/validar_backup.py` y `tests/`.
- **`E03` (Documento operativo SOP):** Director (`Opus 5.5` o `gemini-4-carbon`, `medium`) integra el dato maestro de comandos y redacta tras recibir `E01`/`E02`.

## 4. Saneamiento, Auditoría e Integración (`auditar`)
1. Al regresar `E01` de bahía externa, se valida `templates/retorno.md` (8 puntos) y se ejecuta el checklist de [seguridad externa](../modules/seguridad-externa.md) (`trust: unreviewed`).
2. En `E02` se corren las pruebas antes de auditar y se fija la línea base de `git diff`.
3. Se lanza `agents/auditor.md` en contexto limpio para `E01`, `E02` y el conjunto final (`C4`). En `E02` detecta un `except Exception: pass` (fallo silencioso) → devuelve `NO PASA`, el ejecutor corrige sin debilitar tests, ronda 2 emite `PASA` (`modo: ejecutado`).

## 5. Cierre
- Se entregan rutas de los 3 entregables, tabla de criterios `PASA`, modos de verificación logrados y lista corta de validación humana final.
- Se ofrece `aprender` para decidir si algún hallazgo (p. ej. revisar `except` silenciosos en scripts) se guarda en `.race-control.md`.
