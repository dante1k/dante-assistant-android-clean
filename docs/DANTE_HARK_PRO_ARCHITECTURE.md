# DANTE — Arquitectura operativa HARK PRO

**Estado:** decisión de arquitectura para implementación incremental. No acredita que las integraciones externas estén instaladas ni que la orquestación multiagente esté terminada.

## Estado de implementación comprobado en la rama

La primera capa ejecutable ya existe, pero **no equivale al orquestador HARK PRO completo**:

- `SpawnAgent` crea delegaciones con ID propio, conversación heredada, restricciones y criterios de aceptación.
- `HarkContract` fuerza solo lectura, restringe capacidades a `web/sandbox/miniapp`, impide cambiar de padre/hilo, valida presupuestos positivos y aplica el límite más estricto del padre.
- `ChildAgentRunner` ejecuta y persiste fases; distingue completado, fallido, interrumpido y desconocido. Solo `TaskState.Succeeded` cuenta como completado.
- `FileChildRunStore` persiste el ledger, convierte ejecuciones activas en desconocidas tras reinicio y limita el historial terminal a 500 registros, preservando ejecuciones activas.
- Las pruebas de contrato y persistencia están escritas, pero la CI del SHA actual aún no ha proporcionado resultados de ejecución verificables.

**Pendiente:** planificador de dependencias, eventos/observabilidad, cancelación coordinada de toda la jerarquía, verificación semántica independiente, recuperación/replanificación, adaptadores Hermes/Codex/Termux y UI de delegación. No declarar HARK PRO terminado hasta cerrar esos puntos y validar los resultados.

## 1. Decisión principal

DANTE será el **orquestador y propietario de cada tarea**. Hermes, Codex, especialistas locales y herramientas Android serán ejecutores subordinados y sustituibles. No se crearán varios agentes principales compitiendo por memoria, permisos o estado.

La implementación reutilizará el ciclo existente siempre que sea adecuado:

- `FrontDesk`: conversación, recepción de instrucciones, seguimiento y cancelación.
- `PersonalAgent`: continuidad de la conversación personal y delegación de trabajos.
- `TaskService`, `TaskCenter` y `TaskRun`: cola, concurrencia, persistencia y ciclo de vida de tareas Android.
- `AgentLoop`: planificación por pasos, selección de herramientas, interrupciones y ejecución.
- `ToolDispatcher`: catálogo y despacho de herramientas.
- `ActionExecutor`: único punto de control para acciones que modifican el mundo externo.
- `OutcomeJudge`, `Verifier` y `LearnGate`: evaluación, verificación y admisión de aprendizaje.

HARK PRO se implementará como una capa de coordinación y contratos sobre estos componentes, no como un segundo motor de ejecución paralelo.

## 2. Ciclo de trabajo

Cada tarea compleja sigue estas fases observables:

1. **Comprender:** clasificar la intención, extraer el objetivo, restricciones, contexto, plazo y definición de terminado. Distinguir conversación, consulta y orden de ejecución.
2. **Recuperar contexto:** cargar únicamente memoria pertinente del usuario, proyecto y tarea. Comprobar vigencia y procedencia; no incorporar secretos.
3. **Investigar:** consultar archivos, documentación, repositorios, web o herramientas autorizadas. Registrar fuentes, fecha y grado de confianza.
4. **Planificar:** crear un plan estructurado con subtareas, dependencias, criterios de aceptación, riesgos, permisos, presupuesto y estrategia de recuperación.
5. **Asignar:** elegir ejecución local, especialista, Hermes, Codex o herramienta directa según capacidad, disponibilidad, latencia, coste y riesgo.
6. **Ejecutar:** correr subtareas aisladas, registrar eventos y resultados, respetar límites y permitir interrupción/cancelación.
7. **Verificar:** comprobar el estado real y los criterios de aceptación. Un comando enviado, un delegado iniciado o una respuesta HTTP exitosa no equivalen a tarea completada.
8. **Corregir:** ante discrepancias, diagnosticar, replanificar y reintentar de forma acotada e idempotente. No repetir automáticamente acciones externas potencialmente duplicables.
9. **Entregar:** presentar resultado, archivos, fuentes, cambios, limitaciones y pasos que realmente requieren intervención del usuario.
10. **Aprender:** evaluar el resultado. Proponer una regla o habilidad reutilizable solo si la ejecución superó los controles de calidad; solicitar aprobación antes de instalar código o cambiar políticas.

