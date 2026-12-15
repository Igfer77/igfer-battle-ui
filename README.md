**English** · [Español](README.es.md)

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI for MonMMO">
  <p><strong>Windows PC · MonMMO 0.2.223 · RC9.9.1</strong></p>
  <p><a href="#rc991-in-action">Previews</a> · <a href="#installation">Installation</a> · <a href="#in-battle">Features</a> · <a href="docs/support.md">Troubleshooting</a> · <a href="docs/testing.md">Testing</a> · <a href="CHANGELOG.md">Changelog</a></p>
</div>

# See the field before you pick a move

Will Surf hit your teammate? How much HP did your opponent recover last turn? **Igfer Battle UI** puts target previews, stat changes and a turn-by-turn log next to your moves. In doubles and co-op, track all four Pokémon and see who acts next.

**[Download for Windows · ZIP](https://github.com/Igfer77/igfer-battle-ui/archive/refs/heads/main.zip)** · [Get help](docs/support.md) · [Report a problem](https://github.com/Igfer77/igfer-battle-ui/issues/new/choose)

> Release candidate for [MonMMO](https://monmmo.com/download) **0.2.223**. If your launcher has moved to a newer version, keep the official update.

## RC9.9.1 in action

*These prototypes use icons from the current build and sample battle data. The arena and characters are omitted to keep the panels easy to read.*

**Singles · How much HP did you actually lose?** Blastoise takes 36 damage and recovers 9 HP with Leftovers. The log breaks out both events with their percentages.

![Singles prototype with HP, rain and a color-coded damage and healing log](docs/media/singles-991.png)

**Fight · Compare moves before you commit.** Surf is super effective against Arcanine and has 13 of 15 PP left. Check power, accuracy and category in the panel on the right.

![Fight prototype with Surf selected and its move details](docs/media/moves-991.png)

**Doubles and co-op · Is Surf worth the risk?** Rhydon is weak to Water (×4) and Gyarados resists it (×0.5). The red outline warns that your own Arcanine is in range too (×2).

![Doubles prototype with both opponents in cyan and a red Ally in range warning above Arcanine](docs/media/doubles-991.png)

## Installation

1. **Extract the ZIP** and open the `download` folder. Close MonMMO and its launcher.
2. Press **Win + R**, paste `%LOCALAPPDATA%\MonMMO\game\MonMMO\app` and press Enter. **Copy** `client-0.2.223.jar` to a separate backup folder. Keep the `app` window open.
3. Open **Igfer-RC9.9.1.html** in Chrome or Edge. Click **Choose my JAR**, select the file in `app`, then click **Download verified JAR**. Processing stays on your PC.
4. Copy the downloaded JAR into `app` and confirm replacement. The exact name must be `client-0.2.223.jar`. Remove any suffix such as `(1)` before copying.
5. Launch the game and select **Settings → Display → Battle → Igfer Battle UI**. Enter a new battle and hold **H** to see the history.

Already using Igfer? Follow the same steps and keep your original backup. If the patcher rejects your file, [check your version](docs/support.md).

## What's new in RC9.9.1

- **Before you attack**, yellow marks your target and cyan shows alternatives. For supported spread moves, red warns that an ally is in the projected area.
- **During the turn**, spot weather, terrain and screens by their icons. Hover over a card for details.
- **After the turn**, hold **H** to review damage and healing. HP and EXP bars use the familiar RC9.8.8 animations again.

![Icon guide for weather, terrain, hazards, screens and other field effects](docs/media/field-hd.png)

Spread previews recognize 31 moves by English name. Effectiveness uses visible types. Abilities and other effects can change the outcome. Observed move tracking relies on English battle messages.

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

### Reading the log

Hold **H**, use **PgUp / PgDn** to navigate and release **H** to return. Losing 36 of 144 HP appears as `−36 HP · 25%`. If the server scales opponent HP, the values reflect that scale. Hidden HP cannot be inferred from the log.

### Switching back

Select **Classic** or **TestMMO** and enter a new battle. To remove the modification, close the game and launcher and restore the original JAR for the same version. [Check your installed file](docs/support.md).

---

Community project by **Igfer77**. Unaffiliated with MonMMO. This PC distribution excludes ROMs, credentials and the full client. Android is outside the scope of this build.
