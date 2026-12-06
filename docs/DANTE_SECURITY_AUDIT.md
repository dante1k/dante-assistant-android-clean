# DANTE — Auditoría estática inicial de seguridad

**Estado:** revisión estática parcial; no es una auditoría de penetración ni una certificación de seguridad.  
**Rama revisada:** `dante/phase-1-identity-foundation`.  
**Alcance:** manifiesto Android, configuración de red, servicios exportados, conexión MCP y límites iniciales de HARK PRO.

## Hallazgos confirmados

### SEC-01 — Tráfico HTTP en claro permitido globalmente
**Severidad:** alta; decisión funcional heredada que requiere tratamiento explícito.

`app/src/main/res/xml/network_security_config.xml` permite `cleartextTrafficPermitted="true"` en `base-config` y confía en certificados del sistema y certificados instalados por el usuario. Esto permite endpoints HTTP arbitrarios desde los componentes de red que respeten esa política, no únicamente servicios locales.

La motivación documentada es soportar modelos locales en LAN que no ofrecen HTTPS. La aplicación también indica que los endpoints no cifrados fuera de la red local deben advertirse en `LocalHosts`. Esa advertencia no equivale a una restricción de transporte a nivel de sistema.

**Acción requerida:** diseñar una política por cliente/host que mantenga el soporte LAN sin permitir HTTP arbitrario por defecto; verificar WebView, proveedores de modelos, redirecciones, DNS rebinding y gateways. No se cambia el valor global a ciegas porque podría romper los modelos locales y el navegador.

### SEC-02 — Permisos de alto impacto
**Severidad:** alta; requiere revisión de uso y consentimiento por capacidad.

El manifiesto declara permisos relacionados con SMS, llamadas y registros, contactos, ubicación en segundo plano, micrófono, cámara, medios/almacenamiento, estadísticas de uso, modificación de ajustes, consulta de paquetes, instalación de paquetes, calendario y datos de Health Connect. También declara permisos protegidos como `WRITE_SECURE_SETTINGS` y `MANAGE_ONGOING_CALLS`, que no se conceden como permisos ordinarios.

La presencia en el manifiesto no demuestra que estén concedidos ni que se utilicen en cada ejecución. El producto debe mantener permisos mínimos por función, explicación contextual, revocación y manejo correcto de denegaciones.

**Acción requerida:** construir una matriz permiso → función → punto de solicitud → comprobación de concesión → almacenamiento/retención → alternativa sin permiso. Verificar en Android 16/HyperOS y revisar requisitos de distribución aplicables a SMS, registros de llamadas, accesibilidad, instalación de paquetes y datos de salud.

### SEC-03 — Receptor de programación externa exportado
**Severidad:** media; superficie de entrada interaplicación.

`.task.ExternalScheduleReceiver` está exportado y recibe una acción propia de la aplicación sin un permiso de firma declarado en el manifiesto. Los comentarios indican que depende de un interruptor del usuario y de limitación de frecuencia.

**Acción requerida:** verificar en código y pruebas que el interruptor está desactivado por defecto, que se valida el emisor/origen cuando sea posible, que existe rate limiting efectivo, que los datos entrantes se validan estrictamente y que los broadcasts no pueden crear tareas privilegiadas ni eludir confirmaciones. Añadir pruebas de broadcast no autorizado, repetición y payload malformado.

### SEC-04 — Servicio de reconocimiento exportado
**Severidad:** baja según la implementación inspeccionada.

`MikaRecognitionService` está exportado sin permiso de vinculación, pero su implementación es un placeholder que responde inmediatamente con `ERROR_CLIENT` y no inicia reconocimiento ni captura audio.

**Acción requerida:** confirmar el contrato requerido por Android para el rol de asistente y añadir una prueba que garantice que las solicitudes externas nunca inician captura. Evaluar el permiso de binding correcto sin romper la selección del asistente del sistema.

