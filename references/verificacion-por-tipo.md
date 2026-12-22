# Verificación por Tipo de Artefacto

Principio rector: **verificar el artefacto real, no su descripción.** La evidencia válida es siempre observable (salida de comando, celda/fórmula leída, página renderizada, cita textual cotejada). Si el entorno carece de la herramienta necesaria, el criterio se marca `NO VERIFICABLE`.

Apoyo opcional multiplataforma para Office: [`../tools/verificar_office.py`](../tools/verificar_office.py) (ver [`../tools/README.md`](../tools/README.md)).

| Tipo | Sección | Tipo | Sección |
|---|---|---|---|
| DOCX | §1 | Datos y cifras | §7 |
| PPTX | §2 | Citas textuales | §8 |
| XLSX | §3 | Imágenes, diagramas y renders | §9 |
| PDF | §4 | Texto en el chat (sin archivo) | §10 |
| Código y scripts | §5 | SOP, entrenamiento y exámenes | §11 |
| Web / HTML / UI | §6 | Instrucciones, skills y prompts | §12 |

---

## §1. DOCX
1. Inspecciona metadatos, idiomas XML (`w:lang`), fechas/años, textos prohibidos y conteos con `tools/verificar_office.py archivo.docx --idioma <tag> --render render/ --texto` (añade `--prohibido <texto>` si aplica).
2. **Idioma y fechas:** todo estilo/run debe coincidir con el idioma fijado (sin restos `en-US` ni años de plantilla viejos).
3. **Visual:** abre el PDF renderizado y revisa **cada página** (por tramos si >10 páginas). Sin render, los criterios visuales quedan `NO VERIFICABLE`.
4. *Dónde atacar:* desvíos respecto a la tarea original, secciones faltantes, cifras inconsistentes entre capítulos, títulos huérfanos, tablas partidas sin encabezado y numeración rota.

## §2. PPTX
1. Ejecuta `tools/verificar_office.py archivo.pptx --idioma <tag> --render render/ --texto`.
2. Revisa atributos `lang`/`altLang`, conteo de diapositivas y `notesSlides` si el contrato exige notas del orador.
3. Inspecciona el PDF renderizado diapositiva por diapositiva (desbordes, superposiciones, contraste, tamaño mínimo de fuente, imágenes deformadas).
4. *Dónde atacar:* exceso de texto por lámina, saltos lógicos, mezcla de marcas prohibidas y notas vacías o de relleno.

## §3. XLSX
1. **Recalcula primero sobre una copia** (`tools/verificar_office.py archivo.xlsx --recalcular`): nunca confíes solo en valores cacheados ni sobrescribas el original. Si no hay Excel ni LibreOffice, declara `NO VERIFICABLE` salvo cálculo independiente.
2. Verifica `celdas_con_error: 0` y `formulas_sin_valor_cacheado: 0` en la copia recalculada.
3. **Fórmulas reales:** inspecciona con `openpyxl` (`data_only=False`) que las celdas calculadas inicien con `=` y no oculten constantes mágicas.
4. **Cuadre y casos límite:** recalcula 2–3 totales/derivados en Python de forma independiente; si el contrato lo pide, altera entradas (cero, negativo, vacío) en una copia y recalcula.
5. *Dónde atacar:* rangos `SUM` incompletos, errores en hojas ocultas, formatos de moneda/porcentaje/fechas y entradas mezcladas con cálculos.

## §4. PDF
1. Abre el PDF y lee todas las páginas (por tramos si supera 10 páginas).
2. Contrasta el conteo real de páginas e inspecciona visualmente cortes, legibilidad, tablas y gráficos; coteja cifras/citas según §7 y §8.

## §5. Código y scripts
1. **Ejecútalo** con entradas reales y al menos un caso límite (vacío, extremo, ruta inexistente).
2. Corre el comando único de pruebas/regresión y cita la salida real (un "funcionó" sin salida no vale).
3. *Dónde atacar:* fallos silenciosos (`except`/`catch` vacíos), secretos o PII hardcodeados, efectos irreversibles sin confirmación/dry-run, problemas de codificación UTF-8 y funciones no pedidas.

## §6. Web / HTML / UI
1. Abre la página/app en navegador headless (p. ej. Playwright) y captura al menos vista de escritorio y móvil (`375 px` de ancho).
2. Verifica cero errores en consola del navegador y sin recursos rotos.
3. Ejecuta cada interacción del contrato (formularios, filtros, botones, navegación) y cita el resultado observado.

## §7. Datos y cifras
1. Arma tabla: `dato en entregable → ubicación en fuente → valor en fuente → coincide (sí/no)`.
2. Todo dato sin respaldo es `NO PASA` salvo que esté marcado `[UNVERIFIED]`.
3. Recalcula sumas, porcentajes y conversiones en Python (no de memoria).
4. Para datos volátiles (precios, tarifas, normativas), coteja contra la copia fechada en `fuentes/LEEME.md`. Cuenta manualmente listas que afirmen "N elementos".
5. *Dónde atacar:* cifras plausibles sin fuente, discrepancias entre fuentes no declaradas y atribuciones erróneas.

## §8. Citas textuales
1. La edición o versión exacta debe estar fijada en el contrato; sin ella, el criterio es `NO VERIFICABLE`.
2. Arma tabla: `referencia → texto del entregable → texto de la edición → coincide (sí/no)`.
3. *Dónde atacar:* errores de artículo/sección/página y paráfrasis presentadas como cita literal.

## §9. Imágenes, diagramas y renders
1. Inspecciona visualmente la imagen real; nunca apruebes solo por el código fuente que la genera.
2. Lee texto incrustado letra por letra (ortografía, cifras, nombres) y comprueba que cada nodo y flecha coincidan con el contrato.

## §10. Texto en el chat (sin archivo)
Vuelca el texto a un archivo `.md` en disco antes de auditar y aplica §7 y §8 sobre el archivo real.

## §11. Material de entrenamiento, SOP y exámenes
Recorre el documento como un aprendiz sin contexto previo:
1. Objetivos observables y medibles; cada paso indica quién, qué, con qué herramienta y cómo verifica el cierre.
2. Controles y advertencias de seguridad **antes** del paso peligroso (nunca después). Sin fuente/norma verificable, la seguridad crítica queda `NO VERIFICABLE` para revisión humana.
3. En exámenes: conteo exacto, mapeo pregunta ↔ objetivo, una sola respuesta correcta cotejada contra fuente, distractores plausibles y sin pistas gramaticales.

## §12. Instrucciones, skills y prompts
Recorre paso por paso en orden de ejecución:
1. **Tabla de pasabilidad:** `paso → criterio → qué necesita → quién lo crea (entrada / paso previo / nadie) → pasable (sí/no)`. Un criterio que depende de algo que ningún paso crea o que llega después es `NO PASA`.
2. Verifica que nombres, rutas y formatos coincidan entre pasos y que no queden decisiones ocultas para el ejecutor.
