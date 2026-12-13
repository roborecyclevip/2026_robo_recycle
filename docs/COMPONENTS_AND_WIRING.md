# Hardware inventory and wiring

[Project index](../README.md) · [Mechanical drawings](mechanical/README.md) · [Startup checks](HANDOVER.md)

The pin numbers come from the Mega sketch. We left the wires unlabelled. Trace each lead before reconnecting it. The diagram shows signal paths and omits the power distribution.

For gantry faults we unplugged the gantry supply. We didn't verify a whole-machine emergency stop. Confirm which circuits remain live with the lab supervisor before applying power.

The lower-right **Hardware Integration** panel of the [2026 poster](poster/VIP_Poster_Robo-re-cycle.pdf) shows the Pi, Mega, spindle driver, ACS712 and stepper connections. The central annotated drawing locates them on the chassis. Compare the sketches with the installed boards before tracing individual pins.

The rails and end stops are visible on the frame. The poster gives their approximate locations. We didn't record exact switch offsets. Moving a switch changes the home reference, so check the [dot coordinates](VISION.md#reference-plane) afterwards.

## Hardware

| Assembly | Parts and role | Basis and limitations |
| --- | --- | --- |
| Frame | Repurposed Ultimaker S5 frame, XY rods, bearings, belts, pulleys, carriage, Z bed and drive | Provides relative XYZ movement. Inspect bed level, play and clearance after tool changes. |
| Axis drive | 3 stepper axes, CNC shield, stepper drivers and 3 home switches | T2 W10 identifies MOONS’ 17HD2048-14N and TMC2208. T3 W1 reports a change to 1/16 stepping. Verify each axis label, shield revision and jumpers in situ. |
| Host | Raspberry Pi 4 Model B, USB serial cable, graphical terminal, storage and keyboard input | The [working display setup](ULTIMAKER_S5_TOUCHSCREEN.md) records board revision 1.1. A suitably configured laptop can host the workflow. |
| Controller | Arduino Mega 2560 with ATmega2560 | Serial parser, switch inputs, motion, spindle and telemetry. The Pi runs the camera and job sequence. |
| Imaging | USB webcam on a pole, saddle clips, two LED bars and three coloured dots on the L-fixture | [Camera and lighting details](VISION.md#reference-plane). The detector opens camera 0. |
| Workholding | Drilled plate, wooden L-locator, levelling lid, aluminium slotted clamp bodies, moving jaws and fasteners | Positions the HDD and leaves its lid visible. [Manufacturing record](mechanical/README.md). |
| Drive and tool | Geared DC motor, dual-channel encoder, motor driver, chuck/coupling, bit and motor holder | T2 W4 lists a 12 V, 131:1, 83 RPM motor. The sensor handover names FIT0185 and DRI0041 (dual 7 A) from the inherited setup. Verify labels after the later coupling work before ordering. |
| Tool support | ABS carriage, PLA lower holder, brass chuck and two springs on long faceplate screws | [Print settings](../3d%20models/README.md) and [assembly](mechanical/README.md#brass-chuck-and-springs). |
| Screw collection | Magnetic bit and separate drop-off magnet | The [screw can fall off during transfer](HANDOVER.md#screws-falling-off-the-bit). The controller cannot detect this. |
| Feedback | ACS712 5 A Hall current module and spindle encoder | The firmware assumes 185 mV/A. Check zero, polarity and sensor variant before comparing trials. |
| Display | S5 module, HDMI cable and Pi micro-HDMI adapter | Video and touch use HDMI/DDC. Optional for control. |
| Bench work | Oscilloscope and current probe, multimeter, pen or marking tip and paper, mock HDD with M6 inserts | Test equipment and test pieces, separate from the installed controller. |
| Legacy | Load cell and its wiring disconnected. The sketch still calls HX711 tare. | [Why this still affects boot](HANDOVER.md). |
| Power | Pi supply, axis and spindle power paths, lighting supply and isolation | Actual rail ratings, return paths, protection and switching have not been verified. Do not infer supply wiring from a motor rating. |

## Controller signals

```mermaid
flowchart TD
    Cam["Webcam"] -->|USB| Pi["Raspberry Pi"]
    Pi <-->|"HDMI and DDC"| Screen["S5 display"]
    Pi <-->|"USB serial"| Mega["Mega 2560"]
    Mega -->|"STEP and DIR"| Shield["CNC shield"]
    Shield --> Axes["XYZ drivers and motors"]
    Switches["X, Y, Z switches"] -->|"D9, D10, D11"| Mega
    Mega -->|"D41, D43, D45"| Bridge["DC motor driver"]
    Bridge --> Sensor["ACS712 in motor lead"]
    Sensor --> Motor["Spindle"]
    Motor --> Encoder["Encoder A and B"]
    Encoder -->|"D21, D25"| Mega
    Sensor -->|"OUT to A9"| Mega
```

The lower branch shows signal direction and the measured motor lead. The second motor terminal returns to the other driver output.

| Axis | STEP | DIR | End stop | Software scale | Source |
| --- | --- | --- | --- | --- | --- |
| X | D2 | D5 | **D9** | 10,000 / 69.5 ≈ 143.885 steps/mm | [STEPPERmotor.cpp](../System%20Integration/main/STEPPERmotor.cpp) |
| Y | D3 | D6 | **D10** | 10,000 / 69.5 ≈ 143.885 steps/mm | Same |
| Z | D4 | D7 | D11 | 10,000 / 25.08 ≈ 398.724 steps/mm | Same |

The old guide swapped X and Y switch pins. All three use `INPUT_PULLUP`, released HIGH and active LOW. A short can also appear active. Z homes first, then X and Y. Z uses the opposite direction convention in the driver code. The finite-move intervals configured are 10 µs for XY and 33 µs for Z. Command resolution is about 0.00695 mm XY and 0.002508 mm Z per step. These are software conversions, not physical accuracy measurements.

| Mega pin | Other end | How it is used |
| --- | --- | --- |
| D41, D43 | Motor driver IN1, IN2 | [DCmotor.cpp](../System%20Integration/main/DCmotor.cpp) uses HIGH/LOW for forward, LOW/HIGH for reverse and LOW/LOW for brake. Verify shaft direction on the installed motor. |
| D45 | Driver ENA | PWM magnitude 0–255. |
| D21 | Encoder A | [Encoder.cpp](../System%20Integration/main/Encoder.cpp) uses CHANGE interrupts. |
| D25 | Encoder B | Read alongside A for direction. Firmware scale is 900 counts/revolution. |
| A9 | ACS712 OUT | [Current.cpp](../System%20Integration/main/Current.cpp) reads a signed current estimate. |
| A14, A15 | HX711 DOUT, SCK | [Legacy definitions](../System%20Integration/main/Loadcell.h). No physical force feedback in the Python cycle. |

## Current and display connections

The 2026 sensor notes place the ACS712 in series. Driver output 1 goes to IP+, IP− to motor terminal 1, and terminal 2 returns to driver output 2. The sensing side uses Mega 5 V, GND and A9. Keep this separate from the Pi GPIO. Verify actual orientation before interpreting signed logs. See [calibration and detection](PROBE.md).

The first Pi micro-HDMI output feeds the S5 screen via an adapter. The successful setup exposed I²C adapter 20, expander 0x24, touch 0x38 and light controller 0x60. Those are observed bus addresses. Follow the [touchscreen record](ULTIMAKER_S5_TOUCHSCREEN.md) before reproducing the setup.
