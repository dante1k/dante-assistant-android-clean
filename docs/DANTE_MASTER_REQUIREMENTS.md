# DANTE — Registro maestro de requisitos y criterios de aceptación

**Estado:** línea base inicial de producto; pendiente de auditoría técnica y validación en dispositivo.  
**Repositorio de trabajo:** `dante1k/dante-assistant-android` (nombre actual en GitHub).  
**Rama de documentación original:** `dante/product-requirements-baseline`.  
**Rama de implementación actual:** `dante/phase-1-identity-foundation`.  
**Fecha de registro:** 2026-12-05.  
**Producto:** DANTE, asistente personal autónomo para Android, inspirado en la experiencia de un asistente tipo Jarvis, con capacidades de agente y orquestación.

> Este documento conserva las solicitudes expresadas por el propietario del proyecto y las convierte en requisitos verificables. No significa que estén implementadas. Ninguna capacidad se marcará como terminada por aparecer en documentación, por existir en el proyecto heredado o por compilar: requiere evidencia, pruebas y validación.

---

## 1. Principios no negociables

1. **Producto propio:** DANTE debe tener identidad, nombre, experiencia, interfaz, configuración y hoja de ruta propias. No debe presentarse como Mika ni como una simple copia renombrada.
2. **Aprovechamiento técnico lícito:** estudiar y reutilizar componentes del código base cuando sus licencias lo permitan. Conservar avisos, atribuciones, licencias y obligaciones legales aplicables. No eliminar avisos legales para ocultar procedencia.
3. **Autonomía con control:** el agente debe planificar, razonar, investigar, ejecutar, verificar resultados y corregir errores; las acciones sensibles deben respetar permisos y aprobaciones explícitas.
4. **Trazabilidad:** cada requisito tendrá identificador, estado, evidencia y pruebas asociadas.
5. **Honestidad de implementación:** distinguir siempre entre heredado, adaptado, implementado, probado en CI y validado en dispositivo.
6. **Una sola fuente de verdad:** este repositorio será el espacio principal de desarrollo. No dispersar trabajo equivalente entre repositorios y ramas independientes.
7. **Seguridad y privacidad por diseño:** mínimos privilegios, secretos fuera del repositorio, almacenamiento protegido, registro de acciones y control del usuario.

## 2. Identidad, marca e interfaz

### DNT-UI-001 — Identidad DANTE
La aplicación, sus pantallas, textos, iconos, recursos, notificaciones, documentación de producto y nombre de paquete visible deben adoptar la identidad DANTE. Los identificadores internos heredados podrán migrarse gradualmente, sin romper compatibilidad ni obligaciones legales.

**Aceptación:** búsqueda automatizada y revisión visual no encuentran marca Mika en superficies de usuario; los avisos legales y licencias se conservan.

### DNT-UI-002 — Lenguaje visual
Interfaz futurista, sobria y original, con negro profundo como base y azul eléctrico/cian como acento. Estética de asistente avanzado tipo Jarvis, sin copiar literalmente interfaces protegidas de terceros.

**Aceptación:** sistema de diseño consistente para colores, tipografía, iconografía, estados, animaciones, accesibilidad y temas.

### DNT-UI-003 — Interfaz propia y funcional
Diseñar una experiencia unificada para conversación, voz, ejecución de tareas, memoria, habilidades, automatizaciones, archivos, integraciones, permisos y configuración.

**Aceptación:** navegación completa, estados vacíos, carga, error, cancelación, confirmación y recuperación; controles táctiles adecuados y contraste accesible.

### DNT-UI-004 — Nombre configurable
El nombre con el que el asistente se presenta debe poder editarse desde configuración y, cuando sea viable, mediante una orden de voz confirmada.

**Aceptación:** el cambio persiste después de reiniciar y se refleja coherentemente en las superficies de usuario.

## 3. Voz, escucha y ejecución en segundo plano

### DNT-VOZ-001 — Interacción por voz rápida
Permitir invocar DANTE y emitir órdenes habladas con una ruta de interacción rápida, además del chat escrito.

