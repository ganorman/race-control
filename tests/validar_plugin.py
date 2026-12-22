#!/usr/bin/env python3
"""Validador de integridad de Race Control v2 (stdlib únicamente)."""

from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = "2.2.0"

EXPECTED_SKILLS = [
    "race-control",
    "auditar",
    "delegar",
    "explorar",
    "consejo",
    "aprender",
    "selector-modelo",
]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    "references/catalogo-modelos.md",
    "references/verificacion-por-tipo.md",
    "agents/ejecutor.md",
    "agents/auditor.md",
    "agents/lector.md",
    "adapters/matriz-plataformas.md",
    "adapters/antigravity.md",
    "adapters/claude-code.md",
    "adapters/codex.md",
    "adapters/opencode.md",
    "adapters/manus.md",
    "modules/guardia-presupuesto.md",
    "modules/bahia-manual.md",
    "modules/revision-profunda.md",
    "modules/seguridad-externa.md",
    "profiles/software.md",
    "profiles/investigacion.md",
    "profiles/documentos-oficina.md",
    "profiles/propuestas.md",
    "profiles/operaciones-sop.md",
    "templates/contrato.md",
    "templates/estado.md",
    "templates/encargo.md",
    "templates/retorno.md",
    "templates/auditoria.md",
    "templates/config-usuario.ejemplo.md",
    "hooks/README.md",
    "hooks/proteger_config_linter.py",
    "hooks/revisar_secretos_commit.py",
    "tools/README.md",
    "tools/verificar_office.py",
    "tools/office_win.ps1",
    "examples/proyecto-mixto.md",
    "tests/escenarios.md",
]

FORBIDDEN_PATTERNS = [
    ("ruta local Windows", re.compile(r"[A-Za-z]:\\+Users\\+", re.IGNORECASE)),
    ("ruta local macOS", re.compile(r"(?<![A-Za-z0-9_])/Users/[A-Za-z0-9._-]+/")),
    ("ruta local Linux", re.compile(r"(?<![A-Za-z0-9_])/home/[A-Za-z0-9._-]+/")),
]


