# Publicación de DANTE

## Cómo funciona la actualización dentro de la app

- `MikaLinks.LATEST_RELEASE_API` consulta `https://api.github.com/repos/dante1k/dante-assistant-android-clean/releases/latest`.
  GitHub solo devuelve releases **publicadas y no prerelease**; los borradores nunca se ofrecen a los usuarios.
- Si la API falla (sin red, límite de peticiones), `UpdateProbe` intenta la página de releases y los espejos configurados;
  la UI muestra "sin conexión" en lugar de fallar.
- `ApkIntegrity`/`DownloadUrls` solo aceptan APK alojados en las releases de DANTE (o espejo + esa URL exacta) y,
  tras descargar, verifican tamaño, SHA-256, nombre de paquete, versión (debe coincidir con la etiqueta y ser más nueva)
  y que el certificado de firma sea el mismo que el instalado. Un APK de Mika (otra clave, otro paquete) se rechaza.
- Los paquetes de voz offline siguen alojados en la release `voice-models-v1` del proyecto original Mika
  (`MikaLinks.VOICE_MODELS_RELEASES`), con hashes fijados en `assets/voice-models/catalog.json`. Esa confianza está
  separada de la de actualizaciones: una URL de releases de DANTE no se acepta como paquete de voz y viceversa.

## Nombres de los artefactos

- `DANTE-v<versión>.apk` (universal) y `DANTE-v<versión>-arm64.apk` (solo arm64-v8a).
- `SHA256SUMS.txt` con los hashes.

## Preparación única (requiere al propietario)

1. Crear la clave de DANTE (guárdala fuera del repositorio, con copia de seguridad; si se pierde no se podrá actualizar):
   `keytool -genkeypair -v -keystore dante-release.jks -alias dante -keyalg RSA -keysize 4096 -validity 10000`
2. En GitHub → Settings → Secrets and variables → Actions, crear:
   - `DANTE_RELEASE_KEYSTORE_BASE64` = `base64 -w0 dante-release.jks`
   - `DANTE_RELEASE_STORE_PASSWORD`
   - `DANTE_RELEASE_KEY_ALIAS` (por ejemplo `dante`)

## Publicar una versión

1. Subir `versionCode` y `versionName` en `app/build.gradle.kts` (por PR, con CI verde).
2. Etiquetar el commit de `public-clean`: `git tag v<versionName> && git push origin v<versionName>`.
3. El workflow **DANTE release** ejecuta pruebas, compila, firma, verifica con `apksigner verify` y crea un
   **borrador prerelease** con los APK y `SHA256SUMS.txt`.
4. Revisar el borrador, instalar el APK en un teléfono, y solo entonces publicarlo (desmarcar prerelease).

## Firma local

Con `danteReleaseStoreFile`, `danteReleaseStorePassword` y `danteReleaseKeyAlias` en `~/.gradle/gradle.properties`,
`./gradlew :app:assembleRelease` genera los APK firmados en `app/build/outputs/apk/release/`.

## Nota de compatibilidad

Las versiones de depuración (`assembleDebug`) usan la clave debug del runner de CI. Pasar de un APK debug a uno release
firmado con la clave de DANTE requiere desinstalar una vez (Android no permite cambiar de firma sin linaje de rotación).
