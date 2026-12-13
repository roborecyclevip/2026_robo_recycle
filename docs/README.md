# RoboRecycle documentation

[Repository structure](../README.md#repository-structure) · [2026 handover](HANDOVER.md) · [Project poster](poster/README.md)

## In the lab

- [Start the Pi and Mega](GETTING_STARTED.md) and check the [wiring and end stops](COMPONENTS_AND_WIRING.md).
- [Locate and clamp the drive](mechanical/README.md), then [check the three calibration dots](VISION.md#reference-plane).
- [Follow a screw through the removal cycle](SYSTEM_FLOWCHART.md) or look up a [serial command](SERIAL_PROTOCOL.md).
- [Set up the S5 touchscreen](ULTIMAKER_S5_TOUCHSCREEN.md).

## Design and testing

| Part | Drawings, code and tests |
| --- | --- |
| Fixture and toe clamps | [Machining and assembly](mechanical/README.md) · [Reports and CAD](../Mechanical%20Documentation/README.md) |
| Carriage and screwdriver | [Bearing measurements and videos](mechanical/carriage/README.md) · [Print files](../3d%20models/README.md) · [Brass chuck and springs](mechanical/README.md#brass-chuck-and-springs) |
| Computer vision | [Training and detection](vision_system_documentation.md) · [Calibration and troubleshooting](VISION.md) · [CV model development](https://docs.google.com/document/d/1X32gtT6UQYq_DP36-qoqvC3foMV0RIVLwYZy7rOCgAo/edit) |
| Screw engagement | [Current sensor experiments](Current_Sensor_Documentation.md) · [Probe logic](PROBE.md) |
| System tests | [HDD trial video](testing/README.md#hdd-trial) · [Gantry grid](testing/README.md#july-marking-trial) · [Oscilloscope readings](testing/README.md#oscilloscope-readings) |

[Code guide](CODEBASE_GUIDE.md) · [Slides](slides/README.md) · [Weekly notes](HISTORY.md) · [Future work](../ROADMAP.md) · [Acknowledgements](ACKNOWLEDGEMENTS.md)