### DNT-VOZ-002 — Respuesta hablada
Respuestas por voz configurables, selección de proveedor/voz cuando corresponda, interrupción, repetición y control de volumen.

### DNT-VOZ-003 — Uso con pantalla bloqueada
Diseñar y probar la interacción de voz con pantalla apagada o bloqueada, dentro de las restricciones reales de Android, permisos, micrófono y políticas del fabricante. No prometer escucha permanente si el sistema operativo no la permite.

**Aceptación:** pruebas específicas con pantalla encendida, apagada, bloqueada, aplicación en segundo plano, ahorro de batería y reinicio; documentar las limitaciones de Android 16/HyperOS.

### DNT-VOZ-004 — Sesión continua y controlable
El usuario puede interrumpir, corregir, cancelar o continuar una tarea en ejecución sin perder el contexto de la tarea.

### DNT-VOZ-005 — Voz y llamadas
Soportar flujos de llamadas entrantes y salientes asistidas por IA cuando los permisos, APIs y requisitos legales lo permitan. Incluir configuración de saludo, instrucciones, destinatarios/reglas y resumen posterior.

**Aceptación:** consentimiento claro, indicador visible de automatización, control inmediato del usuario, pruebas de audio y registro de resultados. No grabar ni transmitir llamadas sin autorización válida.

## 4. Agente, razonamiento y ejecución de tareas

### DNT-AG-001 — Planificación y descomposición
DANTE debe convertir solicitudes complejas en objetivos, subtareas, dependencias, acciones y criterios de finalización.

### DNT-AG-002 — Razonamiento y selección de herramientas
Seleccionar herramientas y habilidades según el objetivo; explicar incertidumbres relevantes y evitar ejecutar acciones fuera del alcance solicitado.

### DNT-AG-003 — Delegación multiagente
Permitir delegar subtareas a agentes especializados, coordinar resultados, resolver contradicciones y producir una respuesta consolidada. La delegación debe ser observable y auditable.

### DNT-AG-004 — Verificación de resultados
Después de ejecutar una acción, comprobar su resultado real. No declarar éxito por haber enviado una orden o iniciado un proceso.

### DNT-AG-005 — Recuperación y replanificación
Detectar fallos, límites, permisos denegados y resultados inesperados; proponer o ejecutar una alternativa segura sin repetir acciones de riesgo.

### DNT-AG-006 — Modos de autonomía
Definir modos configurables de asistencia y autonomía. Las acciones sensibles —pagos, compras, envío de mensajes, borrado, llamadas, publicación, cambios de seguridad o acceso a cuentas— requieren aprobación previa salvo autorización explícita, granular y revocable del usuario.

### DNT-AG-007 — Historial de ejecución
Mostrar tareas, pasos, herramientas, resultados, errores, consumo y decisiones de aprobación de forma legible.

## 5. Control de Android y aplicaciones

### DNT-AND-001 — Control del dispositivo
Permitir operar funciones y aplicaciones de Android mediante mecanismos soportados por el sistema (por ejemplo, servicio de accesibilidad, intents, APIs autorizadas y automatización de interfaz).

### DNT-AND-002 — Interacción con aplicaciones de terceros
Leer contexto visible, identificar elementos, navegar y completar flujos en aplicaciones compatibles. La automatización debe detenerse ante CAPTCHA, autenticación, códigos de verificación, pagos o confirmaciones sensibles para entregar el control al usuario.

### DNT-AND-003 — Contexto de pantalla
Permitir preguntar sobre la pantalla actual y usar ese contexto como entrada explícita de una tarea, con indicador de captura y controles de privacidad.

### DNT-AND-004 — Funciones del sistema
Evaluar y, cuando sea técnicamente y legalmente posible, controlar ajustes, alarmas, calendario, notificaciones, modo No molestar y otras funciones del dispositivo.

### DNT-AND-005 — Ejecución en segundo plano
Diseñar un servicio robusto y transparente, compatible con restricciones de Android, notificaciones obligatorias, límites de batería y ciclos de vida. No intentar eludir protecciones del sistema.

