# Perfil de Dominio: Ingeniería de Software

Carga este perfil cuando el entregable principal sea código, scripts, APIs, automatizaciones o plugins.

## 1. Disciplina de cambios y línea base
- **Lista blanca de escritura:** antes de editar, define archivos `Crear | Modificar | Eliminar` y confirma que los símbolos existentes citados existen realmente en el repo.
- **Paralelismo en código:** si varios ejecutores editan código a la vez, usa ramas o `git worktree` separados por tarea.
- **Línea base de auditoría:** captura el commit inicial y los archivos sucios previos sin tocar el staging (`git diff <base>` + `git ls-files --others --exclude-standard`) para auditar exactamente los cambios de la tarea.

## 2. Verificación en 6 pasos (antes de invocar al auditor)
1. **Compilación / sintaxis:** build o `py_compile` / parser sin errores.
2. **Tipos:** verificación de tipos (`tsc --noEmit`, `mypy`, etc.) si aplica.
3. **Linter / formato:** reglas del proyecto intactas (**prohibido editar configuraciones de linter para simular verde**).
4. **Pruebas + cobertura / regresión:** ejecutar suite real; distinguir pruebas de capacidad vs regresión y **prohibido debilitar aserciones**.
5. **Seguridad básica:** buscar secretos accidentales, entradas no validadas o `catch` vacíos / fallos silenciosos (errores tragados, falta de timeouts o rollback).
6. **Limpieza opcional ("de-sloppify"):** pasada corta antes de auditar para retirar código muerto, comentarios redundantes o tests artificiales.
