# DANTE — Inventario de capacidades heredadas y brechas

**Fecha:** 2026-12-05  
**Base auditada:** `main` en `a8133a03fb2fd0ed398ae399e973eb83947ed681`.  
**Rama de implementación revisada:** `dante/phase-1-identity-foundation` (la auditoría de base sigue referida al commit original de `main`).  
**Alcance:** inventario estático de rutas, clases y documentación. No acredita ejecución funcional ni aceptación para DANTE.

## 1. Diagnóstico ejecutivo

El repositorio contiene una base Android considerable y técnicamente organizada, no un proyecto vacío. La inspección del árbol identifica 5.946 entradas, aproximadamente 1.024 archivos Kotlin en el módulo Android y 645 archivos Kotlin en el código principal de `:core`, además de módulos auxiliares, herramientas, documentación y pruebas.

La decisión correcta es **conservar y adaptar las capacidades útiles**, no reescribirlas sin motivo. La base original de `main` era Mika; en la rama revisada ya se adaptaron la identidad visible, los prompts principales, el launcher y el tema Android a DANTE. Persisten `applicationId`/namespace, paquetes internos y componentes de procedencia heredada, que requieren una migración planificada. No se puede presentar como DANTE terminado hasta completar la separación del producto, validar la seguridad y probarlo en el dispositivo objetivo.

## 2. Inventario por capacidad

