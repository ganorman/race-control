#!/usr/bin/env python3
"""Hook opt-in PreToolUse (Edit/Write/MultiEdit) para Claude Code.

Bloquea ediciones sobre archivos EXISTENTES de configuracion de linters o
formateadores, evitando que un agente debilite reglas en lugar de corregir codigo.
Permite crear archivos nuevos si aun no existen en disco.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

PROTECTED_EXACT = {
    ".eslintrc",
    ".eslintrc.js",
    ".eslintrc.cjs",
    ".eslintrc.json",
    ".eslintrc.yaml",
    ".eslintrc.yml",
    ".eslintignore",
    ".prettierrc",
    ".prettierrc.js",
    ".prettierrc.cjs",
    ".prettierrc.json",
    ".prettierrc.yaml",
    ".prettierrc.yml",
    ".prettierignore",
    "biome.json",
    "biome.jsonc",
    "ruff.toml",
    ".ruff.toml",
    ".flake8",
    ".pylintrc",
}


def extract_paths(payload: dict) -> list[str]:
    """Extrae rutas de file_path o edits[].file_path desde la entrada JSON."""
    tool_input = payload.get("tool_input") or payload
    paths: list[str] = []
    if isinstance(tool_input, dict):
        fp = tool_input.get("file_path")
        if isinstance(fp, str) and fp.strip():
            paths.append(fp.strip())
        edits = tool_input.get("edits")
        if isinstance(edits, list):
            for item in edits:
                if isinstance(item, dict):
                    efp = item.get("file_path")
                    if isinstance(efp, str) and efp.strip():
                        paths.append(efp.strip())
    return paths


def is_protected_config(path_str: str) -> bool:
    """Devuelve True si apunta a una configuracion de linter/formateador existente."""
    name = Path(path_str).name.lower()
    if name not in PROTECTED_EXACT and not name.startswith("eslint.config."):
        return False
    return os.path.exists(path_str)


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    for p in extract_paths(payload):
        if is_protected_config(p):
            sys.stderr.write(
                f"[race-control hook] Bloqueado: no edites configuraciones de linter existentes ({p}). "
                "Corrige el codigo o pide aprobacion explicita al usuario.\n"
            )
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