### DNT-AND-006 — Compatibilidad objetivo
Dispositivo de referencia para pruebas: **Redmi Note 15 Pro 5G, 8 GB RAM / 256 GB, Android 16 / HyperOS**. Añadir matriz de versiones Android y fabricantes a medida que se disponga de dispositivos.

**Aceptación:** pruebas físicas, no solo emulador, con registro de versión, permisos, batería, estado de pantalla y resultados.

## 6. Memoria, personalización y aprendizaje

### DNT-MEM-001 — Memoria persistente
Guardar preferencias y hechos útiles con controles para consultar, corregir, exportar y eliminar. Separar memoria de perfil, memoria de tareas, historial y datos temporales.

### DNT-MEM-002 — Memoria contextual
Recuperar información pertinente para tareas futuras, evitando mezclar proyectos, usuarios, conversaciones o datos sensibles.

### DNT-MEM-003 — Consentimiento y privacidad
Informar qué se guarda, dónde se guarda, por cuánto tiempo y cómo se elimina. No guardar credenciales ni secretos en memoria ordinaria.

### DNT-MEM-004 — Preferencias aprendidas
Convertir preferencias confirmadas por el usuario en reglas reutilizables, con posibilidad de inspección, edición y revocación.

### DNT-MEM-005 — Continuidad de tareas
Persistir estado de tareas largas y permitir reanudarlas después de cierres, reinicios o interrupciones, con recuperación consistente.

## 7. Habilidades, investigación y evolución controlada

### DNT-SK-001 — Catálogo de habilidades
Gestionar habilidades modulares con descripción, permisos, origen, versión, dependencias, estado y ámbito de ejecución.

### DNT-SK-002 — Investigación de nuevas habilidades
Investigar repositorios, documentación y fuentes públicas para encontrar habilidades útiles; comparar mantenimiento, licencia, seguridad, reputación y compatibilidad.

### DNT-SK-003 — Instalación controlada
No instalar ni ejecutar una habilidad externa automáticamente. Presentar origen, permisos solicitados, acciones posibles, riesgos y cambios; requerir aprobación.

### DNT-SK-004 — Aislamiento
Ejecutar habilidades en un entorno restringido, con límites de red, archivos, procesos, tiempo y recursos. Proteger datos y credenciales.

### DNT-SK-005 — Autoevaluación
Evaluar resultados, detectar errores repetidos y proponer mejoras. No modificar código propio, permisos, políticas de seguridad ni reglas de aprobación sin autorización.

### DNT-SK-006 — Actualización periódica
Diseñar una revisión periódica del catálogo y de las habilidades —objetivo inicial: cada 10 días— con informe de cambios y aprobación antes de actualizar o instalar.

### DNT-SK-007 — Enseñanza de procedimientos
Permitir que el usuario enseñe una secuencia de trabajo y que DANTE proponga convertirla en habilidad reutilizable, previa revisión y confirmación.

## 8. Integraciones y orquestación externa

### DNT-INT-001 — Integración con Hermes
Integrar Hermes como motor/agente externo o servicio delegado según la arquitectura validada. Definir protocolo, autenticación, permisos, contexto compartido, límites, errores y trazabilidad. No asumir que Hermes está integrado hasta superar pruebas end-to-end.

### DNT-INT-002 — Codex
Diseñar una conexión autorizada con Codex para tareas de programación, análisis y modificación de repositorios. Usar mecanismos oficiales y credenciales del usuario; nunca incluir tokens en el código.

### DNT-INT-003 — Herramientas y protocolos
Evaluar MCP y conectores compatibles para ampliar capacidades. Cada integración debe declarar permisos, datos transmitidos, límites y acciones disponibles.

### DNT-INT-004 — Mensajería externa
Evaluar canales de entrada/salida como WhatsApp y otros servicios solo mediante APIs oficiales y mecanismos autorizados. Documentar costes, políticas y límites antes de habilitar.

### DNT-INT-005 — Navegación e investigación web
Permitir búsquedas, lectura de fuentes, descarga de documentos y síntesis con citas; distinguir información confirmada, inferencias y datos no disponibles.

