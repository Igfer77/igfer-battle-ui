**English** · [Español](soporte.md)

# Installation and recovery

[Back to the guide](../README.md) · [PC testing](testing.md)

## The old interface still appears

1. Open **Settings → Display → Battle**, use the arrows to select **Igfer Battle UI** and start a new battle.
2. If only Classic and TestMMO appear, check the version started by the launcher. This build requires 0.2.226.
3. Enable file extensions in Explorer. Confirm that `client-0.2.226.jar` is in the active installation's `app` folder.
4. If the launcher updated the client, keep the official update and wait for a matching patch. Never rename another client to force compatibility.

## Verify the download

Open PowerShell in the download folder and compare the result with [SHA-256](../SHA256SUMS.txt). If it differs, keep your original and [download the JAR again](https://github.com/Igfer77/igfer-battle-ui/raw/refs/heads/main/client-0.2.226.jar).

```powershell
Get-FileHash .\client-0.2.226.jar -Algorithm SHA256
```

## The game crashes

Close the game and launcher and restore the original for your installed version. If the version changed, use the corresponding official client. Include the mode, turn, previous action and resolution in your report. Crop chat, other players' names and private information. Never attach a client, ROM or credentials.
