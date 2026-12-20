[English](support.md) · **Español**

# Instalación y recuperación

[Volver a la guía](../README.es.md) · [Pruebas en PC](pruebas.md)

## El juego sigue mostrando la interfaz anterior

1. Abre **Settings → Display → Battle**. Recorre los estilos con las flechas y selecciona **Igfer Battle UI**. Compruébalo en un combate nuevo.
2. Si solo aparecen Classic y TestMMO, confirma la versión que inició el launcher. Esta edición solo admite 0.2.226.
3. En el Explorador activa la visualización de extensiones. Comprueba que el archivo se llama `client-0.2.226.jar` y que está en la carpeta `app` de la instalación que ejecutas.
4. Si el archivo cambió tras actualizar el launcher, utiliza la versión oficial actualizada y espera una edición compatible. No cambies el nombre de otro cliente para forzar su uso.

## Verificar la descarga

Abre PowerShell en la carpeta del archivo y compara el resultado con [SHA-256](../SHA256SUMS.txt). Si difiere, conserva tu original y vuelve a [descargar el JAR](https://github.com/Igfer77/igfer-battle-ui/raw/refs/heads/main/client-0.2.226.jar).

```powershell
Get-FileHash .\client-0.2.226.jar -Algorithm SHA256
```

## El juego se bloquea

Cierra juego y launcher. Restaura el original de la versión instalada. Si ya cambió la versión, usa el cliente oficial correspondiente. Al reportar el fallo incluye el modo, turno, acción anterior y resolución. Recorta el chat, los nombres de terceros y cualquier dato personal. No adjuntes el cliente, ROM ni datos de acceso.
