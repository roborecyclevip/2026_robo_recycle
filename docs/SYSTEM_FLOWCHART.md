# From camera frame to drop-off

[Setup and reset precautions](GETTING_STARTED.md) · [Vision](VISION.md) · [Serial commands](SERIAL_PROTOCOL.md)

The two launchers share [main and unscrew](../unscrew_v2.py). Only their engagement step differs. Both can move as soon as they connect. The values here describe the final code in millimetres. They depend on the installed tool, fixture and home position.

```mermaid
flowchart TD
    A["Open serial and send HOME"] --> B["Scan at X0 Y0 Z200"]
    B --> C["Detect dots and screws and write CSV"]
    C --> D["Read non-negative targets and move to Z190"]
    D --> E{"Another target?"}
    E -->|No| F["Close serial"]
    E -->|Yes| G["Automatic XY move at Z190"]
    G --> G1["Operator nudges at Z200"]
    G1 --> G2["Operator refines at Z205"]
    G2 --> H{"Launcher"}
    H -->|Manual| I{"At Z207, empty answer?"}
    I -->|No| J["Retract to Z190 and skip"]
    J --> E
    H -->|Probe| K{"Baseline at Z190 ready?"}
    K -->|Yes| L{"At Z207, possible engagement and YES?"}
    K -->|No| M["Raise error and inspect position"]
    L -->|No| M
    L -->|Yes| N["Rotate and lift for each requested turn"]
    I -->|Yes| N
    N --> O["Brake and command Z202"]
    O --> P["Retract, move to magnet and wait for operator input"]
    P --> Q["Lift to Z190"]
    Q --> E
```

## Positioning and microadjustments

**Stage 1 · automatic travel.** Each CSV row supplies an absolute XY target. The robot travels there at Z190 before approaching the screw. Vision supplies the starting point. It does not continuously track the screwdriver or correct the gantry while it moves.

**Stage 2 · manual microadjustments.** The operator compares the bit with the recess and makes small corrections, first at Z200 and again at Z205. Up and down let the operator change the gap while judging alignment. The corrected X and Y become the starting point for the next stage. Each new stage commands its own absolute Z. The corrections apply to this screw only and do not rewrite the CSV or recalibrate the camera.

For example, a target at X30.0 Y40.0 followed by `R 0.2` and `F 0.1` becomes X30.2 Y40.1. A subsequent `UP 0.1` at Z200 changes the current height to Z199.9. After `DONE`, the fine approach goes to X30.2 Y40.1 Z205. This illustrates how the code propagates corrections. Actual positions depend on calibration.

Both launchers use these two stages. The probe changes how the system checks **seating after alignment**. It does not automate the microadjustments.

## What the operator sees

| Step | Behaviour |
| --- | --- |
| Launch | `python3 unscrew_v2.py` selects manual seating. `python3 unscrew_v2_probe.py` selects the [probe callback](../unscrew_v2_probe.py). Both use [the same helper](../unscrew_v2_helper.py). |
| Scan | With `USE_CAMERA = True`, the host positions the gantry, calls the root detector, reads the CSV and prints the list. It immediately proceeds to the job. |
| Coarse and fine alignment | F/B change Y by +/−, R/L change X by +/−, D/U change Z by +/−. Larger Z closes the gap. A distance is optional, so `R 0.5` requests 0.5 mm while `R` requests 0.1 mm. Enter repeats the last nudge, or exits if none was made. `DONE` or `.` exits. Only X and Y carry forward. |
| Manual seating | At Z207, Enter accepts. `S` or any other nonempty answer skips this screw and retracts. It does **not** cancel the remaining job. |
| Probe seating | Measure free spin at Z190, brake, then probe at Z207 with stationary axes. Only `READY` followed by `POSSIBLE_ENGAGEMENT` and an explicit `YES` continues. Other results terminate the script. |
| Removal | Each request sends positive 1,600 command units. The first PWM is 20, followed by ten at 50. Each completed request is followed by a 0.5 mm lift. |
| Transfer | After braking and the final Z move, retract at the screw, travel to X205 Y145 at Z190, then approach Z215. Press Enter once the screw has left the bit. This prompt accepts any input. The head retracts before continuing. |
| End | `All screws done.` means the list was exhausted. It can also appear for an empty list or after skips. There is no final home or automatic verification of success. |

### When the bit arrives empty

The [drop-off routine](../unscrew_v2_helper.py) runs after the turn sequence even if the screw fell off during the lift or the move. The prompt only asks whether the bit is clear. Confirm where the screw landed before logging a successful transfer. See [screws falling off the bit](HANDOVER.md#screws-falling-off-the-bit).

## Two calibration details to verify

The eleven increments raise the tool by 5.5 mm, reaching Z201.5 from Z207. The following absolute move uses `TOTAL_CLIMB_MM = 5`, which commands Z202, **0.5 mm back toward the work**. Check the clearance and intended motion before a trial.

The helper treats 1,600 as one physical turn. The firmware calls that field degrees and calculates `abs(long(degrees × 900 / 360))`, or 4,000 encoder counts for this request. Verify actual spindle rotation with the installed drive before inferring thread rise. The 0.5 mm increment is a software setting, independent of which workpiece is loaded.

The older `UNSCREW` command and descending `UNSCREW_ENGAGE` test have different paths. Neither is sent by these two launchers. The [October diagram](archive/2026-10/SYSTEM_FLOWCHART.md) is retained solely as design history.
