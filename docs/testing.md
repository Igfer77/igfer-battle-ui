**English** · [Español](pruebas.md)

# RC9.8.1 validation

[Back to the guide](../README.md) · [Windows test matrix](../tests/pc-en.csv)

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
