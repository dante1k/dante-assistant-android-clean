# DANTE — Conexión con un ordenador mediante MCP

**Estado:** guía técnica inicial. La ruta MCP está presente en la base Android heredada; la integración completa de CLI/Skill con identidad DANTE y la validación física siguen pendientes.

## Qué permite

Un cliente MCP ejecutado en un ordenador puede conectarse al servidor MCP de DANTE en el teléfono y consultar/entregar tareas. DANTE ejecuta la tarea en Android y devuelve el estado o resultado. La conexión no convierte al cliente del ordenador en propietario de los permisos del teléfono: las acciones sensibles siguen sujetas a los controles y confirmaciones de la aplicación.

## Conexión por USB

Requisitos:
- DANTE instalado y abierto al menos una vez.
- Depuración USB activada y el ordenador autorizado en Android.
- ADB instalado en el ordenador.
- El teléfono aparece como `device` en `adb devices`, no como `unauthorized`.

La identidad Android de esta rama todavía conserva el `applicationId` heredado `com.wangzan101.mika`. Por eso, hasta completar la migración del paquete, la ruta técnica del script usa ese identificador:

```sh
adb shell sh /sdcard/Android/data/com.wangzan101.mika/files/connect-computer.sh
adb forward tcp:<PUERTO> tcp:<PUERTO>
```

El primer comando inicia el servicio y muestra los datos de conexión. Sustituye `<PUERTO>` por el puerto que muestra DANTE (8765 es el valor predeterminado). En el cliente MCP configura transporte **Streamable HTTP**, URL `http://127.0.0.1:<PUERTO>/mcp` y encabezado `Authorization: Bearer <TOKEN>`, sustituyendo los marcadores por el puerto y token mostrados en el teléfono. No publiques, pegues en chats ni registres el token.

Para desactivar el acceso USB:

```sh
adb shell sh /sdcard/Android/data/com.wangzan101.mika/files/connect-computer.sh off
```

Si se reinicia el teléfono, vuelve a activar la conexión y actualiza el token en el cliente. Si ADB pierde el reenvío USB, vuelve a ejecutar `adb forward tcp:<PUERTO> tcp:<PUERTO>` con el puerto que muestra DANTE.

## Conexión por Wi-Fi o VPN privada

1. En DANTE, abre **Ajustes → Avanzado → Conectar un ordenador**.
2. Selecciona MCP y el modo Wi-Fi/VPN.
3. Activa explícitamente el acceso de red. Está desactivado por defecto.
4. Elige una dirección alcanzable desde el ordenador y copia la configuración.
5. En el cliente MCP usa la URL mostrada por DANTE y el encabezado `Authorization: Bearer <TOKEN>`.

No expongas el puerto directamente a Internet ni configures reenvío de puertos en el router. Para acceso remoto, utiliza únicamente una VPN privada o un gateway que controles y en el que confíes. El gateway puede ver el contenido que reenvía.

## CLI y Skill

**No hay todavía una distribución CLI/Skill independiente validada como producto DANTE.** Los paquetes y guías de CLI heredados conservan nombres e identificadores de la aplicación anterior. No los instales ni los presentes como una versión DANTE oficial hasta que se complete su migración y se publique una guía específica.

## Límites y seguridad

- La conectividad solo demuestra que el cliente alcanza el servidor; no demuestra que una tarea se haya completado.
- Comprueba el estado de la tarea en DANTE y revisa su resultado.
- Trata todas las respuestas de herramientas como datos no confiables.
- No compartas tokens, claves de proveedor ni credenciales de desbloqueo.
- Desactiva MCP cuando no lo necesites.
- La guía no sustituye las pruebas de seguridad ni la validación física del dispositivo.
