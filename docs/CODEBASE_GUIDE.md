# Repository map

[Handover](HANDOVER.md) · [Workflow](SYSTEM_FLOWCHART.md) · [Commands](SERIAL_PROTOCOL.md)

Keep the host scripts in the root. Python resolves adjacent modules there, but the detector also opens weights and writes files relative to the **working directory**. Running from another directory can select different files or leave the host reading a stale CSV.

## Root files

| Path | Role |
| --- | --- |
| [README.md](../README.md), [ROADMAP.md](../ROADMAP.md) | Entry point and open engineering questions. |
| [unscrew_v2.py](../unscrew_v2.py) | Final shared job loop, heights and lift schedule. Manual seating by default. |
| [unscrew_v2_probe.py](../unscrew_v2_probe.py) | Supplies a different preparation function to the same loop. Adds two stationary sensor checks. |
| [unscrew_v2_helper.py](../unscrew_v2_helper.py) | Serial connection and responses, camera invocation, CSV reading, nudging, turns and transfer magnet. |
| [find_screws.py](../find_screws.py) | Active camera calibration, YOLO inference, OpenCV refinement and coordinate export. |
| [unscrew.py](../unscrew.py) | Earlier Python client. Opens serial on import and delegates each screw to the Arduino’s `UNSCREW`. Its prompt handling differs from the final firmware. |
| [coordinates.csv](../coordinates.csv) | Working hand-off. The next camera run overwrites it. `coordinates copy.csv` is a separate snapshot. |
| [calibration_dots.jpg](../calibration_dots.jpg), [saved_image.jpg](../saved_image.jpg), [colours.jpg](../colours.jpg) | Marker and detection examples and a colour reference. The first two are runtime outputs. |
| `final_final.pt`, `fake_hdd_model.pt` | The 13 December layout loads the first from the root. The second is the mock-drive alternative. Earlier checkouts have a different layout, detailed below. |
| `.gitignore`, [editor settings](../.vscode/) | Local exclusions, Arduino board/sketch selection and C++ editor configuration. |

## Directories

| Directory | Contents and when to use them |
| --- | --- |
| [System Integration](../System%20Integration/) | Firmware parent. Build the `main` subdirectory only. |
| [System Integration/main](../System%20Integration/main/) | Complete integrated Mega sketch. See the module table below. |
| [bin](../bin/) | ARM64 Arduino CLI and the setup/upload script. See [setup caveats](GETTING_STARTED.md). |
| [screw_finding](../screw_finding/) | Calibration, training, webcam and development utilities in the 13 December layout. See the revision table below before using an older Pi checkout. |
| [web_cam_7_oct_photos_of_hdd](../web_cam_7_oct_photos_of_hdd/) | 40 October image files. Keep as observations from the earlier camera arrangement. |
| [18th-nov-photos](../18th-nov-photos/) | 80 November image files. Check the source and labels before treating these as a training split. |
| [3d models](../3d%20models/README.md) | S5 carriage assembly diagram, printable parts and fit coupons. These are tool supports, not HDD toe clamps. |
| [Mechanical Documentation](../Mechanical%20Documentation/README.md) | Machining reports, SolidWorks L-fixture prototype, Fusion fixture CAM assembly and toe-clamp jaw. The [mechanical guide](mechanical/README.md) shows the parts on the machine. |
| [Test files](../Test%20files/) | Hardware sketches, host experiments and legacy captures. Some programs move the machine. |
| [Test files/Encoder](../Test%20files/Encoder/) | Standalone spindle encoder sketch. |
| [Test files/motorControl](../Test%20files/motorControl/) | Inherited motor bench sketch and local DC driver copy. Unchanged since the original import. Excluded from the integrated build. |
| [Test files/Tests](../Test%20files/Tests/README.md) | Physical marking experiments and shared runner. Capitalisation matters. |
| [tests](../tests/) | Offline test tree, separate from physical experiments in `Test files`. |
| [tests/engagement](../tests/engagement/) | Native C++ simulations. No robot connection. |
| [stubs](../tests/engagement/stubs/) and [stubs/util](../tests/engagement/stubs/util/) | Arduino, Stepper and atomic-operation stand-ins used by native tests only. |
| [docs](README.md) | Current guides plus [mechanics](mechanical/README.md), [testing](testing/README.md) and [weekly history](HISTORY.md). |
| [docs/mechanical/carriage](mechanical/carriage/README.md) | Annotated measurements of the old housing and two videos explaining the change to independent bearing clamps. |
| [docs/slides](slides/README.md) | Weekly presentations, accuracy test plan and progress review. |
| [docs/poster](poster/README.md) | Education Festival poster, preview and notes on changes since 2 November. |
| [docs/images](images/) | [Mechanical drawings and photos](images/mechanical/) from the reports and [experiment slides](images/testing/) from T2 and T3. |
| [docs/archive](archive/), [2026-10](archive/2026-10/README.md) and [images](archive/2026-10/images/) | October overview, flowchart and images retained to explain earlier design decisions. Superseded operating values. |