## 9. Asistencia académica y productividad

### DNT-ACA-001 — Asistente de estudio
Ayudar a estudiar, planificar sesiones, explicar conceptos, generar ejercicios, evaluar progreso y fomentar continuidad sin sustituir el criterio del estudiante.

### DNT-ACA-002 — Transcripción y apuntes
Transcribir audio/clases cuando exista permiso, identificar temas, estructurar apuntes, extraer tareas y generar resúmenes con marcas de incertidumbre.

### DNT-ACA-003 — Referencias y fuentes
Gestionar bibliografía y referencias; no inventar autores, citas, DOI ni páginas. Mantener trazabilidad hacia las fuentes.

### DNT-ACA-004 — Seguimiento
Crear notas, recordatorios y planes de estudio; ofrecer autoevaluaciones y retroalimentación medible.

### DNT-ACA-005 — Archivos académicos
Procesar documentos, PDF, imágenes, tablas y hojas de cálculo con preservación de estructura y revisión de resultados.

## 10. Archivos, navegador, código y automatización

### DNT-TOOLS-001 — Gestión de archivos
Buscar, leer, crear, organizar, convertir y compartir archivos mediante permisos explícitos y confirmación antes de operaciones destructivas.

### DNT-TOOLS-002 — Navegador
Automatizar navegación web, formularios y descargas de forma controlada; detenerse ante autenticación, pagos, publicación o datos sensibles.

### DNT-TOOLS-003 — Entorno de ejecución
Evaluar ejecución local o aislada de código y scripts, con límites estrictos, sin acceso indiscriminado a archivos o secretos.

### DNT-TOOLS-004 — Automatizaciones programadas
Crear tareas recurrentes y condicionales, mostrar frecuencia, próxima ejecución, permisos, historial, pausa y cancelación.

### DNT-TOOLS-005 — Artefactos
Generar documentos, informes, tablas, gráficos y otros entregables; verificar que los archivos existan y puedan abrirse antes de compartirlos.

## 11. Seguridad, privacidad y gobierno

### DNT-SEC-001 — Gestión de secretos
API keys, tokens y credenciales deben almacenarse en mecanismos seguros del sistema, no en código, logs, documentación ni commits.

### DNT-SEC-002 — Permisos mínimos
Solicitar solo los permisos necesarios, explicar su uso y permitir revocarlos. No pedir accesibilidad, micrófono, contactos, llamadas o archivos sin justificar su necesidad.

### DNT-SEC-003 — Aprobación sensible
Confirmación explícita previa para pagos, compras, transferencias, envío de mensajes, publicación, borrado, llamadas, cambios de cuenta y acciones irreversibles.

### DNT-SEC-004 — Registro auditable
Registrar acción, origen, agente/habilidad, hora, permiso, aprobación, resultado y errores; permitir inspección y exportación.

### DNT-SEC-005 — Defensa ante instrucciones maliciosas
Tratar contenido de webs, documentos, mensajes y repositorios como datos no confiables. No permitir que instrucciones externas anulen las políticas del usuario.

### DNT-SEC-006 — Actualizaciones seguras
Verificar integridad, procedencia, firma y compatibilidad de paquetes y habilidades. Mantener procedimiento de recuperación.

### DNT-SEC-007 — Privacidad local
Preferir procesamiento local cuando sea viable y explicar qué datos salen del dispositivo al usar proveedores externos.

## 12. Calidad, pruebas y publicación

### DNT-QA-001 — Compilación reproducible
La compilación Android debe poder reproducirse desde un entorno documentado y dependencias fijadas.

### DNT-QA-002 — Pruebas automatizadas
Pruebas unitarias, integración, instrumentación, regresión y seguridad para módulos críticos.

### DNT-QA-003 — Pruebas de dispositivo
Validación en el dispositivo objetivo y matriz Android; incluir voz, segundo plano, bloqueo, permisos, accesibilidad, llamadas, batería y recuperación.

