# Perfil de Dominio: Documentos de Oficina (DOCX, PPTX, XLSX, PDF)

Carga este perfil al crear o revisar documentos ejecutivos, presentaciones, hojas de cálculo o PDFs. Consulta el detalle ejecutable en [verificación por tipo](../references/verificacion-por-tipo.md) (§1–§4).

## 1. Reglas de creación
- **Plan de estructura previo:** valida brevemente secciones/estructura antes de generar el archivo binario final.
- **Dato maestro único:** cuando un trabajo produce varios archivos (p. ej. DOCX + PPTX + XLSX), las cifras y fechas compartidas salen de un único archivo maestro.
- **Hojas de cálculo:** usa fórmulas reales (no valores pegados salvo inputs declarados) y evita errores `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`, `#NUM!`, `#NULL!`.

## 2. Criterios de partida sugeridos (método cerrado)
Ajusta los que apliquen al pedido (cuentan para el techo de 12 criterios de producto):

| ID | Criterio | Método cerrado |
|---|---|---|
| `DOC1` | Cifras, fechas y nombres coinciden con la fuente o dato maestro | Cotejo uno a uno |
| `DOC2` | Estructura coincide con la lista de secciones del contrato | Comparación de encabezados |
| `DOC3` | Sin texto cortado, tablas partidas sin encabezado ni páginas en blanco | Render a PDF + inspección página por página |
| `PRE1` | Una idea por diapositiva con título descriptivo/afirmativo | Lista de títulos |
| `PRE2` | Ningún texto desbordado ni tapado; contraste y tamaño legibles | Render a PDF + inspección diapositiva por diapositiva |
| `PRE3` | Conteo de diapositivas dentro del rango del contrato | Conteo real del archivo |
| `PRE4` | Notas del orador con contenido real (si el contrato las exige) | Conteo/lectura de `notesSlides` |
| `HOJ1` | Cero celdas con error y cero fórmulas sin valor cacheado tras recálculo | Recálculo sobre copia + revisión de alertas |
| `HOJ2` | Totales cuadran con la fuente y con cálculo independiente en Python | Cotejo valor a valor |
| `HOJ3` | Entradas separadas de cálculos; fórmulas sin constantes mágicas ocultas | Inspección de fórmulas (`data_only=False`) |
| `HOJ4` | Funciona con un caso nuevo de prueba en copia | Sustitución en copia + recálculo |

## 3. Verificación sobre el artefacto real y herramienta opcional
- **Utilidad opt-in multiplataforma:** puedes usar [`tools/verificar_office.py`](../tools/verificar_office.py) (ver [guía de herramientas](../tools/README.md)) con Python 3 estándar para extraer metadatos, idiomas XML, textos prohibidos, años, estructura, errores de Excel, renderizado a PDF (Office COM en Windows o LibreOffice multiplataforma) y recálculo de XLSX sobre copia temporal.
- **Modo honesto:** declara siempre el modo logrado (`renderizado | solo-xml | lectura-estática`). Si no hay render ni recálculo disponible, los criterios visuales o de valores calculados pasan a `NO VERIFICABLE` salvo revisión humana o cálculo independiente.
