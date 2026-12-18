**English** · [Español](README.es.md)

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI for MonMMO">
</div>

## [Download client-0.2.224.jar](https://raw.githubusercontent.com/Igfer77/igfer-battle-ui/586766086f3779e5f1a4eeb364cd089bd83ed5d5/client-0.2.224.jar)

**Windows · Igfer Battle UI 1.0 RC1 · 17.73 MB**

For **MonMMO 0.2.224** only. If your folder shows a different version, keep the official client.

### Installation

1. Close MonMMO and its launcher. Press **Win + R**, paste `%LOCALAPPDATA%\MonMMO\game\MonMMO\app` and press Enter.
2. Back up the original outside `app`. Replace `client-0.2.224.jar` with the downloaded file. Keep the exact name, without `(1)`.
3. Start the game and use the arrows to select **Settings → Display → Battle → Igfer Battle UI**. Enter a battle and hold **H** for history.

[Help](docs/support.md) · [SHA-256](SHA256SUMS.txt) · [Testing](docs/testing.md) · [Changelog](CHANGELOG.md)

Will Surf hit your teammate? How much HP did your opponent recover last turn? **Igfer Battle UI** puts target previews, stat changes and a turn-by-turn log next to your moves. In doubles and co-op, track all four Pokémon and see who acts next.

In doubles, a gold border shows which Pokémon is choosing its action. Hold **H** to see damage and healing totals for each side by turn. Crowded stat panels highlight the strongest changes and keep the full breakdown on hover.

## Battle previews

*These prototypes use icons from the current build and sample battle data. The arena and characters are omitted to keep the panels easy to read.*

**Singles · How much HP did you actually lose?** Blastoise takes 36 damage and recovers 9 HP with Leftovers. The log breaks out both events with their percentages.

![Singles prototype with HP, rain and a color-coded damage and healing log](docs/media/singles-991.png)

**Fight · Compare moves before you commit.** Surf is super effective against Arcanine and has 13 of 15 PP left. Check power, accuracy and category in the panel on the right.

![Fight prototype with Surf selected and its move details](docs/media/moves-991.png)

**Doubles and co-op · Is Surf worth the risk?** Rhydon is weak to Water (×4) and Gyarados resists it (×0.5). The red outline warns that your own Arcanine is in range too (×2).

![Doubles prototype with both opponents in cyan and a red Ally in range warning above Arcanine](docs/media/doubles-991.png)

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

Community PC mod by **Igfer77**. This download contains the modified client. Unaffiliated with MonMMO.
