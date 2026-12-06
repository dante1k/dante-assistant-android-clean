# DANTE — asistente personal para Android

DANTE es un producto en desarrollo: un asistente Android orientado a interacción por voz y texto, ejecución controlada de tareas, memoria gobernada por el usuario, herramientas, investigación y productividad académica.

## Estado real

**Estado del repositorio: fundación de identidad en curso. No es una versión terminada ni está aprobada para uso como producto final.**

Esta rama establece cambios iniciales de identidad visibles:
- Nombre de proyecto Gradle: DANTE.
- Nombre de aplicación Android: DANTE en los recursos base y localizados.
- Nombre predeterminado del asistente y de la personalidad: DANTE; se puede cambiar desde la pantalla de personalidad o mediante una orden de voz cuando la función de personalidades está activa y el usuario habilita «Permitir que DANTE cambie sus propios ajustes».
- Variantes de desarrollo: DANTE Dev y DANTE Logs.
- Nuevos archivos compartidos: `Download/DANTE/share`; la carpeta heredada no se borra ni se migra automáticamente.
- Núcleo visual inicial adaptado para mostrar DANTE.

Estas modificaciones no significan que las capacidades heredadas hayan sido adaptadas, ni que voz con pantalla bloqueada, HARK PRO, delegación multiagente, Hermes, Codex, Termux o el dispositivo objetivo estén validados.

## Arquitectura y procedencia

El repositorio aprovecha una base técnica Android preexistente. Parte de los paquetes, módulos, recursos y componentes internos aún conservan nombres históricos `com.wangzan101.mika` y requieren una migración planificada. Esta procedencia se declara de forma transparente: reutilizar código no convierte automáticamente la base en un producto DANTE.

La migración del `applicationId`, namespace y firma está deliberadamente pendiente de una decisión técnica compatible con instalaciones, datos y actualizaciones existentes. No se cambiarán a ciegas.

Se conservan los archivos de licencia, avisos y atribuciones del código y dependencias reutilizados. Consulta `LICENSE`, `NOTICE` y `licenses/THIRD_PARTY_NOTICES.md`.

`README.mika-upstream.md` y `docs/readme/*` se conservan como material de procedencia y referencia para las herramientas de traducción heredadas; no son manuales de producto DANTE ni deben presentarse como tales.

## Fuente de requisitos

La línea base de producto y sus criterios de aceptación están en:

- `docs/DANTE_MASTER_REQUIREMENTS.md`
- `docs/DANTE_REQUIREMENTS_TRACEABILITY.md`
- `docs/DANTE_INITIAL_REPOSITORY_AUDIT.md`
- `docs/DANTE_CAPABILITY_GAP_ANALYSIS.md`
- `docs/DANTE_HARK_PRO_ARCHITECTURE.md`
- `docs/DANTE_MCP_SETUP.md`
- `docs/DANTE_SECURITY_AUDIT.md`

La documentación define el trabajo pendiente; no es prueba de implementación. Cada requisito debe enlazar código, pruebas, CI y, cuando aplique, evidencia física.

## Criterio de publicación

No se publicará una versión como terminada hasta cumplir los requisitos críticos, ejecutar CI verde en el SHA exacto, ejecutar pruebas instrumentadas, validar el Redmi Note 15 Pro 5G con Android 16/HyperOS y publicar un APK cuyo SHA y checksum correspondan al código validado.

## Desarrollo

- Rama de trabajo de identidad: `dante/phase-1-identity-foundation`.
- Rama visual previa: `dante/phase-1-visual-foundation`.
- `main` se mantiene como rama estable.
- Los cambios de identidad, seguridad, integración y producto se revisan mediante pull requests.
