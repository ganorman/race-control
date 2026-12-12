# Reglas de mantenimiento de Race Control

Este archivo define las invariantes internas para mantener el repositorio limpio, ligero y portable.

1. **Idioma y neutralidad:** toda la documentación y las skills del repositorio se redactan en español neutro. En tiempo de ejecución, las respuestas al usuario se adaptan automáticamente al idioma de su conversación.
2. **Cero datos privados:** está estrictamente prohibido guardar rutas locales de usuario, nombres propios privados, marcas corporativas o configuraciones personales dentro del plugin. Las preferencias individuales viven fuera del repositorio en un archivo local opcional basado en [la plantilla de configuración de usuario](templates/config-usuario.ejemplo.md).
3. **Neutralidad de plataforma y plan:** el núcleo (`skills/`, `agents/`, `templates/`) no asume una plataforma fija, un sistema operativo concreto ni topes fijos de suscripción. Todo detalle específico de proveedor vive en [los adaptadores](adapters/matriz-plataformas.md) y todo límite de cuota vive en [el módulo de guardia de presupuesto](modules/guardia-presupuesto.md).
4. **Límites estrictos de tamaño (prevención de dilución de instrucciones):**
   - `skills/race-control/SKILL.md`: máximo **12,500 bytes** y **150 líneas**.
   - Cada skill especialista (`auditar`, `delegar`, `explorar`, `consejo`, `aprender`, `selector-modelo`): máximo **6,500 bytes** y **110 líneas**.
   - Si una sección crece por detalles operativos, muévela a `modules/`, `profiles/` o `references/` y enlázala bajo demanda.
5. **Regla de valor verificable:** ninguna regla o restricción nueva puede entrar al núcleo sin un escenario en [la matriz de escenarios](tests/escenarios.md) que falle sin ella y pase con ella.
6. **Rutas portables (estándar relativo al archivo):** todo enlace Markdown interno debe resolverse de forma relativa al archivo que lo contiene (por ejemplo `../../references/catalogo-modelos.md` desde `skills/*/SKILL.md` o `../modules/...` desde `adapters/*.md`) y permanecer dentro del repositorio.
7. **Validación obligatoria antes de cualquier commit:** ejecutar `python tests/validar_plugin.py` y confirmar `0` errores y consistencia de versión (`2.0.0`).
