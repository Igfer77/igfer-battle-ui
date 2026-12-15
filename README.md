**English** · [Español](README.es.md)

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI for MonMMO">
  <p><strong>Windows PC · MonMMO 0.2.223 · RC9.8.8-test</strong></p>
  <p><a href="#installation">Installation</a> · <a href="#in-battle">Features</a> · <a href="docs/support.md">Troubleshooting</a> · <a href="docs/testing.md">Testing</a> · <a href="CHANGELOG.md">Changelog</a></p>
</div>

Igfer Battle UI brings actions, HP and a turn-by-turn log together in MonMMO. Play singles, doubles or co-op and switch back to the original interface under **Settings → Display → Battle**.

**RC9.8.8-test** · Fight keeps its 2 × 2 layout. Each card shows the type on the left, an effectiveness multiplier and a PP counter. Yellow marks your selection.

![Singles battle showing Iron Thorns and Ponyta, with actions on the left and the log on the right](docs/media/singles.png)

> **Before installing**  
> This release candidate is for PC testing. Check that your client is **0.2.223**. If the launcher has updated to another version, keep that client and wait for a compatible patch.

## Installation

1. Open [Igfer-RC9.8.8-test.html](download/Igfer-RC9.8.8-test.html) on GitHub and click **Download raw file**. If you used **Code → Download ZIP**, extract the archive and find the HTML file under `download`.
2. Close the game and launcher. Press **Win + R** and open the default installation folder.

   ```text
   %LOCALAPPDATA%\MonMMO\game\MonMMO\app
   ```

3. Back up `client-0.2.223.jar` outside the game folder. Keep the original for recovery.
4. Open the saved HTML file in an up-to-date Chrome or Edge browser. Choose **English** if needed. Click **Choose my JAR** and select the installed file. The patcher processes it locally and checks both input and output using SHA-256.
5. Click **Download verified JAR**. Copy the result to `app` and confirm replacement. Keep the exact name `client-0.2.223.jar`, removing any suffix such as `(1)`.
6. Start MonMMO, select **Settings → Display → Battle → Igfer Battle UI** and enter a new battle. Hold **H** to check the history.

The patcher recognizes 17 verified builds, including the original client, RC9.8.2 and test builds through RC9.8.7. Each player needs their own [MonMMO installation](https://monmmo.com/download).

## In battle

| Feature | What to expect |
| --- | --- |
| Singles | Animated HP, percentage, EXP, level, gender, status, types and a gold star for shiny Pokémon. |
| Doubles and co-op | Horizontal cards for each slot. Allies sit at bottom left, opponents at top right, with Poké Balls along the outer edges. |
| Fight | Type, category, power, accuracy, priority, PP, effectiveness and move description. |
| Targets | Choose an opponent or ally when the move permits it. The client handles each player's turn. |
| Mega Evolution | The icon in move details activates when the game allows it and the Pokémon holds a compatible stone. |
| X items | After a reported effect on your target, the HUD estimates +2 stages if a stage update is missing. [Test notes](docs/testing.md) |
| Stat changes | Green boosts and red drops. Compact stage labels keep crowded doubles cards readable. |
| Field and abilities | Field effects, ability announcements with sprites and hover details. |
| Battle log | Turn history with damage and healing in HP and percentages based on client data. |

![Preview of the move cards with Seed Bomb selected](docs/media/moves-hd.png)

*Design preview. Text size varies with the window. The battle screenshot above shows an earlier build.*

### Reading the log

Hold **H**, use **PgUp / PgDn** to navigate and release **H** to return. Losing 36 of 144 HP appears as `−36 HP · 25%`. If the server scales opponent HP, the values reflect that scale. Hidden HP cannot be inferred from the log.

### Switching back

Select **Classic** or **TestMMO** and enter a new battle. To remove the modification, close the game and launcher and restore the original JAR for the same version. [Check your installed file](docs/support.md).

---

Community project by **Igfer77**. Unaffiliated with MonMMO. This PC distribution excludes ROMs, credentials and the full client. Android is outside the scope of this build.
