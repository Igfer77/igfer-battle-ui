**English** · [Español](pruebas.md)

# Windows validation

[Back to the guide](../README.md) · [Windows test matrix](../tests/pc-en.csv)

## Windows · MonMMO 0.2.226

The SHA-256 checksum, archive integrity and battle, party and level-up components were verified. These checks do not launch the game.

## 1.0 RC1 · Windows · MonMMO 0.2.224

Simulations covered 500,000 frames, 50,000 stat combinations and 3,500 turns of history. The interface selector passed its test. Windows rendering and live battles, including doubles and co-op, still need validation.

## RC9.9.2 · MonMMO 0.2.223

The interface reuses text measurements and shiny Pokémon names. It also keeps multiple Pokémon in the cache when their IDs map to the same slot. HP and EXP animations stay the same.

Simulations covered 19,200 turns, 500,000 frames across 1,000 sessions and 268,800 move layouts. Checks included 450,000 HP values and 104,000 EXP cases. In a targeted benchmark with four shiny names, four text widths and four colliding IDs, median allocations fell from 1,904 bytes per cycle to under one byte. The general test stayed at 15.28 bytes per simulated frame. These figures do not measure in-game FPS.

## X items in RC9.8.2

Extracted client methods passed 3,440 checks covering six stats, starting stages from −6 to +6, different targets, repeated results and server corrections. The 240 simulated battle sequences were also rerun. Live PC testing is pending.

The interface tracks items used by the local player. A targeted response without a stage update triggers an estimate of two stages. Server rules may differ. An empty target list gives no boost. Report any mismatch with the item, target, prior stage and log message. Check partner uses separately in co-op.

## Previous lab results

The earlier test run used Java 21 with simulated dependencies and class versions adapted in memory. The distributed build retains its original format.

| Check | Result |
| --- | --- |
| 120 singles and 120 doubles sequences of 80 turns | 19,200 simulated turns with no detected failures |
| HP events | 36,819 losses and 16,108 heals checked |
| Targets | 28,800 selections through simulated submission |
| Stats | 273 checks, 1,524 doubles combinations and 5,000 mixed sets |
| Horizontal layout | 576 layouts with 2,304 cards and 4,032 Poké Ball positions |
| Shiny and regular markers | 1,152 drawing checks with and without gender |
| History | Pagination and entry rotation over 3,500 turns |

## Pending Windows tests

Use one CSV copy per PC. Record status, resolution and notes for each case. Compare with Classic where possible. For co-op, note the party leader and both players' interfaces.

Review live results before marking the build stable. Prioritize crashes, incorrect targets, skipped second actions and recovery failures. Simulations do not measure FPS, connectivity or final rendering on each GPU.

## Local verification

From the repository root, use Python 3 to check the downloaded JAR.

```powershell
py tests/verificar.py "C:\path\client-0.2.226.jar"
```

The script checks hashes, archive integrity and key components without running the client.
