[English](support.md) · **Español**

# Instalación y recuperación

[Volver a la guía](../README.es.md) · [Pruebas en PC](pruebas.md)

## El juego sigue mostrando la interfaz anterior

1. Abre **Settings → Display → Battle**. Recorre los estilos con las flechas y selecciona **Igfer Battle UI**. Compruébalo en un combate nuevo.
2. Si solo aparecen Classic y TestMMO, confirma la versión que inició el launcher. Esta edición solo admite 0.2.223.
3. En el Explorador activa la visualización de extensiones. Comprueba que el archivo se llama `client-0.2.223.jar` y que está en la carpeta `app` de la instalación que ejecutas.
4. Si el archivo cambió tras actualizar el launcher, utiliza la versión oficial actualizada y espera una edición compatible. No cambies el nombre de otro cliente para forzar su uso.

## Cómo verificar la copia

Abre PowerShell en la carpeta que contiene el archivo. Ejecuta el comando correspondiente y compara el resultado completo con [las huellas SHA-256](../SHA256SUMS.txt).

```powershell
Get-FileHash .\Igfer-RC9.8.8-test.html -Algorithm SHA256
Get-FileHash .\client-0.2.223.jar -Algorithm SHA256
```

El instalador comprueba cada archivo antes de ofrecer la descarga. Hay dos resultados válidos porque el parche conserva la compresión del JAR de partida. Ambos contienen los mismos archivos internos de RC9.8.8-test.

## El navegador muestra código o rechaza el archivo

Usa **Code → Download ZIP** en GitHub, extrae el ZIP y abre el HTML de `download` en Chrome o Edge actualizado. Selecciona un JAR extraído y compatible. Si el verificador no reconoce la versión, conserva tu instalación actual.

## El juego se bloquea

Cierra juego y launcher. Restaura el original de la versión instalada. Si ya cambió la versión, usa el cliente oficial correspondiente. Al reportar el fallo incluye el modo, turno, acción anterior y resolución. Recorta el chat, los nombres de terceros y cualquier dato personal. No adjuntes el cliente, ROM ni datos de acceso.
