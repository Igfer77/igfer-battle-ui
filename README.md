**English** · [Español](README.es.md)

<div align="center">
  <img src="docs/media/brand.svg" width="820" alt="Igfer Battle UI for MonMMO">
</div>

## [Download client-0.2.226.jar](https://raw.githubusercontent.com/Igfer77/igfer-battle-ui/5c8f67638f16a14c9e8f526c43645becaa50b303/client-0.2.226.jar)

**Windows · Igfer Battle UI · 17.76 MB**

For **MonMMO 0.2.226** only. If your folder shows a different version, keep the official client.

### Installation

1. Close MonMMO and its launcher. Press **Win + R**, paste `%LOCALAPPDATA%\MonMMO\game\MonMMO\app` and press Enter.
2. Back up the original outside `app`. Replace `client-0.2.226.jar` with the downloaded file. Keep the exact name, without `(1)`.
3. Start the game and use the arrows to select **Settings → Display → Battle → Igfer Battle UI**. Enter a battle and hold **H** for history.

[Help](docs/support.md) · [SHA-256](SHA256SUMS.txt) · [Testing](docs/testing.md) · [Changelog](CHANGELOG.md)

Will Surf hit your teammate? How much HP did your opponent recover last turn? **Igfer Battle UI** puts target previews, stat changes and a turn-by-turn log next to your moves. In doubles and co-op, track all four Pokémon and see who acts next.

In doubles, a gold border shows which Pokémon is choosing its action. Hold **H** to see damage and healing totals for each side by turn. Crowded stat panels highlight the strongest changes and keep the full breakdown on hover.

## In-game screenshots · MonMMO 0.2.226

**Battle and log** · Intimidate lowers Flaaffy’s Attack. The red badge shows the 0.67× multiplier and the log tells you why it changed.

![Flaaffy facing the red Gyarados with the battle log open](docs/media/battle-226.webp)

**Move selection** · Thunder hits for ×4 effectiveness, but has only 70% accuracy. Compare effectiveness and remaining PP before choosing a move.

![Thunder selected with 10 of 10 PP, 110 power and 70% accuracy](docs/media/fight-226.webp)

**Switching Pokémon** · Check Coquito’s HP, moves, PP, ability and held item before switching in.

![Coquito selected with 72 of 106 HP and all four moves visible](docs/media/party-226.webp)

## In battle

| Feature | What to expect |
| --- | --- |
| Singles | Animated HP, percentage, EXP, level, gender, status, types and a gold star for shiny Pokémon. |
| Doubles and co-op | Horizontal cards for each slot. Allies sit at bottom left, opponents at top right, with Poké Balls along the outer edges. |
| Party | Check HP, moves, PP and ability before switching Pokémon. |
| Level up | A compact panel shows each new stat value and how much it increased. |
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
