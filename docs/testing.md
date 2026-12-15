**English** · [Español](pruebas.md)

# RC9.9.1 validation

[Back to the guide](../README.md) · [Windows test matrix](../tests/pc-en.csv)

## RC9.9.1 · Lab checks

We matched 450,000 HP values against RC9.8.8 and checked EXP bar widths in 104,000 cases including level transitions. We simulated 1,000 sessions of 500 frames with resizing and cleanup between battles. Patcher tests ran in Node with a simulated page.

Before marking this build stable, test a level-up, Surf alongside an ally, the second target in doubles, H history and backup recovery on Windows. Include a co-op partner using Classic.

## Move cards

Tests covered 268,800 combinations of dimensions, labels, PP and effectiveness using extracted methods and simulated dependencies. Checks also covered 602 panel placements and 249 category draws. Regression tests simulated 19,200 turns. Both patcher languages were tested with 20 supported inputs.

Live rendering and performance still need Windows testing. Check long move names, low PP, target selection and returning to Fight in singles and doubles.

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

From the repository root, use Python 3 to check a generated JAR.

```powershell
py tests/verificar.py "C:\path\client-0.2.223.jar"
```

The script checks hashes, archive integrity and key components without running the client.
