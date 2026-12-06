# DANTE — Matriz de trazabilidad de requisitos

**Línea base:** `docs/DANTE_MASTER_REQUIREMENTS.md`  
**Rama de implementación actual:** `dante/phase-1-identity-foundation` (la línea base original se registró en `dante/product-requirements-baseline`).  
**Estado inicial:** todos los requisitos pendientes de auditoría.  
**Regla:** actualizar esta matriz en el mismo cambio que modifique el estado de un requisito. Añadir rutas de código, commit SHA, pruebas, artefactos y evidencia de dispositivo.

| ID | Área | Estado inicial | Evidencia / observaciones |
|---|---|---|---|
| DNT-UI-001 | Identidad DANTE | EN DESARROLLO | Rama `dante/phase-1-identity-foundation`: nombre Gradle, etiqueta Android, variantes Dev/Logs, README, recursos localizados, personalidad predeterminada y prompts del agente usan DANTE. `applicationId`/namespace y nombres internos aún conservan identificadores heredados por ADR-001; el manifiesto ya referencia `Theme.DANTE`. Prueba `tools/dante/test_identity.py`; falta auditoría visual completa y migración de paquete/firma. |
| DNT-UI-002 | Lenguaje visual | EN DESARROLLO | Tema `Theme.DANTE` claro/oscuro, vector `dante_launcher_art` y núcleo visual inicial; falta inspección en varios tamaños/densidades y dispositivo físico. |
| DNT-UI-003 | Interfaz propia | PENDIENTE DE AUDITORÍA | |
| DNT-UI-004 | Nombre configurable | EN DESARROLLO | `PersonaStore`, `PersonaScreen` y `PersonaPrompt` persisten y aplican un nombre configurable; valor predeterminado DANTE. `SelfConfigImpl` expone `assistant_name` mediante `settings_list/settings_set` cuando `FeatureFlags.persona()` está activo y el usuario activa `settings_self_config`; validación y persistencia cubiertas por `SelfConfigImplTest`, `PersonaStoreTest` y `PersonaPromptTest`. Falta prueba de voz end-to-end en dispositivo. |
| DNT-VOZ-001 | Invocación por voz | HEREDADO | `app/voice/`, `app/assist/`; falta adaptar y validar para DANTE. |
| DNT-VOZ-002 | Respuesta hablada | HEREDADO | `app/voice/` incluye TTS y proveedores; falta prueba end-to-end DANTE. |
| DNT-VOZ-003 | Pantalla bloqueada / segundo plano | PENDIENTE DE AUDITORÍA | No hay prueba física de pantalla bloqueada en Redmi/HyperOS. |
| DNT-VOZ-004 | Interrupción y continuidad | HEREDADO | El ciclo de tareas permite inserción/cancelación/continuidad; validar UX DANTE. |
| DNT-VOZ-005 | Llamadas asistidas | HEREDADO | `app/calls/`, `app/voicecall/`; revisar consentimiento y probar en dispositivo. |
| DNT-AG-001 | Planificación y descomposición | HEREDADO | `core/agent/AgentLoop.kt`, `core/frontdesk/FrontDesk.kt`, `core/personal/PersonalAgent.kt`. |
| DNT-AG-002 | Razonamiento y herramientas | HEREDADO | `ModelRouter`, `ModelCaller`, `ToolDispatcher`; adaptar selección de herramientas a HARK PRO. |
| DNT-AG-003 | Delegación multiagente | EN DESARROLLO | `spawn_agent`, `HarkContract`, `ChildAgentRunner`, `RunToolStage` y `FileChildRunStore`: contrato padre-hijo de solo lectura, allowlist `web/sandbox/miniapp`, misma conversación, IDs distintos, presupuestos positivos y heredados, restricciones/criterios persistidos y resultados fallidos no marcados como completados. El historial persistente conserva ejecuciones activas y limita registros terminales a 500. Pruebas `HarkContractTest`, `ChildRunsTest` y `FileChildRunStoreTest`. Pendiente planificador/observabilidad HARK, verificación semántica y adaptadores Hermes/Codex/Termux. |
| DNT-AG-004 | Verificación de resultados | HEREDADO | `OutcomeJudge`, run events y reportes; falta medir aceptación DANTE. |
| DNT-AG-005 | Recuperación y replanificación | HEREDADO | Hay recuperación de contexto/tareas y failover; validar casos reales. |
| DNT-AG-006 | Modos de autonomía | HEREDADO | Hay controles de aprobación/modos; revisar alcance de cada acción sensible. |
| DNT-AG-007 | Historial de ejecución | HEREDADO | Task timeline, run trace, outbox e historial; adaptar interfaz y auditoría. |
| DNT-AND-001 | Control del dispositivo | HEREDADO | `core/cap/phone/`, `app/cap/phone/`, servicio de accesibilidad. |
| DNT-AND-002 | Automatización de aplicaciones | HEREDADO | Automatización de interfaz y virtual display; requiere pruebas por app. |
| DNT-AND-003 | Contexto de pantalla | HEREDADO | Lectura de pantalla/contexto y pruebas `ScreenInspectDeviceTest`. |
| DNT-AND-004 | Funciones del sistema | HEREDADO | Herramientas de calendario, alarmas, notificaciones y ajustes; auditar permisos. |
| DNT-AND-005 | Ejecución en segundo plano | HEREDADO | Servicios foreground, TaskService y recuperación; validar restricciones Android 16. |
| DNT-AND-006 | Compatibilidad objetivo | PENDIENTE DE AUDITORÍA | |
| DNT-MEM-001 | Memoria persistente | HEREDADO | `MemoryStore`, `EncryptedMemoryFile`, `FileProfileBackend`. |
| DNT-MEM-002 | Memoria contextual | HEREDADO | `MemoryContext`, `MemoryIndex`, `TaskMemoryIndex`; revisar aislamiento y relevancia. |
| DNT-MEM-003 | Consentimiento y privacidad | HEREDADO | `SensitiveFilter`, memoria cifrada y controles; auditar exportación/borrado. |
| DNT-MEM-004 | Preferencias aprendidas | HEREDADO | Extracción/edición y preferencias existen; validar confirmación y revocación. |
| DNT-MEM-005 | Continuidad de tareas | HEREDADO | Estado de tareas y memoria de tareas persistentes; validar recuperación tras muerte de proceso. |
| DNT-SK-001 | Catálogo de habilidades | HEREDADO | `PersonalSkills`, `SkillDrafter`, catálogo y pantallas. |
| DNT-SK-002 | Investigación de habilidades | PENDIENTE DE AUDITORÍA | Hay importación/fetch de skills; falta investigación automática y ranking de repositorios. |
| DNT-SK-003 | Instalación controlada | HEREDADO | `SkillImport` genera borradores pendientes de aceptación; revisar todas las rutas de instalación. |
| DNT-SK-004 | Aislamiento de habilidades | HEREDADO | Sandbox Alpine y scripts; requiere auditoría de aislamiento y permisos. |
| DNT-SK-005 | Autoevaluación y evolución | PENDIENTE DE AUDITORÍA | Hay evaluación de resultados/aprendizaje, no un ciclo autónomo DANTE de autoevaluación acreditado. |
| DNT-SK-006 | Revisión periódica (10 días) | PENDIENTE DE AUDITORÍA | No se encontró una tarea recurrente de revisión de skills cada 10 días. |
| DNT-SK-007 | Enseñanza de procedimientos | PENDIENTE DE AUDITORÍA | |
| DNT-INT-001 | Integración Hermes | PENDIENTE DE AUDITORÍA | No se localizó adaptador Hermes en el inventario inicial. |
| DNT-INT-002 | Integración Codex | PENDIENTE DE AUDITORÍA | No se localizó integración Codex runtime; leer formatos Codex no es integración. |
| DNT-INT-003 | MCP y conectores | HEREDADO | Cliente/servidor MCP, conectores y relay disponibles. |
| DNT-INT-004 | Mensajería externa / WhatsApp | HEREDADO | Canales WeChat/Telegram/Discord/Slack; no se encontró adaptador WhatsApp Business API. |
| DNT-INT-005 | Navegación e investigación web | HEREDADO | Navegador, búsqueda web y referencias; integrar flujo HARK PRO. |
| DNT-ACA-001 | Asistente de estudio | PENDIENTE DE AUDITORÍA | No se acreditó un sistema completo de tutoría/seguimiento académico. |
| DNT-ACA-002 | Transcripción y apuntes | HEREDADO | Transcripción de audio genérica; faltan flujo de clases, temas y apuntes. |
| DNT-ACA-003 | Referencias y fuentes | PENDIENTE DE AUDITORÍA | Hay referencias web, falta gestión bibliográfica académica trazable. |
| DNT-ACA-004 | Seguimiento académico | PENDIENTE DE AUDITORÍA | Falta repaso espaciado y seguimiento académico integrado. |
| DNT-ACA-005 | Archivos académicos | HEREDADO | Gestión de archivos, PDF, imágenes, tablas y sandbox. |
| DNT-TOOLS-001 | Gestión de archivos | HEREDADO | File browser, workspace y operaciones de archivos. |
| DNT-TOOLS-002 | Navegador | HEREDADO | Browser, descargas autenticadas y automatización web. |
| DNT-TOOLS-003 | Entorno de ejecución | HEREDADO | Sandbox Python/Node/shell; auditar aislamiento. |
| DNT-TOOLS-004 | Automatizaciones programadas | HEREDADO | Triggers, scheduled tasks y workflow runtime. |
| DNT-TOOLS-005 | Generación y validación de artefactos | HEREDADO | Exportación y generación de artefactos; falta verificación de entregables DANTE. |
| DNT-SEC-001 | Gestión de secretos | HEREDADO | Keystore y stores cifrados presentes; faltan secret scan, mapa de tokens MCP y pruebas de revocación. Ver `docs/DANTE_SECURITY_AUDIT.md` SEC-05. |
| DNT-SEC-002 | Permisos mínimos | PENDIENTE DE AUDITORÍA | Manifiesto amplio: SMS, llamadas/registros, contactos, ubicación de fondo, audio/cámara, almacenamiento, estadísticas de uso, instalación y Health Connect. `network_security_config.xml` permite HTTP en claro globalmente y confía en CA de usuario. Ver `docs/DANTE_SECURITY_AUDIT.md` SEC-01/02; falta matriz permiso-función y política de red. |
| DNT-SEC-003 | Aprobación de acciones sensibles | HEREDADO | Approval gates y notificaciones de confirmación; auditar operaciones sensibles. |
| DNT-SEC-004 | Registro auditable | HEREDADO | Run events, detailed traces e historial. |
| DNT-SEC-005 | Defensa ante instrucciones maliciosas | PENDIENTE DE AUDITORÍA | Contrato HARK etiqueta restricciones/criterios y resultados de hijos como datos no confiables; falta prueba adversarial en web, archivos, MCP, sandbox, habilidades y agentes. Ver `docs/DANTE_SECURITY_AUDIT.md` SEC-08. |
| DNT-SEC-006 | Actualizaciones seguras | HEREDADO | APK integrity/updater y verificación de descargas; revisar cadena de firma. |
| DNT-SEC-007 | Privacidad local | PENDIENTE DE AUDITORÍA | Falta mapa de datos local/remoto y retención por proveedor. |
| DNT-QA-001 | Compilación reproducible | HEREDADO | Gradle wrapper y versiones fijadas; ejecutar compilación reproducible. |
| DNT-QA-002 | Pruebas automatizadas | HEREDADO | Suites JVM, CLI, relay e instrumentadas presentes; no implica que hayan pasado en este SHA. |
| DNT-QA-003 | Pruebas físicas en dispositivo | PENDIENTE DE AUDITORÍA | No hay evidencia de pruebas físicas en el Redmi objetivo. |
| DNT-QA-004 | Integración continua | HEREDADO | Workflow CI existe; no se observó ejecución para el PR/commit actual. |
| DNT-QA-005 | APK verificable | EN DESARROLLO | Workflow modificado para adjuntar APK debug en ramas `dante/**`; pendiente ejecución exitosa. |
| DNT-QA-006 | Criterio de terminado | PENDIENTE DE AUDITORÍA | Ningún requisito crítico aceptado todavía. |


