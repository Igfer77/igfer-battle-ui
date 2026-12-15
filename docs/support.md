**English** · [Español](soporte.md)

# Installation and recovery

[Back to the guide](../README.md) · [PC testing](testing.md)

## The old interface still appears

1. Open **Settings → Display → Battle**, use the arrows to select **Igfer Battle UI** and start a new battle.
2. If only Classic and TestMMO appear, check the version started by the launcher. This build requires 0.2.223.
3. Enable file extensions in Explorer. Confirm that `client-0.2.223.jar` is in the active installation's `app` folder.
4. If the launcher updated the client, keep the official update and wait for a matching patch. Never rename another client to force compatibility.

## Verify a download

Open PowerShell in the folder containing the file. Run the relevant command and compare the complete result with [SHA-256 checksums](../SHA256SUMS.txt).

```powershell
Get-FileHash .\Igfer-RC9.8.8-test.html -Algorithm SHA256
Get-FileHash .\client-0.2.223.jar -Algorithm SHA256
```

The patcher verifies each output before offering the download. Two valid hashes reflect differences in JAR compression. Both builds contain the same RC9.8.8-test files.

## The browser shows code or rejects the file

Use **Code → Download ZIP** on GitHub. Extract the archive and open the HTML file under `download` in an updated Chrome or Edge browser. Select an extracted, supported JAR. Keep your current installation if verification fails.

## The game crashes

Close the game and launcher and restore the original for your installed version. If the version changed, use the corresponding official client. Include the mode, turn, previous action and resolution in your report. Crop chat, other players' names and private information. Never attach a client, ROM or credentials.