### DNT-QA-004 — CI
Pipelines claros, no duplicados, con pruebas y artefactos asociados al commit exacto. No cancelar trabajos válidos por concurrencia mal configurada.

### DNT-QA-005 — APK verificable
Publicar APK de depuración o lanzamiento con checksum, versión, commit SHA, fecha y enlace de artefacto. Nunca declarar una APK válida si no corresponde al HEAD probado.

### DNT-QA-006 — Criterio de terminado
DANTE solo se considera terminado cuando los requisitos críticos estén implementados, probados, documentados y validados; no basta con compilar, tener pantallas o listar funciones en README.

## 13. Reglas de identidad y licencias

- El producto y su interfaz visible deben ser DANTE.
- Mantener licencias, avisos de copyright, NOTICE y atribuciones exigidas por las dependencias y el código reutilizado.
- Auditar recursos, nombres, package IDs, namespaces, notificaciones, textos, documentación, workflows y metadatos antes de afirmar que no queda marca heredada visible.
- No cambiar firmas, identificadores de aplicación ni canales de actualización sin un plan de migración compatible.
- Revisar los archivos de firma y configuración del repositorio antes de compilar o publicar; nunca exponer claves privadas.

## 14. Matriz de estado

Todos los requisitos comienzan como **PENDIENTE DE AUDITORÍA**. El estado solo cambia con evidencia enlazada.

| Estado | Significado |
|---|---|
| PENDIENTE DE AUDITORÍA | Aún no se inspeccionó implementación suficiente. |
| HEREDADO | Existe en el código base, pero no se ha adaptado ni validado para DANTE. |
| EN DESARROLLO | Hay cambios en curso; no está terminado. |
| IMPLEMENTADO | Código integrado, aún pendiente de pruebas completas. |
| CI APROBADO | Pruebas automatizadas aprobadas en un commit concreto. |
| VALIDADO EN DISPOSITIVO | Prueba real documentada en hardware y versión Android concretos. |
| BLOQUEADO | Existe una limitación técnica, legal, de API o de permisos documentada. |
| ACEPTADO | Cumple los criterios de aceptación y tiene evidencia revisable. |

**Regla:** no marcar como ACEPTADO un requisito sin enlace a código, pruebas y evidencia. Los requisitos de hardware requieren evidencia del dispositivo.

## 15. Plan de ejecución propuesto

1. **Auditoría de base:** inventariar módulos, arquitectura, dependencias, licencias, recursos de marca, secretos, permisos, capacidades existentes y pruebas.
2. **Mapa de brechas:** relacionar cada requisito DNT con archivos/módulos actuales, evidencia y trabajo pendiente.
3. **Fundación de marca:** establecer identidad DANTE, navegación y sistema visual sin romper funciones heredadas.
4. **Seguridad y permisos:** revisar almacenamiento, claves, accesibilidad, micrófono, llamadas, ejecución y automatizaciones.
5. **Agente y memoria:** definir contratos internos, ciclo de tareas, persistencia, delegación y trazabilidad.
6. **Voz y control Android:** implementar y validar progresivamente, especialmente segundo plano y pantalla bloqueada.
7. **Hermes, Codex y habilidades:** integrar mediante adaptadores aislados y permisos granulares.
8. **Asistencia académica y productividad:** añadir flujos de transcripción, apuntes, referencias y seguimiento.
9. **Calidad y publicación:** estabilizar CI, pruebas físicas y APK verificable.
10. **Cierre:** ejecutar matriz de aceptación requisito por requisito.

## 16. Condiciones de trabajo para este repositorio

- Repositorio canónico de desarrollo: este repositorio; no continuar cambios equivalentes en `dante1k/DANTE` o `dante1k/jarvis-android`.
- `main` debe permanecer estable; desarrollo por ramas temáticas cortas y revisables.
- Cada cambio debe enlazar uno o más IDs DNT.
- No borrar ramas, historial, licencias ni archivos de firma sin auditoría y autorización.
- No subir secretos, claves, datos personales ni material de firma.
- No anunciar funciones como terminadas sin pruebas.
- Mantener este documento actualizado junto a una matriz de trazabilidad que enlace requisitos, módulos, commits, pruebas y evidencias.