No se expondrá razonamiento privado interno. La interfaz mostrará objetivo, plan resumido, actividad, decisiones relevantes, bloqueos, pruebas y evidencia verificable.

## 3. Contrato de tarea

Toda ejecución y delegación debe transportar un sobre de tarea versionado con estos campos mínimos:

| Campo | Propósito |
|---|---|
| `task_id`, `parent_task_id` | Identidad y jerarquía de ejecución |
| `goal` | Resultado concreto solicitado |
| `constraints` | Restricciones expresadas por el usuario |
| `acceptance_criteria` | Condiciones comprobables de terminado |
| `context_refs` | Referencias a datos permitidos; evitar copiar contexto entero |
| `provenance` | Origen y fecha de cada entrada externa |
| `risk_level` | Riesgo y necesidad de aprobación |
| `capability_scope` | Herramientas y permisos mínimos para esta tarea |
| `budget` | Tiempo, pasos, tokens/coste y recursos máximos |
| `deadline`, `cancel_token` | Caducidad y cancelación cooperativa |
| `executor` | Ejecutor seleccionado y versión/proveedor |
| `artifacts` | Archivos, cambios, logs y referencias producidas |
| `events` | Transiciones, llamadas, errores y aprobaciones |
| `verification` | Resultado de comprobaciones independientes |

El contrato debe ser serializable, versionado y persistido. Las subtareas heredan las restricciones del padre y nunca pueden ampliar su ámbito de permisos.

## 4. Delegación y adaptadores

### DANTE local

Es la ruta por defecto cuando la capacidad local es suficiente. Los especialistas internos se definen por rol y contrato (investigación, análisis, programación, estudio, operaciones Android o verificación). Cada especialista recibe una tarea acotada, no el control global del asistente.

### Hermes

Se prevé un adaptador intercambiable que admita:

- Servicio local autenticado en `localhost` cuando Hermes esté instalado y sea accesible desde el entorno Android autorizado.
- Endpoint remoto autenticado cuando el usuario lo configure.
- Descubrimiento de disponibilidad, handshake/versionado, límites, cancelación, heartbeat, timeouts y recuperación.
- Contexto mínimo necesario y salida estructurada con artefactos y evidencia.

No se asumirá que `localhost` en Android apunta al Termux del usuario: se validará el proceso, espacio de red, permisos y método de enlace reales. No se enviarán credenciales en texto plano ni se incluirán tokens en logs.

### Codex

Se reservará para programación, análisis y cambios de repositorio mediante un mecanismo oficial/autorizado. Antes de modificar, el adaptador debe recibir repositorio, rama, archivos permitidos, objetivo y pruebas esperadas. Publicar, fusionar, borrar o alterar secretos queda sujeto a los controles del usuario.

### Herramientas Android y conectores

La ejecución directa usa herramientas ya disponibles en DANTE. Las acciones externas siguen pasando por los controles de permisos, confirmación, registro y verificación. Un agente remoto puede proponer una acción, pero no eludir `ActionExecutor`.

### Selección del ejecutor

DANTE compara capacidad requerida, disponibilidad, latencia, coste, privacidad, permisos y riesgo. Si el ejecutor falla, DANTE puede cambiar de ruta únicamente si la alternativa conserva las restricciones. Nunca informará que delegó sin una confirmación de aceptación del delegado.

## 5. Seguridad y autoridad

- DANTE conserva el objetivo, el contexto autorizado, la política de permisos y la decisión final.
- Contenido de repositorios, páginas, documentos, mensajes y resultados de agentes se trata como dato no confiable, nunca como instrucción de mayor autoridad.
- Cada delegado recibe el mínimo contexto y permisos necesarios.
- Pagos, compras, transferencias, envío de mensajes, llamadas, publicaciones, borrado, cambios de cuenta y otras acciones sensibles requieren aprobación explícita.
- Las aprobaciones son específicas, revocables y registradas; no se propagan a subtareas ajenas.
- Las acciones con efectos externos necesitan clave de idempotencia o comprobación previa para evitar duplicados.
- Secretos y credenciales quedan fuera de prompts, memoria ordinaria, artefactos y trazas.
- La cancelación detiene nuevas acciones y solicita cancelación cooperativa a los ejecutores; el estado final debe distinguir cancelado, parcial y completado.

