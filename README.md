# RoboRecycle · UNSW VIP 2026

The 2026 team built a supervised prototype to remove exposed hard-drive lid screws. It positions the screwdriver in two stages.

1. **Move to the target.** The overhead webcam locates a screw. The Pi converts its image position to millimetres and commands the gantry to that XY point.
2. **Make microadjustments.** The operator checks the tip over the screw, nudges it in X, Y or Z and checks again closer to the lid. Both the manual and probe workflows include this step.

After the operator confirms seating, the robot runs the removal sequence and visits a magnet. The operator checks release. Repeatable autonomous disassembly remains open.

> **Before connecting USB or resetting the Mega** read the [startup checks](docs/GETTING_STARTED.md). The firmware can home on reset. The machine has no verified travel envelope in this repository, and a serial acknowledgement does not prove an axis reached home.

## Where to start

| I want to… | Read |
| --- | --- |
| Pick up the project in the lab | [Handover and outstanding evidence](docs/HANDOVER.md) · [Setup and troubleshooting](docs/GETTING_STARTED.md) |
| Decide what to tackle next | [The 2026 team’s suggestions for 2027](ROADMAP.md#suggestions-from-the-2026-team) |
| Follow a screw through the robot | [System flow and operator inputs](docs/SYSTEM_FLOWCHART.md) · [Camera calibration](docs/VISION.md) |
| Trace a wire or identify a component | [Hardware inventory and Mega pin map](docs/COMPONENTS_AND_WIRING.md) · [Pi touchscreen](docs/ULTIMAKER_S5_TOUCHSCREEN.md) |
| Understand or reproduce the mechanical parts | [Fixture, clamps and tool head](docs/mechanical/README.md) · [S5 carriage print guide](3d%20models/README.md) |
| Find a file or command | [Repository map](docs/CODEBASE_GUIDE.md) · [Serial protocol](docs/SERIAL_PROTOCOL.md) |
| See what was measured | [Gantry and current experiments](docs/testing/README.md) · [Probe algorithm](docs/PROBE.md) |
| Recover design decisions | [2026 weekly record and references](docs/HISTORY.md) · [Next investigations](ROADMAP.md) |

## Original team documentation

- [2026 Education Festival poster (PDF)](docs/poster/VIP_Poster_Robo-re-cycle.pdf) shows the annotated robot, clamps, vision results, wiring and oscilloscope capture. [Preview the poster and see what changed after November](docs/poster/README.md).
- [Hesandi’s vision guide](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md) covers training, calibration and detection. [Integration notes](docs/VISION.md) identify the matching files for each checkout.
- [Sachin’s current-sensor handover](docs/Current_Sensor_Documentation.md) records the investigation. Its proposed software sequence differs from the [final probe behaviour](docs/PROBE.md).
- [The mechanical team’s original reports](Mechanical%20Documentation/README.md) contain the complete design and manufacturing accounts. The [illustrated guide](docs/mechanical/README.md) indexes the parts and drawings.

## Final implementation

| Positioning the drive | Aligning the screwdriver |
| --- | --- |
| ![HDD located against the L-fixture with toe clamps](docs/images/mechanical/clamped.jpg) | ![Carriage and sprung tool assembly above a screw](docs/images/mechanical/assembly.jpg) |

```mermaid
flowchart TD
    HDD["HDD against L-fixture and toe clamps"] --> Camera["Webcam and three reference dots"]
    Camera --> Vision["Pi · find_screws.py"]
    Vision --> CSV["coordinates.csv in mm"]
    CSV --> Host["Pi · unscrew_v2.py"]
    Operator["Operator"] <-->|"align, confirm, release"| Host
    Host <-->|"USB serial · 115200"| Mega["Mega 2560"]
    Mega --> Motion["CNC shield and XYZ drivers"]
    Motion --> Gantry["S5 gantry and bed"]
    Stops["End stops"] --> Mega
    Mega --> Driver["DC driver and spindle"]
    Driver --> Feedback["Encoder and current sensor"]
    Feedback --> Mega
```

Run host commands from the repository root. [unscrew_v2.py](unscrew_v2.py) handles manual seating. [unscrew_v2_probe.py](unscrew_v2_probe.py) shares that cycle and adds a stationary load check before the operator confirms. Both use [the same firmware](System%20Integration/main/main.ino). The original [unscrew.py](unscrew.py) drives a separate Arduino routine with different coordinates.

The final control cycle is from `69f3752`. The 13 December vision update at `0f95b32` uses root `final_final.pt`. Checkouts at `e7fbf3d` still use `screw_finding/final_final.pt`. [Check the layout](docs/VISION.md) before deploying to the Pi. The carriage guide covers the revised local design. The [handover](docs/HANDOVER.md) distinguishes code behaviour, lab observations and hardware still to verify. Earlier weekly settings are design history.

## Maintaining the record

Preserve contributors’ original reports and wording. Put later corrections and implementation changes on the linked reference pages and diagrams. For a lab result record the date, revision, hardware, workpiece, settings, method, observations and raw data location. Keep original drawings, editable CAD and reports alongside the explanation. Check relative links in a fresh checkout. Keep private chat exports, credentials and local environments out of Git.
