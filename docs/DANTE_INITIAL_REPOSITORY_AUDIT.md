# DANTE — Auditoría inicial del repositorio base

**Fecha:** 2026-12-05  
**Repositorio inspeccionado:** `dante1k/dante-assistant-android`  
**Rama inspeccionada:** `main`  
**Commit inspeccionado:** `a8133a03fb2fd0ed398ae399e973eb83947ed681`  
**Estado:** auditoría preliminar por metadatos, árbol Git y lectura de archivos seleccionados. No equivale a revisión exhaustiva del código ni a ejecución de pruebas.

## 1. Identificación

- Repositorio privado y administrado por la cuenta propietaria.
- Rama predeterminada: `main`.
- El repositorio no aparece marcado como fork en los metadatos consultados.
- Tamaño informado por GitHub: aproximadamente 498.502 KB.
- Árbol consultado: 5.946 entradas.
- La rama de documentación `dante/product-requirements-baseline` se creó desde el commit inspeccionado.
- No se han eliminado ramas ni modificado `main`.

## 2. Hallazgos confirmados

### 2.1 Identidad heredada todavía presente

Los siguientes archivos inspeccionados todavía identifican el proyecto como Mika:

- `README.md`: título, logotipo, texto de producto, enlaces y referencias a Mika.
- `settings.gradle.kts`: `rootProject.name = "Mika"`.
- `app/build.gradle.kts`: namespace y applicationId `com.wangzan101.mika`; recursos de nombre de aplicación de variantes de desarrollo con texto Mika.
- `app/src/AndroidManifest.xml`: permisos y comentarios que hacen referencia a Mika.

El código fuente y las rutas de pruebas usan el paquete `com.wangzan101.mika`. No se debe cambiar el applicationId sin decidir antes una estrategia de migración: Android trataría un nuevo applicationId como otra aplicación, no como una actualización de la instalada.

### 2.2 Base funcional heredada considerable

El árbol contiene módulos y pruebas de:

- Aplicación Android y UI Compose.
- Núcleo compartido `core`.
- Control del teléfono y accesibilidad.
- Pantallas virtuales y cápsula flotante.
- Navegador y automatización web.
- Llamadas, voz y notificaciones.
- Memoria y preferencias.
- Archivos, sandbox y scripts de habilidades.
- MCP y conectores.
- Mini apps, automatizaciones y tareas de varios pasos.
- Pruebas unitarias, instrumentadas y de aceptación.

La existencia de módulos o pruebas heredadas es evidencia de una base técnica disponible, no de que DANTE ya esté adaptado, integrado o validado.

### 2.3 Integraciones solicitadas aún no acreditadas

En la inspección inicial de README, configuración Gradle, workflows y búsquedas de texto no se obtuvo evidencia suficiente de una integración DANTE con Hermes o Codex. Se mantienen como requisitos pendientes de auditoría e implementación. La ausencia de coincidencias en esta búsqueda limitada no demuestra que no exista código relacionado en algún módulo.

### 2.4 Permisos Android amplios

El manifiesto leído declara permisos sensibles, entre ellos SMS, registros de llamadas, contactos, ubicación en segundo plano, almacenamiento amplio, estadísticas de uso, ajustes del sistema, micrófono, cámara, llamadas y datos de Health.

Antes de adaptar o publicar DANTE se debe realizar una revisión permiso por permiso: necesidad real, flujo de consentimiento, alternativa de menor privilegio, política de Google Play si se distribuye allí y comportamiento cuando el permiso se deniega. No conservar permisos heredados por inercia.

### 2.5 CI actual

El workflow `.github/workflows/ci.yml` ejecuta pruebas JVM, pruebas CLI y traducciones, compilación Android y compilación de pruebas instrumentadas, además de pruebas del relay. El archivo indica expresamente que no hay dispositivo conectado en ese job y que las pruebas instrumentadas no se ejecutan allí.

El workflow de CI consultado solo activa push a `main`, pull requests y ejecución manual. La rama nueva de trabajo no debe considerarse validada hasta que exista un workflow ejecutado sobre su SHA exacto.

### 2.6 Firma y artefactos sensibles

El árbol contiene `app/signing/mika.lineage`, un archivo de linaje de firma. No se ha leído su contenido binario. Debe revisarse su propósito y procedencia antes de modificar identificadores, firmar o publicar. No se deben subir claves privadas, contraseñas ni secretos.

## 3. Decisiones técnicas que requieren ADR

1. **Identificador de aplicación:** conservar temporalmente el identificador heredado durante desarrollo o migrar a uno propio antes de publicar. La decisión afecta instalación, actualización, datos y compatibilidad.
2. **Firma:** determinar si existe una clave de publicación controlada por el propietario y cómo se gestionará sin exponerla.
3. **Marca y recursos:** definir migración completa de marca, textos, iconos, capturas, notificaciones, nombres internos visibles y documentación, preservando licencias y avisos obligatorios.
4. **Hermes:** seleccionar arquitectura de integración (proceso local, servicio remoto, protocolo/adaptador), autenticación, permisos, intercambio de contexto y límites.
5. **Codex:** definir flujo oficial y autorizado de conexión; no almacenar tokens en el repositorio.
6. **Permisos:** establecer matriz de capacidades-permisos y política de aprobación.
7. **Ramas/CI:** mantener `main` estable y desarrollar por ramas temáticas; exigir CI verde antes de integrar.

## 4. Próximos pasos de auditoría

- Inspeccionar arquitectura real de `app`, `core`, `plugins`, `companions` y `tools`.
- Inventariar pantallas, servicios, repositorios de datos, APIs y módulos.
- Mapear capacidades heredadas contra los IDs DNT del registro maestro.
- Inspeccionar almacenamiento de memoria, secretos, credenciales y logs.
- Auditar habilidades/sandbox, permisos, llamadas, voz y ejecución en segundo plano.
- Revisar licencias y dependencias; confirmar obligaciones de redistribución.
- Ejecutar CI en la rama de trabajo y documentar fallos preexistentes antes de cambiar código funcional.
- Preparar un plan de migración de marca que no rompa instalación, datos ni firma.

## 5. Límites de esta auditoría

No se ha realizado todavía:
- Compilación local o CI de la rama nueva.
- Instalación ni pruebas en Redmi Note 15 Pro 5G.
- Análisis estático completo, análisis de secretos ni revisión de dependencias.
- Prueba de llamadas, voz con pantalla bloqueada o automatización real.
- Confirmación end-to-end de Hermes, Codex, WhatsApp o servicios externos.
- Verificación de que todos los requisitos DNT están cubiertos.

Por tanto, el estado general del proyecto es **BASE TÉCNICA HEREDADA — AUDITORÍA EN CURSO**, no producto DANTE terminado.