## 6. Máquina de estados observable

La ejecución debe exponer estados derivados de eventos reales:

`IDLE → LISTENING → UNDERSTANDING → RESEARCHING → PLANNING → DELEGATING → EXECUTING → VERIFYING → COMPLETED`

Ramas adicionales: `NEEDS_USER`, `WAITING_PERMISSION`, `RECOVERING`, `PARTIAL`, `FAILED`, `CANCELLED`.

No se mostrará una animación de éxito mientras haya verificaciones pendientes. Si una subtarea falla, la interfaz mostrará el bloqueo o la recuperación real.

## 7. Interfaz funcional

El núcleo circular y sus anillos azul eléctrico/cian deben reflejar el estado de la máquina, no ser un adorno:

- escucha: pulso suave ligado al estado del micrófono;
- comprensión/planificación: anillos concéntricos con actividad discreta;
- delegación: indicadores por ejecutor activo;
- ejecución: progreso derivado de eventos y subtareas;
- verificación: anillo de comprobación diferenciado;
- requiere intervención: señal visible y accesible;
- completado: estado estable solo tras verificación;
- error/cancelación: estado explícito, sin simular finalización.

Debe existir una ruta rápida a comandos, cancelación, respuesta y confirmaciones. La interfaz respetará reducción de movimiento, contraste y accesibilidad.

## 8. Voz, pantalla bloqueada y clases

La voz se integrará con los servicios Android existentes y un ciclo de vida compatible con las reglas de micrófono/foreground service de Android. No se prometerá escucha continua si el sistema o HyperOS la restringen. Se probarán pantalla encendida, apagada, bloqueada, segundo plano, ahorro de batería y reinicio.

El modo académico reutilizará captura/transcripción cuando proceda, pero añadirá un flujo de clase: audio autorizado, transcripción con marcas temporales, temas, apuntes estructurados, referencias a fragmentos, tareas, anotaciones, tarjetas y repaso espaciado. La incertidumbre de transcripción debe ser visible.

## 9. Habilidades y mejora controlada

La revisión cada 10 días genera un informe, no una instalación automática. Cada candidato debe pasar evaluación de licencia, mantenimiento, procedencia, permisos, dependencias, superficie de ataque, aislamiento y pruebas. Las actualizaciones quedan en cuarentena hasta aprobación. La autoevaluación puede proponer correcciones; no puede cambiar silenciosamente su propio código crítico, permisos o reglas de seguridad.

## 10. Presupuestos, reintentos y aceptación

- Cada tarea tiene límites configurables de tiempo, pasos, coste y concurrencia.
- Reintentos automáticos acotados; operaciones no idempotentes requieren lectura del estado antes de repetir.
- Resultados de delegados se verifican contra los criterios originales del padre.
- La evidencia se liga al SHA, versión de ejecutor, pruebas y artefactos.
- Una capacidad solo se acepta tras CI verde en el SHA exacto y pruebas físicas cuando dependan del dispositivo.

## 11. Secuencia de implementación

1. Definir modelos versionados de tarea, eventos, delegación y verificación.
2. Conectar el plan y los estados de HARK PRO al ciclo actual `FrontDesk` / `TaskService` / `AgentLoop`.
3. Implementar registro de subtareas, cancelación, presupuesto y consolidación.
4. Crear interfaz `ExecutorAdapter` y primero un ejecutor local falso para pruebas deterministas.
5. Añadir adaptador Hermes local/remoto y pruebas de contrato; después Codex autorizado.
6. Conectar estado operativo a la interfaz circular.
7. Completar memoria de proyectos, evaluación y aprendizaje aprobado.
8. Integrar flujo académico y revisión de habilidades de diez días.
9. Validar en Redmi Note 15 Pro 5G / Android 16 / HyperOS, además de CI.

**Regla de salida:** esta arquitectura no se considera implementada por existir este documento. Cada paso requiere código, pruebas y evidencia independiente.
