# Hooks Opcionales (Opt-In para Claude Code)

Estos scripts **no forman parte del núcleo portable** y están **apagados por defecto**. Race Control funciona al 100 % sin ellos en cualquier plataforma.

Úsalos únicamente si trabajas proyectos de software en **Claude Code** y quieres refuerzo determinista local (sin dependencias externas, solo Python 3 estándar):

1. [`proteger_config_linter.py`](hooks/proteger_config_linter.py): impide que un agente modifique archivos existentes de configuración de linters o formateadores (`.eslintrc*`, `.prettierrc*`, `biome.json`, `ruff.toml`, etc.) para "pasar" checks debilitando reglas. Sí permite crearlos por primera vez.
2. [`revisar_secretos_commit.py`](hooks/revisar_secretos_commit.py): inspecciona el contenido en staging (`git show :archivo`) antes de `git commit` buscando patrones comunes de claves API, tokens privados o encabezados de llaves privadas.

## Activación manual (ejemplo para `.claude/settings.local.json`)

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python \"<RUTA_PLUGIN>/hooks/proteger_config_linter.py\""
          }
        ]
      },
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python \"<RUTA_PLUGIN>/hooks/revisar_secretos_commit.py\""
          }
        ]
      }
    ]
  }
}
```