def load_privacy_patterns() -> list[tuple[str, re.Pattern[str]]]:
    patterns = list(FORBIDDEN_PATTERNS)
    blocklist = ROOT / ".race-control-privacy-blocklist.txt"
    if blocklist.is_file():
        for idx, raw_line in enumerate(blocklist.read_text(encoding="utf-8").splitlines(), start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                patterns.append((f"blocklist local:{idx}", re.compile(line, re.IGNORECASE)))
            except re.error:
                patterns.append((f"blocklist local:{idx}", re.compile(re.escape(line), re.IGNORECASE)))
    return patterns

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_json_manifests(errors: list[str]) -> None:
    manifests = [
        ROOT / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
    ]
    for path in manifests:
        if not path.is_file():
            errors.append(f"Falta manifiesto: {path.relative_to(ROOT)}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"JSON invalido en {path.relative_to(ROOT)}: {exc}")
            continue
        if data.get("version") != EXPECTED_VERSION:
            errors.append(
                f"Version incorrecta en {path.relative_to(ROOT)}: "
                f"{data.get('version')!r} != {EXPECTED_VERSION!r}"
            )
        if data.get("name") != "race-control":
            errors.append(f"Nombre incorrecto en {path.relative_to(ROOT)}: {data.get('name')!r}")

    marketplace = ROOT / ".claude-plugin" / "marketplace.json"
    if not marketplace.is_file():
        errors.append("Falta manifiesto: .claude-plugin/marketplace.json")
    else:
        try:
            mp_data = json.loads(marketplace.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"JSON invalido en .claude-plugin/marketplace.json: {exc}")
        else:
            if mp_data.get("name") != "race-control":
                errors.append(
                    f"Nombre incorrecto en .claude-plugin/marketplace.json: {mp_data.get('name')!r}"
                )
            plugins = mp_data.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append(".claude-plugin/marketplace.json debe contener lista 'plugins' no vacia")
            elif not any(isinstance(p, dict) and p.get("name") == "race-control" for p in plugins):
                errors.append(".claude-plugin/marketplace.json no incluye entrada 'race-control'")


def check_versions_in_docs(errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    agents_doc = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    if EXPECTED_VERSION not in readme:
        errors.append(f"README.md no menciona version {EXPECTED_VERSION}")
    if f"## {EXPECTED_VERSION}" not in changelog:
        errors.append(f"CHANGELOG.md no tiene entrada ## {EXPECTED_VERSION}")
    if EXPECTED_VERSION not in agents_doc:
        errors.append(f"AGENTS.md no menciona version {EXPECTED_VERSION}")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def check_skills(errors: list[str]) -> list[tuple[str, int, int, int]]:
    skills_dir = ROOT / "skills"
    actual = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    if sorted(EXPECTED_SKILLS) != actual:
        errors.append(f"Skills esperadas {sorted(EXPECTED_SKILLS)} != actuales {actual}")

    metrics: list[tuple[str, int, int, int]] = []
    for name in EXPECTED_SKILLS:
        skill_file = skills_dir / name / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"Falta {skill_file.relative_to(ROOT)}")
            continue
        raw = skill_file.read_bytes()
        text = raw.decode("utf-8")
        lines = len(text.splitlines())
        words = len(text.split())
        nbytes = len(raw)
        metrics.append((name, nbytes, lines, words))

        meta = parse_frontmatter(text)
        if not meta or meta.get("name") != name or not meta.get("description"):
            errors.append(f"Frontmatter YAML invalido o incompleto en {skill_file.relative_to(ROOT)}")

        max_bytes = 12500 if name == "race-control" else 6500
        max_lines = 150 if name == "race-control" else 110
        if nbytes > max_bytes:
            errors.append(f"{skill_file.relative_to(ROOT)} excede bytes: {nbytes} > {max_bytes}")
        if lines > max_lines:
            errors.append(f"{skill_file.relative_to(ROOT)} excede lineas: {lines} > {max_lines}")
    return metrics


def check_agent_tools(errors: list[str]) -> None:
    """Valida frontmatter de los 3 agentes y lista blanca exacta de `tools` en auditor/lector."""
    for agent_name in ("ejecutor", "auditor", "lector"):
        path = ROOT / "agents" / f"{agent_name}.md"
        if not path.is_file():
            continue
        meta = parse_frontmatter(path.read_text(encoding="utf-8"))
        if not meta or meta.get("name") != agent_name or not meta.get("description"):
            errors.append(f"Frontmatter YAML invalido o incompleto en agents/{agent_name}.md")

    allowed = {
        "auditor": {"Read", "Grep", "Glob", "Bash"},
        "lector": {"Read", "Grep", "Glob"},
    }
    for name, expected in allowed.items():
        path = ROOT / "agents" / f"{name}.md"
        if not path.is_file():
            continue
        meta = parse_frontmatter(path.read_text(encoding="utf-8")) or {}
        raw = meta.get("tools", "").strip().strip("[]")
        listed = [t.strip().strip("\"'") for t in raw.split(",") if t.strip()]
        tools = set(listed)
        if len(listed) != len(tools):
            errors.append(f"agents/{name}.md: 'tools' repite herramientas: {listed}")
        elif tools != expected:
            errors.append(
                f"agents/{name}.md: 'tools' debe ser exactamente {sorted(expected)}, "
                f"se encontro {sorted(tools)}"
            )


def check_python_syntax(errors: list[str]) -> None:
    """Comprueba sintaxis Python (ast.parse) en hooks/, tools/ y tests/."""
    for folder in ("hooks", "tools", "tests"):
        base = ROOT / folder
        if not base.is_dir():
            continue
        for py_file in sorted(base.glob("*.py")):
            try:
                ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file.relative_to(ROOT)))
            except SyntaxError as exc:
                errors.append(f"Error de sintaxis en {py_file.relative_to(ROOT)}: {exc}")


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Falta archivo requerido: {rel}")

    cat = ROOT / "references" / "catalogo-modelos.md"
    if cat.is_file():
        content = cat.read_text(encoding="utf-8")
        if not re.search(r"Última actualización\**:?\**\s*`\d{4}-\d{2}-\d{2}`", content):
            errors.append("references/catalogo-modelos.md debe incluir 'Última actualización: `YYYY-MM-DD`'")


def check_links_and_privacy(errors: list[str]) -> None:
    patterns = load_privacy_patterns()
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.name == ".race-control-privacy-blocklist.txt":
            continue
        if path.suffix.lower() not in {".md", ".json", ".py"}:
            continue
        text = path.read_text(encoding="utf-8")
        rel_path = path.relative_to(ROOT)

        for label, pat in patterns:
            if pat.search(text):
                errors.append(f"Dato privado ({label}) detectado en {rel_path}")

        if path.suffix.lower() == ".md":
            # Ignorar bloques de codigo fenced para evitar falsos positivos con ejemplos
            cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for target in LINK_RE.findall(cleaned):
                target = target.strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_no_anchor = target.split("#", 1)[0]
                if not target_no_anchor:
                    continue
                try:
                    resolved = (path.parent / target_no_anchor).resolve()
                    resolved.relative_to(ROOT.resolve())
                except ValueError:
                    errors.append(f"Enlace sale del repositorio en {rel_path}: {target}")
                    continue
                if not resolved.exists():
                    errors.append(f"Enlace roto en {rel_path}: {target}")


def main() -> int:
    errors: list[str] = []
    check_json_manifests(errors)
    check_versions_in_docs(errors)
    metrics = check_skills(errors)
    check_required_files(errors)
    check_agent_tools(errors)
    check_python_syntax(errors)
    check_links_and_privacy(errors)

    print(f"=== Metricas de Skills (Race Control v{EXPECTED_VERSION}) ===")
    print(f"{'Skill':<18} {'Bytes':>8} {'Lineas':>8} {'Palabras':>10}")
    print("-" * 48)
    for name, nbytes, lines, words in metrics:
        print(f"{name:<18} {nbytes:>8} {lines:>8} {words:>10}")
    print("-" * 48)

    if errors:
        print(f"\nFALLO: {len(errors)} error(es) encontrado(s):")
        for err in errors:
            print(f" - {err}")
        return 1

    print(f"\nOK: 0 errores. Plugin Race Control v{EXPECTED_VERSION} validado correctamente.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
