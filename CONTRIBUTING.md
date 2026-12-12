# Cómo contribuir a Race Control

Race Control está diseñado para mantenerse ligero, neutral y aplicable a cualquier persona, sistema operativo y plataforma de IA.

## Qué se acepta bien
- **Nuevos adaptadores de plataforma** en `adapters/` con capacidades verificadas (`Nativo | Adaptador | Instructivo`) y comandos reales documentados.
- **Nuevos perfiles de dominio** en `profiles/` (por ejemplo datos, diseño UI o finanzas) sin marcas privadas ni dependencias obligatorias.
- **Actualizaciones del catálogo** en [el catálogo de modelos](references/catalogo-modelos.md) con fecha de verificación y fuente oficial o de benchmark verificable.
- **Escenarios de presión** en [los escenarios de cumplimiento](tests/escenarios.md) que demuestren fallos reales.

## Criterios mínimos antes de proponer cambios
1. Todo el contenido general debe estar en español neutro y libre de rutas locales o datos privados.
2. Ninguna regla nueva entra al núcleo sin un caso demostrable que falle sin ella y pase con ella.
3. No introducir límites de suscripción ni bloqueos de plataforma en las skills del núcleo; cualquier límite económico pertenece a [la guardia de presupuesto](modules/guardia-presupuesto.md).
4. Ejecutar `python tests/validar_plugin.py` y confirmar código de salida `0`.
