#!/usr/bin/env python3
"""Hook opt-in PreToolUse (Bash) para Claude Code.

Inspecciona el contenido staged antes de ejecutar `git commit` buscando posibles
secretos o llaves privadas accidentales sin requerir dependencias externas.
"""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys

SECRET_PATTERNS = [
    ("Llave privada PEM", re.compile(r"-----BEGIN (?:RSA|EC|OPENSSH|PGP|DSA)? ?PRIVATE KEY-----")),
    ("Token OpenAI/Anthropic/GitHub", re.compile(r"\b(?:sk-(?:ant|proj)-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("Clave AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Clave Google API", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
]

PLACEHOLDER_HINTS = ("example", "placeholder", "tu_clave", "your_key", "dummy", "redacted")


def get_bash_command(payload: dict) -> str:
    tool_input = payload.get("tool_input") or payload
    if isinstance(tool_input, dict):
        cmd = tool_input.get("command")
        if isinstance(cmd, str):
            return cmd
    return ""


def extract_git_cwd(cmd: str) -> str | None:
    """Extrae el directorio de `git -C <dir> ... commit` si está presente."""
    try:
        tokens = shlex.split(cmd, posix=False)
    except ValueError:
        tokens = []

    if tokens:
        idx = 0
        while idx < len(tokens):
            tok = tokens[idx]
            base = tok.strip('"').strip("'").lower()
            if base in ("git", "git.exe"):
                j = idx + 1
                git_cwd: str | None = None
                while j < len(tokens):
                    arg = tokens[j]
                    if arg in ("&&", "||", ";", "|"):
                        break
                    if arg == "-C" and j + 1 < len(tokens):
                        git_cwd = tokens[j + 1].strip('"').strip("'")
                        j += 2
                        continue
                    if arg.startswith("-C="):
                        git_cwd = arg[3:].strip('"').strip("'")
                        j += 1
                        continue
                    if arg.startswith("-C") and len(arg) > 2:
                        git_cwd = arg[2:].strip('"').strip("'")
                        j += 1
                        continue
                    if arg == "-c" and j + 1 < len(tokens):
                        j += 2
                        continue
                    if arg.startswith("-"):
                        j += 1
                        continue
                    if arg.lower() == "commit":
                        return git_cwd
                    break
                idx = j
            idx += 1

    match = re.search(
        r"\bgit(?:\.exe)?\s+(?:[^\n;&|]*?\s)?-C(?:\s+|=)(?:\"([^\"]+)\"|'([^']+)'|(\S+))\s+(?:[^\n;&|]*?\s)?commit\b",
        cmd,
    )
    if match:
        return next(g for g in match.groups() if g)
    return None


def _git_cmd(repo_dir: str | None, *args: str) -> list[str]:
    prefix = ["git"]
    if repo_dir:
        prefix.extend(["-C", repo_dir])
    prefix.extend(["-c", "core.pager=cat"])
    return prefix + list(args)


def staged_files(repo_dir: str | None = None) -> list[str]:
    proc = subprocess.run(
        _git_cmd(repo_dir, "diff", "--cached", "--name-only", "--diff-filter=ACM"),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return []
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def scan_staged_file(path: str, repo_dir: str | None = None) -> list[str]:
    proc = subprocess.run(
        _git_cmd(repo_dir, "show", f":{path}"),
        capture_output=True,
        text=True,
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        return []
    hits: list[str] = []
    for idx, line in enumerate(proc.stdout.splitlines(), start=1):
        low = line.lower()
        if any(hint in low for hint in PLACEHOLDER_HINTS):
            continue
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                hits.append(f"{path}:{idx} ({label})")
    return hits


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    cmd = get_bash_command(payload)
    if not re.search(r"\bgit(?:\.exe)?\b.*\bcommit\b", cmd):
        return 0

    repo_dir = extract_git_cwd(cmd)
    findings: list[str] = []
    for fpath in staged_files(repo_dir):
        findings.extend(scan_staged_file(fpath, repo_dir))

    if findings:
        sys.stderr.write(
            "[race-control hook] Posibles secretos detectados en staging:\n- "
            + "\n- ".join(findings)
            + "\nRevisa y limpia antes de hacer commit.\n"
        )
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
