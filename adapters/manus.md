# Adaptador: Manus AI

## 1. Rol recomendado en Race Control
- Manus AI opera en un **contenedor autónomo en la nube con navegador real**. Es ideal como **bahía externa especializada** para:
  - Investigación web profunda con navegación interactiva y extracción de fuentes públicas.
  - Generación autónoma de prototipos web o borradores iniciales de presentaciones.
- **No lo uses como Director local de repositorios privados** ni envíes archivos confidenciales o credenciales a su contenedor cloud.

## 2. Perfiles y control
- No utiliza parámetro manual de `effort`; selecciona el perfil adecuado:
  - **`Manus Lite`:** investigaciones acotadas o consultas rápidas.
  - **`Manus Max`:** tareas largas, síntesis extensas o flujos con múltiples pasos web.
  - **`BYOK`:** cuando prefieras usar tus propias claves de proveedor.

## 3. Retorno e integración
- Exige siempre al final del prompt el retorno estructurado de [`../templates/retorno.md`](../templates/retorno.md) con enlaces/fuentes verificables.
- Todo artefacto descargado desde Manus entra bajo `trust: unreviewed` según [seguridad externa](../modules/seguridad-externa.md) y pasa por [`auditar`](../skills/auditar/SKILL.md) antes de integrarse.
