# Perfil de Dominio: Ingeniería de Software

Carga este perfil cuando el entregable principal sea código, scripts, APIs, automatizaciones, skills/prompts o especificaciones.

## 0. Herramientas de control (clase `control`)
Aplica cuando el código **solo sirve para verificar o medir el producto** (validadores, comparadores, linters propios):
1. **Casos de aceptación cerrados (3–5 criterios):** identidad (sin cambios → "sin cambios"), un cambio legítimo por cada escritor conocido, un cambio prohibido por cada tipo de frontera y cada modo de fallo ya visto.
2. **Tope de 2 rondas y comando único de regresión:** entrega un solo comando que corra todos los casos y salga con `0`. El Director lo corre antes de auditar y el auditor lo ejecuta en lugar de rehacer pruebas a mano.
3. **Separación estricta:** nunca apliques criterios del producto a la herramienta que lo mide. Lo que el auditor detecte fuera de la lista cerrada va como pendiente/observación, no bloquea.

## 1. Disciplina de cambios, TDD y causa raíz
- **Lista blanca de escritura:** define archivos `Crear | Modificar | Eliminar` y confirma que los símbolos citados existen realmente en el repo.
- **Rama / worktree y línea base:** trabaja en rama o `git worktree` separado (obligatorio si varios ejecutores comparten pruebas, build o git) y captura la línea base sin tocar el staging (`git diff <base>` + `git ls-files --others --exclude-standard`).
- **TDD verificable (sin mutantes inventados):** para cada comportamiento exigido, escribe primero una prueba ejecutable que falle por la razón esperada y luego el código mínimo que la pase. Auditable por historial git o registro de corrida en rojo; no se audita con mutantes inventados por el auditor salvo que el contrato los liste uno por uno.
- **Causa raíz antes que arreglo:** reproduce el error, lee el traceback completo, formula y prueba una hipótesis mínima. **Si 3 arreglos seguidos fallan en el mismo punto, detente y reporta `BLOQUEADO`** (suele ser problema de diseño).
- **Reproducir hallazgos antes de corregir:** ante un hallazgo del auditor, reprodúcelo primero; si no reproduce, disputa con evidencia real en vez de corregir "por si acaso".

## 2. Verificación en 6 pasos (antes de invocar al auditor)
1. **Compilación / sintaxis:** build, `py_compile` o parser sin errores.
2. **Tipos:** verificación de tipos (`tsc --noEmit`, `mypy`, etc.) si aplica.
3. **Linter / formato:** reglas intactas (**prohibido editar configuraciones de linter para simular verde**).
4. **Pruebas y regresión:** ejecuta el comando único de regresión antes de auditar; distingue pruebas de capacidad vs regresión y **prohibido debilitar aserciones**.
5. **Seguridad básica:** busca secretos accidentales, entradas no validadas, fallos silenciosos (`catch`/`except` vacíos) o efectos irreversibles sin confirmación.
6. **Cierre Git ("opciones, no acciones"):** al terminar, ofrece al usuario las opciones (integrar localmente, abrir PR o dejar la rama). Prohibido ejecutar `push`, merge a principal o `--force` sin aprobación explícita.

Consulta [verificación por tipo](../references/verificacion-por-tipo.md) §5 para detalles de ejecución.

## 3. Skills, prompts y agentes (instrucciones para IA)
Aplica el mismo principio de prueba que falla primero usando un subagente en contexto limpio:
1. **Antes de editar:** corre el caso de prueba sin la instrucción nueva (o con la versión anterior) y registra el fallo observado.
2. **Después de editar:** corre el mismo caso en un subagente nuevo y comprueba que el fallo desapareció sin romper casos previos.
3. Revisa pasabilidad secuencial según [verificación por tipo](../references/verificacion-por-tipo.md) §12.

## 4. Especificaciones de software
Plantilla mínima (7 secciones): **Problema** · **Estado actual** (con rutas/símbolos reales verificados) · **Propuesta** (interfaces y comportamiento observable) · **Alternativas** (mín. 2 descartadas, incluyendo "no construir" o "reutilizar") · **Riesgos** · **Cómo se mide** · **Fuera de alcance**. Si se activa [revisión profunda](../modules/revision-profunda.md), el lector verifica cero decisiones abiertas al implementador y cotejo real contra el repositorio.
