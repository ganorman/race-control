# Módulo Opt-In: Bahía Manual Aislada (Delegación Externa)

Úsalo cuando delegues trabajo a otra plataforma de IA **sin integración directa de subagentes** (por ejemplo, copiando el encargo a Codex Desktop, OpenCode CLI, Claude App o Manus).

## 1. Estructura de la bahía

```text
bahia-<id-encargo>/
├── ENCARGO.md       # Paquete de instrucciones (templates/encargo.md)
├── entrada/         # Copias de solo lectura de archivos necesarios
├── _borrador/       # Espacio libre de trabajo del ejecutor externo (no se integra)
└── salida/          # ÚNICO lugar donde debe escribir entregables finales + RETORNO.md
```

## 2. Regla de integridad multiplataforma (antes y después)

1. **Copia de despacho fuera de la bahía:** antes de entregar al ejecutor externo, guarda una copia exacta de `ENCARGO.md` en la carpeta de control/auditorías del proyecto (fuera de `bahia-<id-encargo>/`) para verificar al retorno que el ejecutor no alteró instrucciones ni criterios.
2. **Inventario SHA-256 ampliado (antes):** registra los hashes de **toda la carpeta del trabajo** (excluyendo la carpeta de control/auditorías) y guarda el manifiesto **fuera de la bahía**:
   - Python (Windows/macOS/Linux):
     `python -c "import hashlib,pathlib; root=pathlib.Path('.'); [print(hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(root).as_posix()) for p in sorted(root.rglob('*')) if p.is_file() and 'auditorias' not in p.parts]"`
   - PowerShell:
     `Get-ChildItem -Recurse -File | Where-Object { $_.FullName -notmatch '\\auditorias\\' } | Get-FileHash -Algorithm SHA256 | Select-Object Hash, Path`
   - Bash/Linux/macOS:
     `find . -type f -not -path '*/auditorias/*' -exec sha256sum {} + | sort -k2`
3. **Guardia de carpeta en la primera línea del prompt:** instruye al ejecutor externo a verificar `pwd` / carpeta actual antes de crear o editar cualquier archivo y a **detenerse si no coincide** con la ruta de `bahia-<id-encargo>`.
4. **Al regreso — verificación de integridad y copia fiel:**
   - Compara el inventario antes/después: solo pueden haber cambiado archivos dentro de `bahia-<id-encargo>/salida/` (o `_borrador/`) y los declarados para otros ejecutores activos de la misma oleada. Cualquier otro cambio es **escritura fuera de la bahía** y se reporta al usuario antes de auditar.
   - Compara `ENCARGO.md` contra la copia de despacho guardada fuera de la bahía.
   - Copia los entregables de `salida/` al destino **excluyendo `_borrador/`** y **sin editar una palabra** antes de auditar (integrar ≠ construir).
5. **Saneamiento obligatorio:** pasa toda salida de `salida/` por [seguridad externa](./seguridad-externa.md) antes de ejecutar [`auditar`](../skills/auditar/SKILL.md).
6. **Escalada tras 2 fallos:** si un criterio falla **2 rondas seguidas** en bahía externa, escala la ejecución al host principal (o cambia de modelo/enfoque) retomando desde `salida/` y `RETORNO.md`.
7. **Nota de alcance:** el inventario detecta cambios dentro de la carpeta del trabajo, pero no lecturas o escrituras fuera de ella si la herramienta tuvo permisos más amplios; por eso activa siempre el límite de carpeta de la herramienta si existe y nunca copies secretos ni repositorios privados completos en una bahía.

## 3. Entrega al usuario (bloque listo para pegar)

Entrega al usuario estos cuatro pasos, con la ruta absoluta de `bahia-<id-encargo>`:
1. **Abrir la carpeta** en la herramienta externa: con el comando de línea de la herramienta si existe (compruébalo en su ayuda o documentación; no lo inventes); si no, con su menú "Abrir carpeta" o "Abrir proyecto". Debe quedar como carpeta de trabajo.
2. **Dónde pegar:** el prompt autosuficiente va en el chat o panel del agente de esa herramienta, no en un terminal ni en un archivo. Su primera línea es la guardia de carpeta: si la herramienta no confirma la ruta correcta, no la dejes escribir.
3. **Permisos:** acepta leer y escribir solo dentro de la bahía; rechaza accesos fuera de ella, instalación de paquetes, red no pedida y borrados o movimientos masivos. Prefiere permitir por sesión antes que "siempre".
4. **Al terminar:** avisa al Director de Carrera con la ruta de `salida/RETORNO.md` y cualquier pregunta que el ejecutor dejó abierta.

Los detalles por herramienta (comando, nombre del panel) van en su adaptador de `adapters/` solo si están verificados; si no, márcalos `[UNVERIFIED]`.
