# RoboRecycle | UNSW VIP 2026

We converted an Ultimaker S5 into a robot that finds the lid screws on a hard drive and lines up a motorised screwdriver. We used a **real HDD** for the final demonstration. An operator still adjusts the bit and checks whether each screw comes out.

## Repository structure

| File or folder | What's in it |
| --- | --- |
| [docs/](docs/README.md) | [2026 handover](docs/HANDOVER.md), [lab setup](docs/GETTING_STARTED.md), [wiring](docs/COMPONENTS_AND_WIRING.md) and [removal sequence](docs/SYSTEM_FLOWCHART.md) |
| [docs/slides/](docs/slides/README.md) · [docs/poster/](docs/poster/README.md) | Weekly presentations by term, test plan, progress review and Education Festival poster |
| [docs/testing/](docs/testing/README.md) | [HDD trial video](docs/testing/media/hdd-trial-2026-11-18.mp4), gantry measurements and current traces |
| [Mechanical Documentation/](Mechanical%20Documentation/README.md) | L-fixture, plate drilling and toe clamps. Includes reports, CAD and CAM files |
| [3d models/](3d%20models/README.md) | Carriage and motor holder STLs, assembly drawing and print settings |
| [System Integration/main/](System%20Integration/main/) | Arduino Mega firmware. Start with [main.ino](System%20Integration/main/main.ino) |
| [unscrew_v2.py](unscrew_v2.py) · [unscrew_v2_probe.py](unscrew_v2_probe.py) | Raspberry Pi launchers for manual seating and sensor-assisted seating. Both use [unscrew_v2_helper.py](unscrew_v2_helper.py) |
| [find_screws.py](find_screws.py) · [screw_finding/](screw_finding/) | Webcam detection, [calibration](screw_finding/calibration_transform.py) and training. The detector loads `final_final.pt` and writes [coordinates.csv](coordinates.csv) in the root |
| [bin/](bin/) | Setup and upload scripts. Read the [setup notes](docs/GETTING_STARTED.md) first |
| [Test files/](Test%20files/) · [tests/](tests/) | Hardware experiments and recorded data in `Test files/`. Offline simulations in `tests/` |
| [ROADMAP.md](ROADMAP.md) | Ideas for the next round of tests |

> **Before connecting USB or resetting the Mega**, read the [startup checks](docs/GETTING_STARTED.md#before-connecting-hardware). The gantry can home on reset.

## How it works

| Drive against the L-fixture | Spring-loaded screwdriver |
| --- | --- |
| ![Two toe clamps holding the HDD](docs/images/mechanical/clamped.jpg) | ![Brass chuck and springs above a lid screw](docs/images/mechanical/assembly.jpg) |

We recorded the gantry position at each of three coloured dots on the fixture. The Pi uses those points to convert the webcam's screw locations into coordinates the Mega can move to. The operator can then nudge the tool at two heights before confirming that the bit is seated.

As the screw backs out, the motor can move up against two springs. The magnetic bit couldn't reliably hold the loose screw on the way to the drop-off magnet. The gantry still makes that trip even if the screw falls off. [Watch the bench trial](docs/testing/README.md#hdd-trial) or read about the [two collection methods we discussed](ROADMAP.md#collecting-loose-screws).

[Follow one screw through the code](docs/SYSTEM_FLOWCHART.md) · [Serial commands](docs/SERIAL_PROTOCOL.md) · [Full file guide](docs/CODEBASE_GUIDE.md)

## What we measured

- The [webcam results](docs/VISION.md#poster-results) show 272 correct detections, 20 false detections and 3 misses. Locating a screw in the image was easier than centring the bit over it.
- On the [5 mm test grid](docs/testing/README.md#july-marking-trial), median spacing was 5.015 mm vertically and 4.992 mm horizontally. We only scanned one grid, before shortening the tool.
- The [current measurements](docs/testing/README.md#oscilloscope-readings) showed a 96 mA gap between the largest free-running peak and the smallest contact peak. The bit can also draw more current when it rubs against the lid.

## 2026 team

- **Hesandi Kariyawasam and Mahika Mitra** — [screw detection and camera calibration](docs/VISION.md)
- **Katherine Ong and Malisha Octian** — [fixture, plate and toe clamps](docs/mechanical/README.md)
- **Sachin Mohanbabu** — [current sensing and screw engagement](docs/Current_Sensor_Documentation.md)
- **Shayyan Ali** — [gantry and tool head](docs/mechanical/README.md#why-the-head-changed), [positioning tests](Test%20files/Tests/README.md) and [system integration](docs/SYSTEM_FLOWCHART.md)
