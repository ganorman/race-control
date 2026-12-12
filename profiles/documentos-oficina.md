# Perfil de Dominio: Documentos de Oficina (DOCX, PPTX, XLSX, PDF)

Carga este perfil al crear o revisar documentos ejecutivos, presentaciones, hojas de cálculo o PDFs.

## 1. Reglas de creación
- **Plan de estructura previo:** en documentos o presentaciones nuevas, valida brevemente la estructura/secciones antes de generar el archivo binario final.
- **Dato maestro único:** cuando un trabajo produce varios archivos (p. ej. informe DOCX + resumen PPTX + modelo XLSX), las cifras y fechas compartidas salen de un único archivo maestro.
- **Hojas de cálculo:** usa fórmulas reales (no valores pegados a mano salvo inputs declarados) y verifica que no queden errores `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` o `#N/A`.

## 2. Verificación sobre el artefacto real
- **Visual / render:** cuando tu entorno cuente con herramientas locales (LibreOffice, render a PDF/imágenes o automatización nativa del sistema), convierte a PDF/imágenes e inspecciona diseño, cortes de página, superposiciones y legibilidad. Declara siempre el **modo logrado** (`renderizado | solo-xml | lectura-estática`).
- **Higiene documental:** revisa idioma del XML/estilos, fechas vigentes (sin años de plantilla antiguos), encabezados/pies y reglas de marca definidas por el usuario en su `.race-control.md` (si existe).