### SEC-05 — Servicio MCP y proveedores de handoff
**Severidad:** controles presentes; validación dinámica pendiente.

`McpService`, `HelperHandoffProvider` y `ShizukuProvider` están exportados, pero el manifiesto los protege con `INTERACT_ACROSS_USERS_FULL`. El servicio MCP mantiene una notificación persistente y depende de la activación explícita de los modos de conexión.

**Acción requerida:** probar desde una aplicación ordinaria que no pueda iniciar el servicio ni invocar los proveedores; probar rotación/revocación de tokens, cierre de servicio, reinicio, exposición LAN y gateway remoto. Nunca registrar tokens ni credenciales.

### SEC-06 — Componentes exportados y archivos
**Severidad:** revisión pendiente.

La actividad principal está exportada para launcher y recepción de contenido compartido. `MiniAppImportActivity` está exportada para importar archivos mediante URI; el código inspeccionado delega la lectura y validación del paquete a `MiniAppTransfer` y presenta una pantalla de revisión antes de instalar. Los proveedores de archivos internos se declaran no exportados y usan concesiones temporales.

**Acción requerida:** probar MIME/URI falsos, `file://`, traversal, paquetes corruptos, URI revocadas y contenido de terceros; comprobar que ninguna importación instala código sin una acción explícita del usuario.

### SEC-07 — Identidad Android heredada
**Severidad:** media; riesgo de publicación/actualización.

El `namespace` y `applicationId` siguen siendo `com.wangzan101.mika`. La decisión está documentada en ADR-001 para no romper datos ni actualizaciones sin plan de firma y migración. No se debe publicar el APK debug como actualización de producción ni presentarlo como identidad de paquete final.

**Acción requerida:** decidir identificador definitivo, firma, migración de datos, compatibilidad y estrategia de actualización antes de la primera publicación DANTE.

### SEC-08 — Sandbox, habilidades y prompt injection
**Severidad:** alta; pendiente de pruebas adversariales.

La base incluye sandbox, herramientas, habilidades importadas y datos procedentes de páginas, archivos y agentes. El contrato HARK limita los hijos a capacidades `web/sandbox/miniapp`, fuerza solo lectura y hereda presupuestos y restricciones, pero esto no acredita aislamiento completo del sandbox ni resistencia global a prompt injection.

**Acción requerida:** probar escape de sandbox, acceso a secretos, escritura indirecta, exfiltración de red, habilidades maliciosas, instrucciones en documentos/web, contaminación de memoria y salida de agentes hijos. Mantener los resultados externos como datos no confiables.

## Controles positivos observados

- `android:allowBackup="false"` en la aplicación.
- La actividad de archivos internos y la mayoría de servicios/receivers auxiliares se declaran `exported=false`.
- Accesibilidad, Quick Settings y servicios de voz usan permisos de binding del sistema.
- MCP, handoff y Shizuku están protegidos con permisos privilegiados.
- El servicio MCP usa una notificación persistente y puede apagarse desde ella.
- Los resultados de agentes hijos se etiquetan como datos no confiables en el contrato HARK.
- El ledger HARK conserva ejecuciones activas, marca como desconocidas las que estaban ejecutándose al reiniciar y limita el historial terminal a 500 registros.

## Pruebas que faltan antes de aceptar seguridad

1. Matriz completa de permisos y consentimiento por función.
2. Pruebas instrumentadas de componentes exportados y broadcasts.
3. Pruebas de token MCP, revocación y exposición de red.
4. Pruebas de aislamiento del sandbox y habilidades no confiables.
5. Pruebas de prompt injection en web, archivos, MCP y agentes hijos.
6. Análisis de dependencias, secretos, licencias y código estático.
7. Pruebas físicas en Android 16/HyperOS, con permisos concedidos y denegados.

**Conclusión:** hay controles defensivos útiles, pero la superficie de permisos y red es amplia. No se declara DANTE seguro ni listo para distribución hasta cerrar los hallazgos de alta severidad y aportar evidencia de pruebas.