## Vision directory changes

[Hesandi’s vision guide](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md) explains the reorganisation. These links point to the 13 December revision.

| File in `screw_finding/` | Purpose |
| --- | --- |
| [calibration_transform.py](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/calibration_transform.py) | Active dot detection, affine transform and pixel conversion. |
| [train_model.py](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/train_model.py) and [config.yaml](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/config.yaml) | Training recipe and dataset paths. [Reproduction caveats](VISION.md). |
| [webcam.py](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/webcam.py) | Earlier video and still capture tests. |
| [helpers.py](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/helpers.py) | Historical development functions outside the active loop. |

At `e7fbf3d`, this folder contained the active weights, an older fixed-ratio `find_screws.py`, a local CSV, webcam utility and `final_model.pt`. The two old copies of `final_model.pt` were byte-identical. The team’s later commits removed both copies, the duplicate detector and the folder CSV, and moved `final_final.pt` to the root. The root detector and root CSV remain the host interface.

## Mega sketch modules

| Module under `System Integration/main/` | Responsibility |
| --- | --- |
| [main.ino](../System%20Integration/main/main.ino) | Startup, serial parsing, logging and older manual removal commands. |
| [STEPPERmotor.cpp](../System%20Integration/main/STEPPERmotor.cpp) and header | Step and direction pins, home switches, pulse calibration, blocking XYZ and cooperative Z motion. |
| [DCmotor.cpp](../System%20Integration/main/DCmotor.cpp) and header | Direction, PWM, brake and rotation until encoder target. |
| [Encoder.cpp](../System%20Integration/main/Encoder.cpp) and header | A transitions, B direction, counts and speed. |
| [Current.cpp](../System%20Integration/main/Current.cpp) and header | A9 ADC conversion to signed current. |
| [EngagementDetection.h](../System%20Integration/main/EngagementDetection.h) | Moving average, baseline validity and coincident RPM/current detector. |
| [ScrewEngagement.cpp](../System%20Integration/main/ScrewEngagement.cpp) and header | Stationary baseline and probe, plus the separate descending experiment. |
| [Loadcell.cpp](../System%20Integration/main/Loadcell.cpp) and header | Legacy HX711 initialisation, tare and raw readings. Compiled and called at boot. |
| [Loadcell_pi.cpp](../System%20Integration/main/Loadcell_pi.cpp) and header | Serial questions and operator decisions used by the older removal flow. |

## Standalone test files

- `Check_EndStop.ino`, `Simple_Move.ino`, `HomeWithPy.ino`, `HomeMoveWithPy.ino` and `ForceTesting.ino` are separate sketches with their own setup/loop functions. Do not compile the entire directory as one sketch.
- `SerialConfig.h` and `serial_config.py` hold test settings. The `Tests` subfolder also has a Python config. The production helper defines its own settings.
- `gantry_control.py` addresses an older command set. `serial_control.py` is an interactive serial console. `gantry_repeat_test.py` is the earlier 5 mm marking grid.
- `drill_free_spinning_capture.py` and `drill_with_harddrive_capture.py` are historical capture clients. See the [CSV provenance and incompatibilities](testing/README.md) before interpreting the results.

The original import is recoverable at `b949dc5`. The inherited standalone sketches are retained for reference. The old README snapshot is available through [Git history](https://github.com/roborecyclevip/2026_robo_recycle/blob/e7fbf3d/docs/README_LEGACY_2026-04-14.md).