| DNT-UI-005 | Núcleo/anillos animados por estado | EN DESARROLLO | Centro de la nebulosa heredada adaptado a núcleo DANTE con anillos azul eléctrico/cian; pendiente CI y revisión visual. |
| DNT-UI-006 | Comandos directos y respuesta ágil | PENDIENTE DE AUDITORÍA | |
| DNT-UI-007 | Cambio de nombre por voz | EN DESARROLLO | Ruta implementada mediante `SelfConfigImpl` (`assistant_name`) y herramientas `settings_list/settings_set`; requiere que la función de personalidades esté activa y que el usuario habilite previamente `settings_self_config`. Validación de nombre y persistencia con pruebas unitarias; falta prueba de invocación por voz y confirmación end-to-end. |
| DNT-AG-008 | Método de trabajo HARK PRO | EN DESARROLLO | Disciplina HARK PRO incorporada en `core/src/main/resources/prompts/capabilities/general.md`; contratos ejecutables en `HarkContract.kt`, `ChildRuns.kt` y `FileChildRunStore.kt`. El contrato verifica procedencia, padre, ID distinto, misma conversación, allowlist de capacidades, solo lectura y presupuestos positivos heredados; persiste restricciones y criterios. El historial conserva hijos activos y limita el historial terminal a 500 registros. Pruebas `HarkContractTest`, `ChildRunsTest` y `FileChildRunStoreTest`; pendientes los resultados CI del SHA final. Siguen pendientes: coordinador HARK completo, planificación/observabilidad, verificación semántica independiente, recuperación/replanificación integral y adaptadores Hermes/Codex/Termux. |
| DNT-AG-009 | Autoevaluación controlada | PENDIENTE DE AUDITORÍA | |
| DNT-INT-006 | Hermes local/remoto y delegación automática | PENDIENTE DE AUDITORÍA | |
| DNT-INT-007 | Codex y Termux | PENDIENTE DE AUDITORÍA | |
| DNT-ACA-006 | Clases: transcripción y apuntes estructurados | PENDIENTE DE AUDITORÍA | |
| DNT-ACA-007 | Anotaciones y refuerzo de estudio | PENDIENTE DE AUDITORÍA | |
| DNT-SK-008 | Investigación de habilidades en GitHub | PENDIENTE DE AUDITORÍA | |
| DNT-SK-009 | Actualización validada de habilidades | PENDIENTE DE AUDITORÍA | |

## Registro de evidencia por requisito

Para cada requisito, registrar:

- **Implementación:** rutas de archivos y componentes responsables.
- **Commit:** SHA exacto que incorpora el cambio.
- **Pruebas:** comandos, suites, resultado y enlace al workflow.
- **Dispositivo:** modelo, Android/ROM, permisos y condiciones de prueba.
- **Resultado:** evidencia reproducible, capturas o logs sin secretos.
- **Limitaciones:** dependencias de APIs, políticas del sistema operativo o proveedores.
- **Aprobación:** fecha y criterio de aceptación.

## Criterios de avance

- No cambiar a IMPLEMENTADO sin revisar el código.
- No cambiar a CI APROBADO sin workflow exitoso en el SHA exacto.
- No cambiar a VALIDADO EN DISPOSITIVO sin prueba física documentada.
- No cambiar a ACEPTADO sin cumplir el criterio del requisito y conservar evidencia.
- Un fallo en CI reabre los requisitos afectados; una APK antigua no valida un commit nuevo.
