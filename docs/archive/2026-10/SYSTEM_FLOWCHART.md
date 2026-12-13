> **October 2026 archive.** These instructions and drawings predate the final implementation. Do not operate from this snapshot. See the [final workflow](../../SYSTEM_FLOWCHART.md).

# System flowchart

Updated 28 October 2026 from `unscrew_v2.py`, the root-level `find_screws.py` it imports, and the Arduino command handlers. The physical setup no longer uses the load cell. This documents the current Python-driven workflow separately from the experimental RPM/current engagement plan; it does not change executable code.

![Python vision-to-removal cycle and planned engagement](images/system_flowchart.png)

[Full-size diagram](images/system_flowchart.png). Canva uses native editable boxes and connector lines rather than this image.

## Current removal cycle

`python3 unscrew_v2.py` runs the cycle on the Pi. It sends `HOME`, `GOTO`, `DRILL` and `BRAKE` to the Arduino. With the current `USE_CAMERA = True`, it calls `find_screws()` before reading and processing the coordinate list. Camera-to-removal integration already exists.

```mermaid
flowchart LR
  A([Start]) --> B[Open serial at 115200 baud; wait for reset]
  B --> C[HOME; wait for Homed.]
  C --> D[Capture camera frames; YOLO confidence 0.5]
  D --> E{At least 5 detections?}
  E -- No --> D
  E -- Yes --> F[Bounding-box centres; pixels to fixture millimetres]
  F --> G[Write and read coordinates.csv; add XY reference offsets once]
  G --> H[Set initial travelling Z to 80 mm]
  H --> I{Next CSV coordinate?}
  I -- No --> Z[BRAKE; close serial; finish]
  I -- Yes --> J[GOTO screw XY at Z80; operator aligns XY]
  J --> K[Approach Z109; operator adjusts Z up or down]
  K --> L{Operator enters DONE engaged?}
  L -- No --> K
  L -- Yes --> M{Operator action at removal prompt}
  M -- Enter --> N[DRILL -180 degrees at PWM180; keep current Z]
  N --> M
  M -- UP / DOWN --> O[Move Z by 0.5 mm]
  O --> M
  M -- STOP --> P[BRAKE; retract to Z80; skip current screw]
  P --> I
  M -- DONE removed --> Q[BRAKE; retract to Z80]
  Q --> R[Approach 320,200,80; drop-off 320,220,120]
  R --> S{Operator confirms screw off bit?}
  S -- No --> S
  S -- Yes --> T[Return to 320,200,80]
  T --> I
```

Default XY nudges are 0.1 mm. Default contact Z steps are 0.5 mm, with custom distances accepted. `DONE` at the contact prompt is the operator's engagement confirmation. The automatic Z-climb calculation after drill passes is commented out, so do not depict continuous or automatic thread-following lift.

The finder uses `screw_finding/final_final.pt`, camera index 0, fixture origin `(137,130)` pixels and `RATIO = 0.490196078431` mm/pixel. Python then adds gantry offsets `(99.8,98.5)` mm once. These are configured calibration values, not new measurements or validated accuracy claims.

The 8.5 mm search limit and 8-second pass timeout belong to the separate Arduino `runScrewRemovalFlow`, not this Python cycle. Its `DRILL` command calls `Motor_RotateDegrees(...,100000)` and prints `TIMEOUT!` on failure. Python currently waits for `Done.` without handling `TIMEOUT!`, so the diagram does not promise complete error recovery. Do not run the routine without operator supervision and verified clearances.

The older `UNSCREW` / `UNSCREWCHAIN` firmware routines remain available, but are not the execution path above. Their `LoadcellPi_*` functions use manual serial prompts despite legacy naming.

## Experimental engagement test already in code

`UNSCREW_ENGAGE X Y Z [signed_speed] [finish_ms]` is separate from `UNSCREW`; it does not automatically begin the removal cycle or reverse direction when engagement is detected.

```mermaid
flowchart LR
  A[Validate arguments] --> B[Raise before XY travel; approach 20 mm above target Z]
  B --> C[Spin up 1 second; sample free-spin baseline for 1 second]
  C --> D{Baseline valid and stable?}
  D -- No --> Z[Brake; stop Z; report abort]
  D -- Yes --> E[Brake 0.5 seconds; restart; ignore 1 second spin-up]
  E --> F[Bounded Z move to target; sample RPM and motor current]
  F --> G[Record engagement candidate when both signals agree]
  G --> H[Complete the same bounded finish spin either way]
  H --> I[Brake; retract vertically; report detected / not detected]
  F -. BRAKE command or descent timeout .-> Z
```

Current detector settings in `EngagementDetection.h`:

- Compare absolute RPM with a stable free-spin baseline.
- Candidate RPM drop: at least 2.5%, on two checks spaced at least 100 ms apart.
- Candidate current increase: at least 0.08 A above baseline, using a five-sample moving average.
- Require the current rise within a 200 ms coincidence window of RPM confirmation.

These are experimental tuning values, **not proof that the bit is seated** and not calibrated limits for every drill/HDD. The test records detection but finishes the same Z/spin sequence whether detection occurs or not.

## Planned integration

```mermaid
flowchart LR
  A[Stable free-spin RPM/current baseline] --> B[Controlled approach within travel and time bounds]
  B --> C{Sustained RPM drop AND current rise?}
  C -- No --> D{Retry / travel budget remains?}
  D -- Yes --> B
  D -- No --> E[Stop and request operator review]
  C -- Yes --> F[Validate engagement; stop approach]
  F --> G[Hand off to counterclockwise removal passes]
  G --> H[Keep manual release confirmation until separately validated]
```

The planned change replaces Python's manual contact/engagement confirmation with combined RPM/current feedback. Automatic hand-off/reversal, bounded retry handling and reliable release sensing still need integration and validation. Camera-to-gantry coordinates already feed the current Python cycle through the CSV.

Legacy `Loadcell_Init()`, `LOAD` support and load-cell wording remain in the source. They are omitted from the intended physical workflow because the team has removed the load cell. No force threshold or tare step belongs in the new hardware diagram.

Sources: [unscrew_v2.py](../../../unscrew_v2.py), [find_screws.py](../../../find_screws.py), [main.ino](../../../System%20Integration/main/main.ino), [ScrewEngagement.cpp](../../../System%20Integration/main/ScrewEngagement.cpp), [EngagementDetection.h](../../../System%20Integration/main/EngagementDetection.h).
