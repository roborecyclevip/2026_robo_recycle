# What the team measured

[Weekly sources](../HISTORY.md) · [Physical scripts](../../Test%20files/Tests/README.md) · [Probe implementation](../PROBE.md)

## HDD trial

[Watch the 18 November trial on a real HDD (MP4, 22 seconds, silent)](media/hdd-trial-2026-11-18.mp4)

Watch the middle screw along the front edge of the drive. The chuck turns, the bit lifts away and the carriage moves right to the magnet. The clip shows the motion clearly. It doesn't show exactly when the screw comes free or where it ends up.

We had trouble [keeping loose screws on the bit](../HANDOVER.md#screws-falling-off-the-bit). For each trial, check the lid and the collection point separately. A screw that came free but stayed on the lid counts as loosened and uncollected.

We also used a real HDD at the final presentation. The [M6 mock drive](../mechanical/README.md#test-drive) was a separate test piece.

## 1. Gantry positioning and repeatability

**Question.** Can the bit arrive close enough to a screw for engagement, and can it return after other moves or a new home? The [test plan](https://drive.google.com/file/d/1B-vbXSYVn7E7ROQ0KoviLqzTFQEaqais/view) proposed a 0.25 mm positioning target, 0.50 mm upper screening limit and 0.15 mm repeatability target. These were project goals. No final pass against them was established.

### July marking trial

**The team made one scan.** The image below is the team’s record of that scan from [T2 W7, slide 9](https://docs.google.com/presentation/d/1zKSgfW3jYN8PjpabyHI00Vzk1LXd2dsqePBgNVySFKE/edit#slide=id.g3f5266806fc_0_20). The team did not repeat the experiment after the mechanical changes.

![Slide showing the four-column dot overlay and mask, the effect of paper curvature and the measured spacing](../images/testing/gantry-scan.png)

The [T2 W7 record](https://docs.google.com/presentation/d/1zKSgfW3jYN8PjpabyHI00Vzk1LXd2dsqePBgNVySFKE/edit) describes marking paper with a pen at 5 mm intervals. Pressure damaged the pen, the paper curved and tape affected the result. The [early script](../../Test%20files/gantry_repeat_test.py) describes a serpentine grid from 0 to 250 mm inclusive, giving 51 × 51 positions if completed. Only a narrow part of a grid was analysed.

| Slide measurement | Vertical neighbours | Horizontal neighbours |
| --- | --- | --- |
| Mean spacing | 39.845 px / 5.061 mm | 40.440 px / 5.137 mm |
| Median spacing | 39.482 px / 5.015 mm | 39.300 px / 4.992 mm |
| Standard deviation of spacing | 11.774 px / 1.495 mm | 12.589 px / 1.599 mm |

The slide reports 206 detected dots across four columns and assumes the entire image represents landscape A3. Paper geometry and detection errors are mixed into those estimates. The median spacing being near 5 mm does not establish accurate absolute positions.

### Supplemental analysis of the same trial

A July file named `gantry_dot_measurements_approx.csv` contains 204 centres in four columns and 51 rows. It compares detected pixels with an ideal image grid and scales residuals approximately. The table below was recalculated from its `total_error_mm_approx` column. The file does not establish the exact machine configuration. It has a different count and image scale from the slide, so keep both analyses separate.

| Image column | Centres | Median radius (mm) | Mean radius (mm) | Maximum radius (mm) |
| --- | --- | --- | --- | --- |
| 1 | 51 | 0.101 | 0.134 | 0.981 |
| 2 | 51 | 0.221 | 0.215 | 0.413 |
| 3 | 51 | 0.162 | 0.178 | 0.578 |
| 4 | 51 | 0.311 | 0.530 | 1.965 |
| **All** | **204** | **0.187** | **0.264** | **1.965** |

The July file used an A3-based scale estimate. The fourth column contributes the largest outliers. A partial dot, fading and page distortion could affect the estimate. The records do not explain the two-dot discrepancy. The figures describe deviations from an image grid. Measuring absolute positioning error would require an independent scale and matching each dot to a commanded machine position.

### What changed afterwards

The firmware truncates each step count to an integer and then stores the requested position. Many small relative displacements can lose fractions of a step. The team investigated that effect and moved from an estimated 1/8 setting to a reported 1/16 in T3. The final [axis constants](../COMPONENTS_AND_WIRING.md) come from travel over 10,000 pulses. That change addresses command quantisation only. It cannot establish performance after backlash, flex, slip, switch variation or camera error.

The team also [shortened the screwdriver](../mechanical/README.md#why-the-head-changed) to reduce the sideways tip error caused by angular deflection. The size of the improvement remains unmeasured. The reported 0.07 mm runout relates to the coupling prototype.

The proposed follow-up included coarse and fine grids, repeated targets, homing between marks and approaches from four directions. The [actual script ranges](../../Test%20files/Tests/README.md) differ from the planned 529 points and 100 random targets. Treat these as plans for a future test.

### Repeating the measurement

1. After reviewing [startup and stopping](../GETTING_STARTED.md) and script compatibility, document the configuration, marking tool, fixture, Z touch point, direction and homing conditions.
2. Fix a flat sheet with independent scale and orientation marks. Preserve the original scan, scale references and an overlay showing any excluded or missing dots.
3. Match each mark to the command log. Compute `dx = measured_x − commanded_x`, `dy = measured_y − commanded_y` and `r = sqrt(dx² + dy²)`. Report signed bias, median, maximum and the number of rejected observations.
4. For repeatability compare repeated arrivals at the **same** target with and without homing. Keep approach direction separate. Test independent points at screw height to connect paper results to tool placement.

## 2. Spindle contact and current

**Question.** Can the controller distinguish free spin from screw contact after startup? In T2 the ACS712 results varied considerably despite changes in sensor placement and range. The team then used a separate scope and current probe to check the physical signal before relying on the Arduino readings.

### Oscilloscope readings

The [poster](../poster/VIP_Poster_Robo-re-cycle.pdf) shows a contact spike in its bottom-right panel. The [T3 W3 comparison, slide 10](https://docs.google.com/presentation/d/1kRJ-xMkcBVT23ltR2WdV44MQxiqsKLpqNDX852jGKO8/edit#slide=id.g642f90ce3b34580_0) places the free-running and contact captures side by side.

![Free-running peaks on the left reach 0.440 A. The smallest screw-contact peak on the right is 0.536 A.](../images/testing/current-peaks.png)

| Record | Observation | Interpretation |
| --- | --- | --- |
| [T3 W2 setup slide](../images/testing/probe-setup.png) | Current probe 100 mV/A, roll mode 500 ms/div, CH1 20 mV/div | Scope arrangement, distinct from the module sensitivity used in firmware. |
| [T3 W3](https://docs.google.com/presentation/d/1kRJ-xMkcBVT23ltR2WdV44MQxiqsKLpqNDX852jGKO8/edit) | Free run around 0.41–0.44 A. Highest free peak 0.440 A, smallest contact peak 0.536 A. | Difference of the reported extremes is 0.096 A. No trial count or distribution was supplied. |
| T3 W5–7 | Improved timed logging, corrected sensor scaling from 100 to 185 mV/A and added a five-reading moving average. A spike became visible. | Supports further testing of a load signal. |
| [December handover](../Current_Sensor_Documentation.md) | Smallest reported increase 0.104 A. | The handover does not give the baseline for this increase. The slide’s 96 mA compares two extremes. Keep both figures with their respective sources. |

### Captures in Git

Values below were recalculated from numeric sample rows, excluding each title, header and summary. These older captures predate the final measurement path.

| Capture | Records | Min / mean / max in A |
| --- | --- | --- |
| [Free spinning](../../Test%20files/free_spinning.csv) | 34,902 samples across 30 runs | −5.254 / 0.658 / 3.690 |
| [With hard drive](../../Test%20files/with_harddrive.csv) | 4,895 samples labelled cycle 1, unscrewing | −0.122 / 0.301 / 0.758 |

These files lack synchronised RPM, elapsed time and labelled contact instants. The negative extreme in the first file warrants checking the sensor range and scale. Comparing their means cannot establish a threshold. The current [HDD capture client](../../Test%20files/drill_with_harddrive_capture.py) describes six reverse/forward cycles, unlike the saved file. It also passes a negative PWM for a reverse command. The final `DRILL` handler clamps that PWM to zero while the encoder loop waits for counts. **Do not replay that client against the final firmware.**

For new trials retain raw scope traces and [LOGDRILL](../SERIAL_PROTOCOL.md) output. Record tool, workpiece, speed, polarity, supply, free-spin baseline, contact event, operator assessment and actual seating. Compare false detections and missed detections for aligned and deliberately offset cases under supervised test conditions. The [stationary detector](../PROBE.md) uses an 80 mA change plus a speed drop. That is an experimental rule, not a measured minimum.

## Other lab observations and software checks

- The clamped prototype held during manual loosening. The final aluminium parts and the mock drive need separate performance records.
- The vision team saw correct boxes with inaccurate converted positions. Check [independent landmarks](../VISION.md) before tuning the detector.
- Prototype runout was reported near 0.07 mm. It is a different measurement from gantry accuracy or screw-removal rate.
- The operator can log the difference between the original camera XY and the final, manually corrected XY for each target. Treat these as corrections under operator judgement, separate from independent measurements of gantry error.
- A working desktop and touch response were recorded separately in the [S5 screen guide](../ULTIMAKER_S5_TOUCHSCREEN.md).

Run the [native simulations](../../tests/engagement/run_tests.py) from the repository root with Python 3, g++ and [MultiStepperLite 1.2.0](https://github.com/gunakkoc/MultiStepperLite/tree/v1.2.0). The default library path is `~/Arduino/libraries/MultiStepperLite/src`. If installed elsewhere set `MULTISTEPPERLITE_SRC` to the directory containing the header and source.

```sh
python3 tests/engagement/run_tests.py
```

The handover check passed detection, flow, and encoder/cooperative-Z simulations. These compile selected modules with stubs. They do not compile the complete AVR sketch or establish physical stopping, calibration or removal performance.

## Record the next trial

| Run and date | Revision and hardware | Workpiece and target | Settings and reference | Observation and operator action | Outcome and raw data |
| --- | --- | --- | --- | --- | --- |
| Assign an ID | Host, firmware, tool and fixture | Real or mock, screw type, XY | Home, Z, speed, lighting, scale | Offset, probe status, seating and retries | Came free? Stayed on bit? Reached collector? Record where it landed, skips or aborts, and file link |