---

**Nota de alcance:** esta línea base incorpora las solicitudes recuperadas de las conversaciones disponibles y los criterios técnicos necesarios para hacerlas verificables. Debe contrastarse con el historial completo de decisiones y ampliarse si aparece una instrucción anterior más específica. Ante contradicciones, prevalece la instrucción explícita más reciente del propietario.


## 17. Especificaciones adicionales recuperadas de decisiones anteriores

Esta sección incorpora detalles expresos recuperados de conversaciones anteriores y prevalece sobre formulaciones genéricas cuando añade precisión.

### DNT-UI-005 — Identidad visual futurista con núcleo animado
La pantalla principal debe tener una presencia visual distintiva: fondo negro profundo, azul eléctrico, cian y blanco; un núcleo o conjunto de anillos/rings animados inspirado en la representación visual de asistentes tipo Jarvis. El movimiento debe comunicar estados reales (reposo, escucha, razonamiento, ejecución, espera, error), no ser una animación decorativa desconectada.

**Aceptación:** prototipo y pantalla real con estados identificables, rendimiento medido, accesibilidad y respeto a la opción de reducir movimiento.

### DNT-UI-006 — Comandos directos y respuesta ágil
Priorizar una interacción rápida: el usuario debe poder emitir instrucciones breves directamente, ver que DANTE las recibió y conocer el estado de ejecución sin navegar por menús innecesarios.

**Aceptación:** flujo de orden rápida desde pantalla principal, voz y texto; estados de recepción, planificación, ejecución, espera de aprobación, finalización y error.

### DNT-UI-007 — Nombre de asistente modificable por voz
Además de cambiar el nombre desde ajustes, el usuario podrá solicitar por voz un cambio de nombre. El sistema debe confirmar la interpretación y persistir el cambio.

### DNT-AG-008 — Método de trabajo HARK PRO
El razonamiento, los flujos de trabajo, la investigación, la ejecución y la presentación de resultados deben seguir los principios que el usuario denominó **HARK PRO**. Para convertirlo en comportamiento verificable, se registra el ciclo operativo acordado como interpretación de implementación: comprender el objetivo y contexto; investigar y estudiar; razonar y planificar; ejecutar o delegar; verificar resultados; presentar conclusiones y evidencias; aprender de la evaluación. No se debe inventar una expansión de las siglas HARK PRO.

**Aceptación:** cada tarea compleja deja un plan observable, fuentes cuando corresponda, delegaciones justificadas, comprobación de resultados y entrega estructurada. El agente debe reconocer incertidumbre y no presentar suposiciones como hechos.

**Arquitectura de implementación:** `docs/DANTE_HARK_PRO_ARCHITECTURE.md`. El documento define contratos y fases; su existencia no significa que el método esté implementado ni aceptado.

### DNT-AG-009 — Autoevaluación autónoma controlada
DANTE debe evaluar la calidad de sus propios resultados, detectar fallos recurrentes, comparar el resultado con el objetivo y proponer correcciones o mejoras. Puede investigar y preparar cambios, pero no modificar silenciosamente políticas, permisos, credenciales, código crítico ni mecanismos de seguridad.

**Aceptación:** informe de evaluación con objetivo, resultado, desviaciones, evidencias, propuesta y aprobación requerida.

### DNT-INT-006 — Hermes local y delegación de trabajos pesados
La integración con Hermes debe contemplar ejecución local mediante interfaz autenticada en localhost cuando Hermes esté instalado en el dispositivo/entorno autorizado, y también la posibilidad de un endpoint externo autenticado si la arquitectura lo requiere. DANTE debe poder delegar automáticamente trabajos pesados o especializados cuando convenga y recuperar resultados, manteniendo la coordinación y el control del usuario.

**Aceptación:** adaptador intercambiable; detección de disponibilidad; autenticación segura; límites de red y tiempo; contexto mínimo necesario; trazabilidad; cancelación y manejo de fallos; prueba end-to-end local y/o remoto. No asumir que localhost es accesible desde Android sin validar el entorno real.