| Área | Evidencia encontrada en la base | Estado de auditoría | Trabajo DANTE pendiente |
|---|---|---|---|
| Ciclo de agente y uso de herramientas | `core/agent/AgentLoop.kt`, `ModelCaller.kt`, `ModelRouter.kt`, `ToolDispatcher`, `core/frontdesk/FrontDesk.kt` | HEREDADO | Revisar el ciclo completo, adaptar prompts/políticas a HARK PRO, hacer visible planificación y verificación, medir calidad. |
| HARK PRO — delegación inicial | `SpawnAgent`, `HarkContract`, `ChildAgentRunner`, `FileChildRunStore` | IMPLEMENTACIÓN PARCIAL | Contrato padre-hijo, allowlist, solo lectura, presupuestos y ledger acotado; faltan coordinador completo, eventos, cancelación jerárquica, verificación independiente y adaptadores externos. |
| Asistente personal | `core/personal/PersonalAgent.kt`, `app/personal/` | HEREDADO | Adaptar personalidad, nombre, contexto, panel y flujos de delegación a DANTE. |
| Tareas y ejecución concurrente | `app/task/TaskService.kt`, `TaskCenter`, `core/run/` | HEREDADO | Verificar recuperación, cola, cancelación, límites y reporte en la UX DANTE. |
| Control de aplicaciones Android | `core/cap/phone/`, `app/cap/phone/`, `app/a11y/`, `app/assist/` | HEREDADO | Revisar permisos y compatibilidad; pruebas físicas en Redmi/HyperOS. |
| Pantalla virtual y contexto visual | `app/cap/phone/a11y/`, `app/cap/phone/display/`, pruebas `VirtualDisplayWindowingDeviceTest` y `ScreenInspectDeviceTest` | HEREDADO | Validar estabilidad y privacidad; integrar indicadores visuales DANTE. |
| Voz y reconocimiento | `app/voice/`, `app/assist/`, `Transcriber.kt`, ASR streaming y modelos locales/proveedor | HEREDADO | Rediseñar la interacción; probar micrófono y reanudación en segundo plano/pantalla bloqueada. |
| Llamadas asistidas | `app/calls/`, `app/voicecall/`, `core/calls/` | HEREDADO | Revisar consentimiento, audio, reglas de respuesta y cumplimiento legal. |
| Memoria persistente | `core/learn/memory/MemoryStore.kt`, `MemoryExtractor.kt`, `MemoryIndex.kt`, `app/memory/EncryptedMemoryFile.kt` | HEREDADO | Adaptar controles y UX DANTE; auditar cifrado, borrado, exportación y aislamiento por perfil. |
| Habilidades personales | `core/learn/skills/PersonalSkills.kt`, `SkillDrafter.kt`, `SkillImport.kt`, `SkillDiscovery.kt`, `SkillFollow.kt` | HEREDADO | Revisión de procedencia, catálogo DANTE, permisos, pruebas y política de actualización. |
| Importación de habilidades de terceros | `SkillDiscovery`, `SkillImporter`, metadatos Codex `agents/openai.yaml`, rutas `.codex/skills` | HEREDADO | Crear revisión de seguridad, scoring, cuarentena y aprobación. Leer formato Codex no equivale a integración con Codex. |
| Sandbox de scripts | `app/cap/sandbox/`, `core/cap/sandbox/`, `docs/dev/skill-scripts.md` | HEREDADO | Auditar límites, red, archivos, procesos, dependencias y aislamiento real. |
| MCP y conectores | `core/cap/mcp/`, `app/mcp/`, `companions/relay/` | HEREDADO | Adaptar interfaz y marca; revisar autenticación, permisos y flujos de exposición remota. |
| CLI de escritorio/compañero | `companions/mika/`, `companions/relay/` | HEREDADO | Decidir su nombre/paquete DANTE y compatibilidad; no romper clientes existentes. |
| Navegador e investigación | `app/browser/`, `core/cap/web/`, búsqueda y extracción de fuentes | HEREDADO | Integrar workflow HARK PRO, citas, evaluación de fuentes y trazabilidad. |
| Archivos y entorno de trabajo | `core/workspace/`, `app/files/`, sandbox Python/Node/shell | HEREDADO | Adaptar UX y permisos; validar conversiones y entregables. |
| Transcripción de audio | `core/cap/transcribe/AudioTranscribe.kt`, `Transcriber.kt`, skill `content-transcribe` | HEREDADO | Construir flujo de clases: marcas temporales, temas, apuntes, referencias, anotaciones y repaso. |
| Canales de mensajería | Adaptadores de WeChat, Telegram, Discord y Slack | HEREDADO | Evaluar canales autorizados y UX DANTE. No se encontró adaptador WhatsApp API en el inventario inicial. |
| Automatización programada | `core/trigger/`, `app/task/`, workflows | HEREDADO | Añadir gobernanza, cadencia y panel de revisión de habilidades cada 10 días. |
| CI y pruebas | `.github/workflows/ci.yml`, suites JVM, instrumentadas, relay y CLI | HEREDADO | Activar y comprobar CI en ramas DANTE; generar artefacto vinculado al SHA probado. |
| Integración Hermes | No se localizaron módulos o referencias explícitas en el inventario inicial | PENDIENTE | Diseñar adaptador local/externo autenticado y probar delegación end-to-end. |
| Integración Codex runtime | No se localizaron módulos o referencias explícitas de ejecución Codex | PENDIENTE | Definir mecanismo oficial de conexión; el soporte de formato de habilidades Codex no cuenta como integración. |
| Termux | No se identificó integración explícita en la inspección inicial | PENDIENTE | Validar opciones de comunicación e instalación en Android/Termux. |
| HARK PRO | No se identificó workflow nombrado o contrato específico | PENDIENTE | Formalizar el ciclo operativo acordado en requisitos, implementarlo y probarlo. |
| Autoevaluación autónoma | Hay evaluación de resultados y aprendizaje de habilidades, pero no se acreditó un ciclo DANTE completo de autoevaluación y mejora | PENDIENTE | Implementar evaluación contra objetivo, análisis de brechas, propuesta de corrección y aprobación. |
| Revisión de habilidades cada 10 días | No se encontró planificador periódico específico para investigar y evaluar repositorios GitHub | PENDIENTE | Añadir automatización recurrente, reporte y aprobación antes de instalar/actualizar. |
| WhatsApp Business/API | Solo se localizaron recursos de conocimiento sobre WhatsApp, no un adaptador oficial de mensajería | PENDIENTE | Evaluar WhatsApp Business Platform/API, costes, permisos, límites y requisitos de cuenta. |
| Asistente académico | Transcripción y procesamiento documental genéricos; no se acreditó un sistema académico completo | PENDIENTE | Construir clases, apuntes, bibliografía, anotaciones, tarjetas, repaso espaciado y seguimiento. |

