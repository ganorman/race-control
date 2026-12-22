# Módulo Opt-In: Guardia de Presupuesto y Cuota

> **Estado por defecto: APAGADO.** Race Control prioriza **calidad y eficiencia**. Activa este módulo solo si operas bajo límites estrictos de suscripción (p. ej. ventanas de 5 h / 7 días), presupuesto API fijo o deseas reducir consumo de tokens.

## Reglas al activarse (en `.race-control.md` o explícitamente en la sesión)

1. **Tope de concurrencia configurable:** limita el número máximo de ejecutores paralelos simultáneos según tu capacidad (por defecto 2–4 si tienes cuota ajustada).
2. **Freno de cuota (umbral configurable, p. ej. 80 %):** si el host reporta uso cercano al límite de ventana o presupuesto, pasa a señal `Amarilla`, reduce el paralelismo a 1 y prioriza tareas de mayor impacto o delegación externa.
3. **Ruta crítica frente a fecha fija:** cuando exista una fecha límite en el contrato y cuota acotada, calcula hacia atrás cada paso (ejecución, auditoría, aprobación humana) con su duración y holgura. Mide consumo real por oleada (uso antes y después) y comprueba al cierre de cada oleada si cabe antes del reinicio de cuota; si no cabe, avisa de inmediato con 3 opciones: **mover fecha**, **recortar alcance** o **reservar la cuota restante solo para la ruta crítica**.
4. **Tiering económico:** aplica la regla de Pareto de [el catálogo](../references/catalogo-modelos.md) eligiendo el nivel mínimo suficiente (`Haiku 5.5` / `gemini-4-hydrogen` / `GPT-6 Luna` / `DeepSeek V4.1 Flash`) para tareas 100 % especificadas, reservando modelos tope para arquitectura y auditoría crítica.
5. **Presupuesto de rondas y costo visible:** registra el contador de rondas totales del trabajo en [la plantilla de estado](../templates/estado.md). Al alcanzar el tope de rondas, aplica la contención de [`auditar`](../skills/auditar/SKILL.md) §3.4: muestra el consumo acumulado antes de pedir aprobación para cualquier encargo derivado único de 1 ronda (sin derivados recursivos).
