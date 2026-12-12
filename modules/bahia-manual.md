# Módulo Opt-In: Bahía Manual Aislada (Delegación Externa)

Úsalo cuando delegues trabajo a otra plataforma de IA **sin integración directa de subagentes** (por ejemplo, copiando el encargo a Codex Desktop, OpenCode CLI, Claude App o Manus).

## 1. Estructura de la bahía

```text
bahia-<id-encargo>/
├── ENCARGO.md       # Paquete de instrucciones (templates/encargo.md)
├── entrada/         # Copias de solo lectura de archivos necesarios
├── _borrador/       # Espacio libre de trabajo del ejecutor externo
└── salida/          # ÚNICO lugar donde debe escribir entregables finales + RETORNO.md
```

## 2. Regla de integridad multiplataforma (antes y después)

1. **Antes de entregar al ejecutor externo:** registra la lista de archivos y sus hashes SHA-256 en `entrada/` y la raíz de la bahía:
   - Python (Windows/macOS/Linux): `python -c "import hashlib,pathlib; [print(hashlib.sha256(p.read_bytes()).hexdigest()[:12], p) for p in sorted(pathlib.Path('.').rglob('*')) if p.is_file()]"`
   - PowerShell: `Get-ChildItem -Recurse -File | Get-FileHash -Algorithm SHA256`
   - Bash/Linux/macOS: `find . -type f -exec sha256sum {} +`
2. **Guardia de carpeta en la primera línea del prompt:** instruye al ejecutor externo a verificar `pwd` / carpeta actual antes de crear o editar cualquier archivo y a **detenerse si no coincide** con la ruta de `bahia-<id-encargo>`.
3. **Al regreso:** compara el inventario para confirmar que no se modificó `entrada/` ni archivos fuera de `salida/`.
4. **Saneamiento obligatorio:** pasa toda salida de `salida/` por [seguridad externa](modules/seguridad-externa.md) antes de ejecutar [`auditar`](skills/auditar/SKILL.md).
5. **Nota de alcance:** el inventario de hashes detecta cambios dentro de la bahía, pero no lecturas fuera de ella si la herramienta tuvo permisos más amplios; por eso nunca copies secretos ni repositorios privados completos dentro de una bahía.
