# 2026 handover

[Lab setup](GETTING_STARTED.md) · [Pin map](COMPONENTS_AND_WIRING.md) · [Slides](slides/README.md) · [Future work](../ROADMAP.md)

We used a real hard drive on presentation day. Sachin also made a [printed drive with M6 inserts](mechanical/README.md#test-drive) for testing. Its larger screw heads made it easier to line up the bit.

The camera usually got us close. The last part of alignment still took an operator. Both Python launchers let you adjust X, Y and Z at two heights. The second move keeps your X and Y corrections but sets a new Z. See [what happens after you enter DONE](SYSTEM_FLOWCHART.md).

## Before powering up

**The Mega can start homing on reset, including when you open a serial connection.** In 2026 we unplugged the gantry supply if the gantry malfunctioned. We didn't verify that this stopped the spindle or isolated the whole machine. Agree on a stop procedure with the lab supervisor before connecting anything.

We left the wires unlabelled. The rails and end stops are visible on the frame. The [poster](poster/README.md) shows the general layout. We fitted the switches where they cleared the moving parts and didn't record precise offsets. Trace the leads against the [pin map](COMPONENTS_AND_WIRING.md#controller-signals) before relying on the home position.

### Load cell and startup

We disconnected the load cell and its wiring. The [Mega sketch](../System%20Integration/main/main.ino) still calls [Loadcell_Init()](../System%20Integration/main/Loadcell.cpp) before reporting the switch states. That function calls `tare()` on the HX711. If startup stalls before the first switch report, check the flashed sketch and whether the amplifier is still connected.

Neither Python launcher reads force. The manual version asks the operator to check seating. The [probe version](PROBE.md) also checks current and speed. The legacy `LOAD` command is still in the sketch. [Loadcell_pi.cpp](../System%20Integration/main/Loadcell_pi.cpp) handles operator questions in the older Arduino removal routine.

## Setting up again

1. Follow the [offline checks](GETTING_STARTED.md). Check which [vision files](VISION.md) are on the Pi. The detector and weights moved in December, after the demo.
2. Check the [holder, brass chuck and springs](mechanical/README.md#brass-chuck-and-springs). Changing the bit length changes the contact height. Check clearance above the clamps and the route to the magnet.
3. Seat the HDD against the L-fixture. The dots on its lid should be at screw-head height. If the fixture or home position has moved, [record the gantry coordinates of the dots again](VISION.md#reference-plane).
4. Check the camera targets against other points on the lid. For the first supervised test, use a single target. Both launchers work through every accepted row and can move without asking you to review the list.

## Screws falling off the bit

Even when we got a screw loose, the magnetic bit couldn't reliably carry it to the drop-off magnet. The head can arrive empty. In that case the screw may still be on the lid or somewhere on the bed.

[The Python routine](../unscrew_v2_helper.py) asks whether the screw is off the bit only after it reaches the magnet. It has no way to tell where the screw came off. Check where the loose screw landed before counting it as collected. We discussed [a stronger pickup magnet and a wide brush](../ROADMAP.md#collecting-loose-screws).

## What to measure next

The [18 November recording](testing/README.md#hdd-trial) shows the tool turning and travelling to the magnet. We didn't keep a per-screw tally for the final demonstration.

For each target, log the camera position and both operator corrections. Record whether the bit seated, whether the screw came out, whether it stayed on the bit and whether it dropped at the magnet. Repeat after homing. That should help separate a shift in the home position from a miss at one particular screw.

The [CAD folder](../Mechanical%20Documentation/README.md#cad-and-cam) has the prototype L, fixture CAM assembly and moving jaw. We still need the matching fixed clamp half and final drawings for the fixture lid and drilled plate.
