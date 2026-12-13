# RoboRecycle · UNSW VIP 2026

[Project poster](docs/poster/README.md) · [Experimental results](docs/testing/README.md) · [Handover](docs/HANDOVER.md) · [Documentation index](docs/README.md)

RoboRecycle investigates how a robot could take apart hard disk drives for material recovery. The 2026 team focused on removing the exposed lid screws without damaging the drive. The prototype uses an Ultimaker S5 gantry, an overhead camera and a motorised screwdriver.

The camera locates each screw and the gantry moves to the target. An operator then adjusts the tip at two heights, confirms that the bit is seated and checks screw release at the magnet. **The system still requires supervision.** The team did not establish an autonomous removal rate.

| Locating the drive | Aligning the screwdriver |
| --- | --- |
| ![Hard drive seated against the L-fixture and held by toe clamps](docs/images/mechanical/clamped.jpg) | ![Carriage and sprung tool assembly above the drive](docs/images/mechanical/assembly.jpg) |

## What the team measured

| Question | 2026 evidence | Limit of the result |
| --- | --- | --- |
| Can the camera find screws? | The [poster’s confusion matrix](docs/VISION.md#poster-results) shows 272 correct detections, 20 false detections and 3 missed screws. | A correct detection can still map to the wrong physical position. |
| How accurately does the gantry move? | The [single grid scan](docs/testing/README.md#july-marking-trial) gave median spacings of 5.015 mm vertically and 4.992 mm horizontally for a 5 mm target. | Paper curvature affected the scan. The team did not repeat it after shortening the screwdriver. Absolute positioning accuracy remains open. |
| Can the tool detect contact? | The [oscilloscope readings](docs/testing/README.md#oscilloscope-readings) show a 96 mA gap between the largest free-running peak and smallest contact peak. | Contact can also occur when the bit is misaligned. The operator verifies seating. |

## Continuing the project

> **Before connecting USB or resetting the Mega**, read the [startup checks](docs/GETTING_STARTED.md#before-connecting-hardware). The firmware can home on reset. Confirm clearances and stopping arrangements with the lab supervisor.

1. Read the [handover](docs/HANDOVER.md) for the condition of each subsystem, outstanding questions and a first lab session plan.
2. Match the physical machine to the [component and wiring guide](docs/COMPONENTS_AND_WIRING.md). Follow [setup and troubleshooting](docs/GETTING_STARTED.md) and check [camera calibration](docs/VISION.md).
3. Follow [one screw through the system](docs/SYSTEM_FLOWCHART.md), including operator prompts, failed engagement and release. The [repository map](docs/CODEBASE_GUIDE.md) and [serial protocol](docs/SERIAL_PROTOCOL.md) identify the relevant files and commands.
4. Review the [weekly engineering record](docs/HISTORY.md) and [future work](ROADMAP.md) before choosing the next experiment.

## Original team documentation

| Project area | Original material | Implementation notes |
| --- | --- | --- |
| Vision · Hesandi Kariyawasam and Mahika Mitra | [Hesandi’s vision guide](docs/vision_system_documentation.md) · [CV model development](https://docs.google.com/document/d/1X32gtT6UQYq_DP36-qoqvC3foMV0RIVLwYZy7rOCgAo/edit) | [Calibration and detection](docs/VISION.md) |
| Workholding · Katherine Ong and Malisha Octian | [Fixture and plate report](Mechanical%20Documentation/Fixture%20and%20Plate%20Drilling%20Documentation.pdf) · [Toe-clamp report](Mechanical%20Documentation/Toe%20Clamps%20Documenttaion.pdf) · [CAD and CAM](Mechanical%20Documentation/README.md#cad-and-cam) | [Illustrated mechanical guide](docs/mechanical/README.md) |
| Engagement · Sachin Mohanbabu | [Current sensing and screw engagement](docs/Current_Sensor_Documentation.md) | [Final probe behaviour](docs/PROBE.md) |
| Gantry and integration · Shayyan Ali | [Positioning tests](Test%20files/Tests/README.md) · [Carriage measurements and videos](docs/mechanical/carriage/README.md) · [Print guide](3d%20models/README.md) | [Control sequence](docs/SYSTEM_FLOWCHART.md) · [S5 display](docs/ULTIMAKER_S5_TOUCHSCREEN.md) |
| Full team | [Education Festival poster (PDF)](docs/poster/VIP_Poster_Robo-re-cycle.pdf) · [Weekly presentations](docs/HISTORY.md) | [Changes after the poster](docs/poster/README.md) |

## System architecture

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

The final control cycle is from `69f3752`. The 13 December vision update at `0f95b32` uses root `final_final.pt`. Checkouts at `e7fbf3d` still use `screw_finding/final_final.pt`. [Check the layout](docs/VISION.md) before deploying to the Pi. The [handover](docs/HANDOVER.md) distinguishes code behaviour, lab observations and hardware still to verify. Earlier weekly settings are design history.

## Maintaining the record

Preserve contributors’ original reports and wording. Put later corrections and implementation changes on the linked reference pages and diagrams. For a lab result record the date, revision, hardware, workpiece, settings, method, observations and raw data location. Keep original drawings, editable CAD and reports alongside the explanation. Check relative links in a fresh checkout. Keep private chat exports, credentials and local environments out of Git.
