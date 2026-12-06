# ADR-001 — Identidad DANTE y migración segura de Android

- **Estado:** ACEPTADA COMO ESTRATEGIA PROVISIONAL; migración completa pendiente.
- **Fecha:** 2026-12-05.
- **Alcance:** identidad visible, nombre Gradle, namespace, applicationId, firma y compatibilidad.

## Contexto

La base heredada todavía usa `Mika` en recursos, documentación y nombres internos. También usa `com.wangzan101.mika` como namespace y applicationId. Cambiar el applicationId crea una identidad de paquete distinta para Android y puede impedir que una instalación existente reciba la actualización, además de separar los datos de la aplicación.

## Decisión

1. Aplicar DANTE a las superficies de producto que se puedan cambiar sin romper compatibilidad: nombre de proyecto, etiqueta de aplicación y variantes de desarrollo.
2. Mantener temporalmente el namespace y applicationId heredados hasta definir y probar una migración de publicación y datos.
3. No eliminar ni alterar licencias, NOTICE, copyright o atribuciones del código reutilizado.
4. Inventariar todas las cadenas, recursos, notificaciones, accesos directos, servicios, nombres de actividades, paquetes y documentación que aún exponen Mika.
5. Separar el trabajo de migración de package ID/firma en una fase con plan de instalación, respaldo, actualización y recuperación.
6. No declarar identidad independiente completa mientras una búsqueda de superficies visibles encuentre Mika.

## Consecuencias

- La etiqueta y el nombre del proyecto empiezan a usar DANTE.
- Los nuevos archivos compartidos se guardan en `Download/DANTE/share`; los archivos existentes en `Download/Mika/share` no se mueven ni se eliminan automáticamente.
- Los paquetes internos continúan identificando la procedencia técnica y no se presentan como código originalmente escrito para DANTE.
- Esta decisión no acredita por sí sola una interfaz ni un producto independiente completo.
- Antes de publicar, se debe decidir el identificador definitivo, estrategia de firma y compatibilidad de datos.

## Criterios de salida

- Prueba automatizada que compruebe la ausencia de la marca heredada en superficies de usuario y recursos de producto.
- Revisión manual de pantallas, notificaciones, accesos directos y permisos.
- Plan aprobado de migración del applicationId y firma.
- Compilación y pruebas de instalación/actualización en dispositivos de prueba.