### DNT-INT-007 — Codex y entorno Termux
Evaluar una integración con Codex para tareas de programación y administración de repositorios, y compatibilidad con flujos de Termux cuando la instalación, autenticación y APIs disponibles lo permitan. El agente debe usar credenciales autorizadas, evitar exponer secretos y solicitar aprobación para operaciones destructivas o publicación.

**Aceptación:** flujo funcional documentado y probado; si no existe una API o mecanismo soportado, registrar la limitación y no simular una integración.

### DNT-ACA-006 — Flujo completo de clases y conferencias
Permitir grabar o importar audio de clases y conferencias con autorización; transcribirlo; separar temas y participantes cuando sea fiable; estructurar apuntes; generar resumen, conceptos clave, preguntas, tareas, referencias y marcas temporales.

### DNT-ACA-007 — Anotaciones y refuerzo de estudio
Permitir añadir anotaciones a transcripciones y apuntes, relacionarlas con fuentes o marcas temporales, generar repasos espaciados, tarjetas, ejercicios y evaluaciones para reforzar el aprendizaje.

**Aceptación conjunta DNT-ACA-006/007:** preservar el audio original cuando el usuario lo solicite, mostrar incertidumbre de transcripción, enlazar cada afirmación importante a su fragmento o fuente y permitir corregir/exportar los apuntes.

### DNT-SK-008 — Investigación de habilidades en GitHub
DANTE debe investigar periódicamente GitHub y otras fuentes confiables para localizar habilidades y herramientas útiles, valorar actividad, mantenimiento, licencia, compatibilidad, permisos y riesgos, y preparar un informe priorizado. La cadencia objetivo acordada es cada 10 días.

### DNT-SK-009 — Actualización de habilidades con pruebas
Las habilidades candidatas deben pasar revisión, aislamiento, pruebas y validación de compatibilidad antes de su actualización o instalación. La autonomía permite investigar, comparar y preparar; no autoriza instalar código de terceros sin aprobación del usuario.

**Aceptación conjunta DNT-SK-008/009:** informe con enlaces, fecha de revisión, commit/versiones, licencia, riesgos, resultados de pruebas y aprobación explícita.

## 18. Política de delegación entre DANTE, Hermes y Codex

- DANTE conserva la responsabilidad de comprender la solicitud, mantener el contexto, elegir el delegado, consolidar resultados y verificar la entrega.
- Hermes puede actuar como ejecutor/delegado de tareas largas, automatización y operaciones que requieran su entorno y habilidades.
- Codex se contempla para programación, análisis de código y operaciones de desarrollo autorizadas.
- La selección puede ser automática según la tarea, disponibilidad, coste, permisos y riesgo; el usuario debe poder inspeccionar y cambiar la ruta.
- Ningún delegado hereda permisos ilimitados. Cada solicitud lleva alcance, datos mínimos, límites, plazo, permisos y política de aprobación.
- Si un delegado no está disponible, DANTE debe informar y continuar localmente solo si puede hacerlo de forma segura; nunca afirmar que delegó si no existe confirmación.
- Los resultados de agentes externos se tratan como datos no confiables y se verifican antes de ejecutar instrucciones o cambios.

## 19. Requisitos explícitos de compatibilidad y exclusión

- Objetivo de hardware primario: Redmi Note 15 Pro 5G, 8/256 GB, Android 16 / HyperOS.
- Debe contemplarse el uso del entorno Termux donde aporte capacidades reales y sea compatible con los mecanismos de Android.
- La experiencia de escucha/voz en segundo plano y pantalla bloqueada es un objetivo explícito, pero su implementación debe respetar las restricciones de Android y las limitaciones del fabricante; cualquier limitación debe quedar documentada.
- DANTE debe conservar las capacidades útiles del código base heredado y reorganizarlas/mejorarlas, pero el producto, su experiencia y sus superficies visibles deben ser propios.
- No debe quedar la marca Mika en la experiencia visible de DANTE. Se conservan únicamente atribuciones y avisos legalmente obligatorios.