## 3. Decisiones técnicas que no deben improvisarse

### 3.1 Namespace y applicationId

El código actual utiliza `com.wangzan101.mika` como namespace y applicationId. Cambiarlo produce consecuencias en instalación, almacenamiento privado, actualizaciones, permisos del sistema, servicios declarados, accesibilidad y compatibilidad de firma.

No se cambiará hasta decidir la identidad técnica final del paquete y documentar una estrategia de migración. Si DANTE se publica como aplicación nueva, debe asumirse que Android la tratará como paquete distinto. Los componentes de sistema y servicios deben migrarse con pruebas.

### 3.2 Firma

El árbol contiene `app/signing/mika.lineage`, un archivo de linaje de firma. No se leyó como texto. No se debe reemplazar, publicar ni manipular hasta entender el linaje, la clave de publicación y el camino de actualización. Las claves privadas y contraseñas no deben entrar al repositorio.

### 3.3 Permisos

El manifiesto declara permisos muy amplios. Hay que crear una matriz capacidad → permiso → justificación → flujo de consentimiento → alternativa → prueba. Deben retirarse permisos que DANTE no necesite. No basta con que el código heredado los solicite.

### 3.4 Hermes, Codex y delegación

DANTE será el orquestador. Hermes y Codex serán delegados/adaptadores, no autoridades de seguridad. Cada llamada debe incluir alcance, contexto mínimo, timeout, cancelación, resultado, errores y auditoría. La disponibilidad local de Hermes no se debe presumir: hay que comprobar conectividad localhost desde el proceso Android y las restricciones de red del dispositivo.

## 4. Trabajo de identidad iniciado en la rama DANTE

En `dante/phase-1-identity-foundation` se consolidó la identidad inicial y una primera capa visual; el icono del launcher y el tema Android ya usan recursos DANTE.

- Paleta oscura con negro profundo, azul eléctrico y cian.
- Tema oscuro por defecto para instalaciones nuevas; el usuario conserva opciones de tema.
- Centro de la nebulosa sustituido por una marca geométrica DANTE con anillos animados.
- Test de configuración de tema actualizado.
- Workflow CI preparado para ejecutar ramas `dante/**` y adjuntar un APK debug cuando la compilación sea exitosa.

Esta capa está **EN DESARROLLO** hasta compilar, superar CI y revisarse visualmente. El cambio de logo central no completa la identidad: aún quedan launcher, nombre de aplicación, strings, onboarding, notificaciones, recursos, README, canales complementarios y marca interna visible.

## 5. Estado de CI observado

El workflow `.github/workflows/ci.yml` está activo. En la consulta posterior a la creación del PR #1 no se observó ningún workflow run asociado al commit de la rama. Por tanto, no hay evidencia de CI verde ni APK producida por esta fase. Debe investigarse la ejecución de Actions en el repositorio y no declarar compilación aprobada hasta tener un run exitoso del SHA exacto.

## 6. Prioridad de implementación

1. Cerrar y validar la fundación visual DANTE (paleta, núcleo, marca, accesibilidad, pruebas).
2. Completar inventario de marca y definir package/applicationId/firma antes de tocar componentes de sistema.
3. Auditar permisos, secretos, memoria y sandbox.
4. Mapear y adaptar el agente central al ciclo HARK PRO.
5. Diseñar el adaptador de delegación DANTE ↔ Hermes y el puente autorizado con Codex/Termux.
6. Construir flujo académico sobre transcripción y herramientas de documentos existentes.
7. Implementar investigación periódica de habilidades y pruebas de seguridad.
8. Validar en Redmi Note 15 Pro 5G con Android 16/HyperOS.
