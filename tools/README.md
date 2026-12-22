# Herramientas Opcionales (`tools/`) — Opt-In

Estas utilidades **no forman parte del núcleo portable** de Race Control. El plugin funciona al 100 % sin ellas en cualquier plataforma; actívalas únicamente cuando necesites evidencia automatizada sobre documentos de oficina.

## `verificar_office.py` (+ puente opcional `office_win.ps1`)

Script en **Python 3 estándar (cero dependencias pip)** para auditar archivos `.docx`, `.pptx` y `.xlsx` reales:

```bash
python tools/verificar_office.py informe.docx --idioma es-MX --render render/ --texto
python tools/verificar_office.py modelo.xlsx --recalcular
python tools/verificar_office.py presentacion.pptx --idioma es-ES --prohibido "NombreAntiguo" --render render/
```

### Matriz de degradación multiplataforma

| Capacidad | Windows + Microsoft Office | Linux / macOS / Windows + LibreOffice | Solo Python 3 |
|---|---|---|---|
| Metadatos, fechas, idiomas XML, textos prohibidos, conteos, estructura | Sí | Sí | Sí |
| Detección de errores XLSX y fórmulas sin valor cacheado | Sí | Sí | Sí (sobre valores cacheados) |
| `--render DIR` (exportar PDF para inspección visual) | Sí (vía `office_win.ps1`) | Sí (`soffice --headless`) | No (alerta: `NO VERIFICABLE`) |
| `--recalcular` (XLSX en copia temporal aislada por hash de ruta) | Sí (Excel COM `CalculateFull`) | Sí (`soffice --headless`) | No (alerta: `NO VERIFICABLE` salvo cálculo independiente) |

> **Seguridad:** `--recalcular` opera siempre sobre una copia en el directorio temporal (`race_control_office/<hash>_<archivo>`) para no sobrescribir el original ni provocar colisiones cuando dos carpetas contienen archivos con el mismo nombre.
