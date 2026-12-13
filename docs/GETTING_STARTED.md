# Getting started in the lab

[Handover](HANDOVER.md) · [Pin map](COMPONENTS_AND_WIRING.md) · [Workflow](SYSTEM_FLOWCHART.md)

## Before connecting hardware

**A reset can move the machine.** Opening a serial connection or completing an upload can reset the Mega. Its startup sequence attempts to home if all three switches read HIGH. The operator does not get a confirmation prompt first. Use the lab’s supervised isolation procedure and verify how to cut motor power independently before connecting or resetting. Keep the travel path clear of hands, tools, loose leads, clothing and workpieces.

We unplugged the gantry supply during gantry faults in 2026. Check [power isolation and the unlabelled wiring](COMPONENTS_AND_WIRING.md) with the lab supervisor. A terminal interrupt, USB disconnect or `BRAKE` command cannot be relied on to stop all motion.

## 1. Prepare the host offline

Use the repository root as the working directory. The 2026 screen setup used a Raspberry Pi 4 with 64-bit Bookworm. A Linux desktop can also host the scripts with the corresponding devices. Allow storage for Ultralytics and its dependencies. Use a graphical session because the vision code opens OpenCV windows.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install pyserial numpy opencv-python ultralytics
python -c "import cv2, csv, numpy, readline, serial, ultralytics; print(cv2.__version__)"
git rev-parse --short HEAD
if grep -q 'from screw_finding.calibration_transform import' find_screws.py
then
    test -s final_final.pt && test -s screw_finding/calibration_transform.py && echo "Split vision files present"
else
    test -s screw_finding/final_final.pt && echo "Earlier vision files present"
fi
```

If neither vision check prints a confirmation, inspect the [two matching file layouts](VISION.md) before continuing. The 13 December vision guide reported a pending Pi update. Check the Pi working tree and preserve local settings before syncing a complete revision.

The imports check dependencies without opening the robot. Avoid importing `unscrew.py` as a test. It opens serial at module level. No locked Python environment was supplied. Record a working package list with `python -m pip freeze` when commissioning.

## 2. Prepare the firmware

Open [main.ino](../System%20Integration/main/main.ino) in Arduino IDE with the other sketch files in place. Select Arduino Mega 2560 (ATmega2560). The setup script targets AVR core 1.8.8, HX711 Arduino Library 0.7.5, Stepper and MultiStepperLite 1.2.0. The [load cell and its wiring are disconnected](HANDOVER.md#load-cell-and-startup), but the sketch still needs the HX711 library and calls tare on startup. To build without uploading, use Verify in the IDE or a host-compatible Arduino CLI with these libraries installed.

```sh
arduino-cli compile --fqbn arduino:avr:mega "System Integration/main"
```

[bin/setup.sh](../bin/setup.sh) records the team’s automation. Review before using it. It attempts an upload, can uninstall a conflicting HX711 library, contains a bare English line beginning `Check if we have` that the shell treats as a command, and requests headless OpenCV. A successful import alone does not establish GUI support. The bundled CLI is ARM64. The script’s `ARDUINO_PORT` override applies to uploading only.

## 3. Check the camera separately

With the motion controller disconnected, inspect the fixture and dot layout against [vision calibration](VISION.md). Back up any previous captures you need. From the project root, `python3 find_screws.py` runs camera inference without sending gantry commands. It can replace `calibration_dots.jpg`, `saved_image.jpg` and `coordinates.csv`. Check the saved overlay, row count, landmarks and measured coordinates. A successful camera run does not check travel or seating.

## 4. Commission under supervision

1. Confirm the supervisor has verified the wiring, independent power isolation and clear travel. Identify the firmware on the board. If replacement is required, select the correct port and use Upload only under the same reset precautions.
2. Use one serial client at 115200 baud with newline termination. Watch the entire startup transcript. A missing initial switch report may mean startup is still in HX711 tare. Any unexpected switch state, timeout or unverified axis position requires inspection before proceeding.
3. Compare `HELP` with the [command reference](SERIAL_PROTOCOL.md). With the machine stationary, read `READ_ENDSTOP`, `POS`, `RPM` and `READCURRENT`. Confirm switch identity and polarity with the lab’s test procedure. Do not use `LOAD` to establish seating.
4. Re-establish clearance, axis directions, travel scale, tip position, fixture plane and drop-off with the installed hardware. Verify the host’s actual device path is `/dev/ttyACM0`. Close the serial monitor before starting Python.
5. Only after these checks, use the [manual workflow](SYSTEM_FLOWCHART.md) first. Both launchers send `HOME` themselves and refresh coordinates. There is no dry-run flag or pre-travel approval of the newly generated list.

## Troubleshooting

| Symptom | What to establish before retrying |
| --- | --- |
| No serial output or wrong port | Compare the detected USB device with the hard-coded path. Check permissions, competing monitors, baud rate, firmware revision and the legacy tare call. |
| Startup blocked or homing timeout | Inspect the switch wiring against X9, Y10, Z11. A later `Homed.` can follow an error. Treat the position as unknown. |
| Camera cannot open or no display | Check camera index 0, competing apps, desktop session and GUI-enabled OpenCV. |
| Dots rejected | Compare the marker colours and pixel windows to the current view. Check the lid height and lighting before changing calibration. |
| Correct boxes but misplaced tool | Separate image mapping from home drift and tool runout. Check independent points on the screw plane. Never add the unused offsets a second time. |
| Program waits indefinitely | Inspect the last serial command and exact reply. Ordinary commands have no overall deadline. Use the lab stop procedure if motion is uncertain. |
| Probe rejects a screw | Record the status and inspect seating, baseline and clearance. The script raises an exception without an automatic retreat. |
| Empty bit at the magnet | Check the lid, bed and collector. [Screws can fall off in transit](HANDOVER.md#screws-falling-off-the-bit). |
| Touch input fails | Follow the [display guide](ULTIMAKER_S5_TOUCHSCREEN.md) for HDMI DDC, device binding and startup service checks. |
