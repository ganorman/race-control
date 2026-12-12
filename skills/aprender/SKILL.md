---
name: "aprender"
description: "Retrospectiva controlada al cierre de un trabajo: destila lecciones en formato patrón, evita duplicados, promueve de proyecto a config personal solo tras recurrencia y exige aprobación humana."
---

# Aprender — Mejora Continua Controlada

Skill opcional para capturar conocimiento útil al cerrar un trabajo o resolver un incidente, evitando inflar reglas con parches de una sola vez o contaminación entre proyectos distintos.

## 1. Principios de seguridad y control

- **Cero auto-promoción silenciosa:** ninguna lección se convierte en regla permanente sin aprobación explícita del usuario.
- **Separación de alcance:** distingue siempre entre aprendizaje **del proyecto actual** y aprendizaje **general/personal** (en `.race-control.md` o `~/.race-control.md`).
- **Regla anti-inflación:** ninguna regla nueva puede entrar al propio plugin sin un caso de prueba concreto que **falle sin ella y pase con ella** (registrable en [los escenarios de prueba](../../tests/escenarios.md)).

## 2. Flujo de destilación al cierre

1. **Detectar candidatos reales:** revisa qué falló en auditorías (`NO PASA`, `OSCILACIÓN`, `DEFECTUOSO`), qué causó retrabajo, qué supuesto `[UNVERIFIED]` resultó falso o qué atajo funcionó mejor de lo previsto.
2. **Formatear cada candidato como patrón accionable:**
   - **Qué ocurrió:** síntoma concreto observado.
   - **Causa raíz:** por qué falló el proceso o la instrucción.
   - **Señal de alerta:** cómo detectarlo temprano en el futuro.
   - **Acción propuesta:** cambio exacto y dónde viviría.
3. **Deduplicar contra lo ya existente:** revisa el contrato/configuración actual y los invariantes del plugin para no repetir reglas existentes con otras palabras.
4. **Clasificar en 4 veredictos:**
   - `guardar`: patrón nuevo de alto valor → proponer ubicación (proyecto o config personal).
   - `mejorar`: ajusta o precisa una regla existente.
   - `absorber`: se fusiona dentro de una regla o perfil ya existente (cero líneas extra).
   - `descartar`: caso único irrepetible, obvio o cubierto ya por el flujo normal.
5. **Promoción escalonada (proyecto → global):**
   - Primera ocurrencia: se queda **solo en la bitácora del proyecto** (si aporta).
   - **≥2 ocurrencias en proyectos distintos:** candidato válido para promover a tu configuración personal global (`.race-control.md` / `~/.race-control.md`) o a un perfil de dominio del plugin, previa aprobación.
   - Incluye fecha de verificación para evitar que memoria obsoleta degrade futuros ciclos.
