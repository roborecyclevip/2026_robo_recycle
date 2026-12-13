# 2026 handover

[Project index](../README.md) · [2026 poster and final changes](poster/README.md) · [Weekly evidence](HISTORY.md) · [Next investigations](../ROADMAP.md)

The key dependency is registration. The L-fixture locates the drive, the toe clamps resist movement, the three dots establish the image-to-machine transform and the homed gantry carries the tool to that location. Moving a switch, camera, lid, bed or spindle can invalidate the relationship even if every component still works independently.

## What the team left

| Subsystem | Evidence from 2026 | Where confidence ends |
| --- | --- | --- |
| Workholding | A manual unscrewing trial held the drive in the prototype. The team finished machining aluminium toe clamps in T3. | The slot permits about 30 mm adjustment. Other drive sizes and final clamp loads need checking. |
| Motion | The Mega homes Z, X, Y and drives three axes. The team corrected swapped end-stop assignments and changed the step calibration. | The [only scan](testing/README.md#july-marking-trial) covered a narrow grid. The team did not repeat it after shortening the screwdriver to reduce tip error from tilt. Final accuracy and repeatability remain unmeasured. |
| Vision | The team observed correct boxes with inaccurate millimetres. Final code uses three coloured reference points, circle refinement and multi-frame medians. | Detection count varies. The final model’s accuracy on other drives and the M6 mock-up is unknown. |
| Tool head | The team printed a tighter carriage and reported about 0.07 mm runout after adjusting a coupling. | Measurement location, final installed parts and compliance travel need recording. |
| Sensing | The [scope photos](testing/README.md#oscilloscope-readings) show a 96 mA gap between the reported free and contact extremes. Firmware checks RPM and current. | Drag or a misaligned tip can look like engagement. No validated success rate. |
| Removal | Python aligns, asks for confirmation, steps the tool upwards and visits the magnet. | A completed loop can include skipped screws. No count of successful, unassisted real-HDD removals was recovered. |
| Display | Pi desktop and touch worked on the S5 display on 3 November. | A fresh boot and a dedicated robot UI are separate issues. |

## Why there are manual movement prompts

The team deliberately split positioning into an automatic move to the vision target and operator microadjustments close to the screw. Both launchers prompt at two heights. The operator can nudge all three axes. Corrected XY carries forward for that screw, while the next stage sets its own Z. The [worked example](SYSTEM_FLOWCHART.md) shows what happens after `DONE`. These prompts are independent of the removed force sensor.

## The load cell was removed from the machine

Keep the legacy implementation visible when tracing startup or building firmware.

- [Loadcell.h](../System%20Integration/main/Loadcell.h) still includes HX711. [Loadcell.cpp](../System%20Integration/main/Loadcell.cpp) initialises it, sets a scale and calls `tare()`. [setup()](../System%20Integration/main/main.ino) calls that before checking end stops. Inspect the installed amplifier and library if startup stops before the initial switch report. The physical state of the HX711 board is unconfirmed.
- `LOAD` still requests an averaged raw reading. It has no role in the final Python engagement decision.
- [Loadcell_pi.cpp](../System%20Integration/main/Loadcell_pi.cpp) implements serial questions for the separate firmware removal flow. Its filename obscures that role. Removing these files would affect compilation and older command paths.
- The manual Python workflow uses an operator decision. The probe workflow uses current, encoder speed and an operator decision. Neither reads force.

## A priority for the next team

The [team’s suggestions for 2027](../ROADMAP.md#suggestions-from-the-2026-team) link to the original vision, sensor, mechanical and poster recommendations.

Continue from the two-stage positioning method. Record how far the operator corrects each vision target at both heights, how often the bit seats and whether the screw is actually removed. Compare runs before and after homing. Use those observations to decide which microadjustments can be automated reliably. Keep operator confirmation available while evaluating the change.

## First lab session

1. Photograph the disconnected machine, board labels, connectors, jumper orientations, bit, fixture and magnet. Compare against the [signal map](COMPONENTS_AND_WIRING.md). Resolve the power isolation and startup questions below with the lab supervisor.
2. Record the flashed sketch and host checkout. The 13 December vision changes were awaiting deployment to the Pi when documented. Check the [model and calibration layout](VISION.md). Follow [setup](GETTING_STARTED.md) through offline checks before enabling motion.
3. Check the [vision overlay](VISION.md) against independently measured landmarks. Record the XY correction needed after a fresh home. Re-establish all heights and the magnet position for the installed tool.
4. Keep the first supervised trial to one controlled target. Both launchers process every accepted coordinate. Use a verified single-target setup and stop if the target list or clearance is uncertain.
5. Log detection, alignment correction, seating, actual removal, retention and release separately. Keep failures and aborted runs.

## Questions for the 2026 team

Tick an item only when the corresponding file or measured answer has been added. These requests are grouped so each subteam can respond once.

### Controls and electrical · before powering or moving

- [ ] Supply labelled photos or a schematic of the actual supply rails, polarity, protection, grounds, isolation and emergency stop. Identify the CNC shield, axis motors, driver orientation and microstep jumpers, driver settings, spindle and H-bridge labels.
- [ ] Confirm whether the HX711 is still connected and how the flashed firmware gets past tare. Supply the final sketch revision, host package versions and a cold-start transcript, including touchscreen startup.
- [ ] Confirm end-stop locations, measured travel limits, bed height, clearance along the whole path, installed bit length, magnet position and retention. Verify the physical rotation corresponding to 1,600 command units and the final half-millimetre change in direction.

### Mechanical · Kat, Mal and the tool-head team

- [ ] Check the [13 December CAD files](../Mechanical%20Documentation/README.md#cad-and-cam) against the installed parts. The jaw, prototype L-fixture and fixture CAM assembly are available. Supply the matching slotted fixed half, lid and drilled plate designs, any missing final machining setups, prototype STLs and as-built fastener and hole dimensions.
- [ ] Identify the fitted carriage and lower motor holder. Supply matching editable CAD for the revised support, chuck/coupler, spring arrangement and mock HDD. Include material, print settings, spring travel and runout measurement method. The older STEP exports are drafts.
- [ ] Check the [revised carriage parts](mechanical/README.md#carriage-spindle-and-compliance) against the installed assembly. Confirm the fit, fastening and behaviour under load before treating this print revision as validated.

### Vision · Mahika and Hesandi

- [ ] Record webcam model, resolution, exposure, lighting, dot placement method, independent check coordinates and final residuals. Supply the CVAT export, seed weights, independent evaluation data and the run that produced `final_final.pt`. Confirm the Pi deployment. The supplied training YAML points all three splits at the same folder.

### Demonstration outcome

- [ ] Confirm which workpieces were demonstrated and what happened on each. Separate the M6 mock drive from a real HDD and identify any skipped screws, manual corrections, successful removals and releases.

The [experimental record](testing/README.md) includes the team’s original slides. A new grid scan or a controlled contact series would be a follow-up experiment for the next team.
