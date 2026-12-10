# Current sensing and screw engagement

*2026 technical handover • Prepared for the 2027 VIP team*

## 1. Purpose and project status

The current sensing subsystem aims to detect contact between the rotating drill bit and a screw head during automated HDD disassembly. A DC motor generally draws more current when mechanical resistance increases. Monitoring this change may provide feedback for stopping Z-axis descent and initiating engagement verification. Contact is not the same as successful engagement: a bit rubbing against the HDD casing can also increase motor current. Current sensing must therefore be combined with mechanical alignment and appropriate verification.

| Established during 2026 | Requires confirmation or further work |
| --- | --- |
| Contact-related current increases observed using an oscilloscope and current probe. | Reliable ACS712 detection under actual motor operating conditions. |
| Smallest reported increase: 0.104 A (104 mA). | Final calibration, filtering and detection thresholds. |
| ACS712 5A selected for investigation. | Latest code branch and integration status in unscrew_v2. |
| Excessive spindle runout identified as a limitation. | Repeatable engagement and removal of actual HDD screws. |

## 2. Hardware

| Component | Specification |
| --- | --- |
| Current sensor | ACS712 5A Hall-effect module |
| Controller | Arduino Mega 2560 |
| Motor driver | DFRobot DRI0041, 2 × 7 A |
| Spindle motor | DFRobot FIT0185, 12 V geared DC motor with encoder (2025 configuration) |
| Host | Raspberry Pi, USB serial connection |
| Test equipment | Oscilloscope, current probe, multimeter, current-limited bench supply and suitable load |

Confirm the installed motor, driver and sensor ratings before testing. The historical hardware configuration may have changed.

## 3. Experimental investigation

The initial investigation used an oscilloscope and current probe to establish whether drill-to-screw contact produced a measurable current change, independently of the ACS712 and Arduino ADC.

| Operating condition | Observed or expected behaviour |
| --- | --- |
| Motor off | Approximately zero motor current. |
| Motor startup | Large temporary inrush transient. |
| Free spinning | Baseline current with electrical noise. |
| Screw contact | Observable increase; smallest reported increase was 104 mA. |
| Excessive resistance | Potentially larger current increase; not proof of correct engagement. |

The experiment supports current sensing as a candidate for contact detection. It does not establish reliable detection by the ACS712 itself. Original oscilloscope screenshots and numerical trial data should be added to the handover repository.

## 4. Theoretical sensor feasibility

| ACS712 5A parameter | Nominal specification |
| --- | --- |
| Measurement range | −5 to +5 A |
| Supply voltage | 5V |
| Sensitivity | 185 mV/A |
| Zero-current output | Approximately 2.5 V |
| Output | Bidirectional analogue voltage |

Expected voltage change for the smallest observed current increase: ΔV = 0.104 A × 185 mV/A = 19.24 mV Arduino Mega 10-bit ADC resolution (assuming a 5 V reference): 5 V / 1024 ≈ 4.88 mV per count. Expected ADC change = 19.24 / 4.88 ≈ 3.94 counts. Nominal current resolution is approximately 26.4 mA per count. A four-count change is theoretically resolvable but leaves little margin for electrical noise, PWM switching, offset drift and supply variation. Validate detection experimentally before selecting a threshold.

## 5. Wiring and integration

Connect the ACS712 in series with one motor lead, not across the motor driver outputs. Disconnect power before modifying wiring.

| From | To |
| --- | --- |
| Motor driver output 1 | ACS712 IP+ |
| ACS712 IP− | Motor terminal 1 |
| Motor terminal 2 | Motor driver output 2 |
| ACS712 VCC | Arduino 5 V |
| ACS712 GND | Arduino GND |
| ACS712 OUT | Available Arduino analogue input (verify assignment) |

Motor current may reverse when the H-bridge reverses direction. A negative reading is not necessarily an error. Use calibrated current magnitude for load detection, with a baseline appropriate to each direction and PWM setting. The Raspberry Pi has no built-in analogue input. Do not connect the 5 V sensor output directly to a Pi GPIO. Use the Arduino or a suitable external ADC with compatible voltage levels.

## 6. Sensor calibration

### 6.1 Zero-current calibration

Power the sensor with no current through IP+/IP−. Allow it to settle, record multiple ADC samples and calculate the mean zero-current offset. Do not assume the actual offset is exactly 2.5 V.

### 6.2 Known-current calibration

Use a current-limited bench supply, a suitably rated resistive load and a reference multimeter in series with the sensor. Verify actual current independently. Never connect the sensor directly across the supply without a load.

| Proposed reference current | Nominal output change |
| --- | --- |
| 0A | 0 mV |
| 0.1 A | 18.5 mV |
| 0.2 A | 37 mV |
| 0.5 A | 92.5 mV |
| 1.0 A | 185 mV |

Current (A) = (Measured voltage − calibrated zero-current voltage) / sensitivity (V/A). Use experimentally measured sensitivity where available. Record noise, accuracy and repeatability, including whether a 104 mA step is distinguishable. These calibration points are proposed, not historical results.

## 7. Signal processing and contact detection

### Startup rejection

Disable contact detection until the startup transient settles. Determine the settling time experimentally.

### Dynamic baseline

Measure free-spinning current before descent. Calculate the increase relative to the baseline at the same PWM and direction.

### Filtering - DONE   ✅

Investigate a moving average or PWM-aware sampling. Excessive averaging may suppress short contact events or delay detection.

### Persistence

Require the increase to exceed a threshold for consecutive samples or a minimum duration. Tune against measured contact duration.

### Threshold selection

Compare free-spinning noise against genuine contact events. The 104 mA observation is a reference, not a validated threshold.

## 8. Proposed unscrew_v2 integration

- Move to the target XY position at a verified safe Z height.
- Start the motor, allow startup to settle and measure the free-spinning baseline.
- Lower Z in small increments while continuously monitoring current.
- Stop descent when a sustained increase indicates potential contact.
- Verify correct engagement before attempting screw removal.
- Retract and retry within a limited number of attempts, or report failure.
The supplied historical Motor_RotateDegrees() implementation blocks until rotation completes or a timeout occurs. Sampling only after it returns may miss contact events. Investigate sampling within the loop or a non-blocking controller. Confirm the latest implementation before modifying it. Safety: implement independent Z travel limits, motor current limits, timeouts, limited retries and an accessible stop mechanism. Verify safe retraction. Current sensing alone must not be relied upon to prevent a collision.

## 9. Mechanical limitations

Excessive spindle/chuck runout can cause the bit to miss small HDD screws even when the gantry is at the correct XY coordinates. Current sensing cannot correct this alignment error and may falsely detect contact with the surrounding casing. Replacing the chuck with a direct bit holder was considered. This may change inertia, vibration, startup current, free-spinning current and contact transients. Repeat baseline and contact tests after any mechanical modification. A simplified workpiece with larger screws was proposed as a contingency for testing. It can isolate sensing and control problems from small-screw alignment difficulties, but success on this fixture does not establish reliable HDD disassembly.

## 10. Troubleshooting

| Symptom | Recommended action |
| --- | --- |
| Non-zero current with motor off | Recalibrate offset and inspect noise. |
| Negative current | Check direction and wiring; use calibrated magnitude as appropriate. |
| False contact at startup | Reject startup transient. |
| Contact spike missed | Compare with current probe; inspect sampling, ADC resolution and filtering. |
| Random contact detections | Measure baseline noise and tune threshold. |
| Bit misses screw | Check XY coordinates and spindle runout. |
| Contact detected but no removal | Verify bit seating and implement retry logic. |
| Changed behaviour after chuck replacement | Repeat calibration of operating baseline and thresholds. |
| Sensor saturates | Stop and check current range, motor stall current and module ratings. |

# Software

## 2. Software responsibilities

| File | Responsibility |
| --- | --- |
| unscrew_v2.py | Homing, camera scan, manual alignment, engagement request, unscrewing and drop-off. |
| unscrew_v2_helper.py | Serial communication, alignment controls, coordinate loading and engagement result parsing. |
| main.ino | Receives UNSCREW_ENGAGE and dispatches the Arduino routine. |
| ScrewEngagement.cpp / .h | Baseline, drill direction, Z descent, stopping and result reporting. |
| EngagementDetection.h | Current smoothing, baseline validation and engagement thresholds. |
| Current.cpp / .h; Encoder | Current and RPM measurements. |

## 3. Motor direction correction — required before testing

The prepared Python integration uses ENGAGEMENT_SPEED = -180, which calls Motor_Backward(180). The existing removal routine uses a positive DRILL angle, which calls Motor_Forward. These commands therefore request opposite directions.

```python
ENGAGEMENT_SPEED = 180 # proposed correction
```

Apply the positive sign only after confirming Motor_Forward physically loosens the screw. Verify free-spinning direction with the tool clear of the workpiece. The correction has not been verified as committed to the live main branch.

## 4. Complete operating workflow

| Stage | Operation |
| --- | --- |
| 1. Home and scan | Home axes; move to camera scanning Z = 200 mm and obtain screw coordinates. |
| 2. Coarse alignment | Move via SAFE_Z = 190 mm to Z = 200 mm; operator adjusts XY. |
| 3. Fine alignment | Move to Z = 205 mm; operator refines XY. Corrected coordinates are retained. |
| 4. Baseline approach | Raise to Z = 187 mm (207 − 20); retain corrected XY. |
| 5. Baseline | Spin for 1 s to settle; sample for 1 s. Brake and validate baseline. |
| 6. Restart | Pause 0.5 s; restart and ignore startup readings for 1 s. |
| 7. Search | Descend towards Z = 207 mm while sampling current and RPM. Stop on detection. If target reached without detection, monitor for up to 3 more seconds. |
| 8. Confirm | Return detected Z and ask operator to verify seating. Failure or abort stops the sequence. |
| 9. Unscrew | Three calibrated turns at PWM 20, 50, 50; raise 0.5 mm after each. |
| 10. Drop-off | Brake; complete total 5 mm climb, lift to safe Z, visit magnet, confirm release, lift and repeat. |

### Z-axis convention

Increasing Z lowers the tool. Decreasing Z raises it. The approach height is calculated from the maximum search Z minus the 20 mm clearance. These coordinates are configuration values, not independently validated physical travel limits.

## 5. Engagement algorithm and serial protocol

| Parameter | Configured value |
| --- | --- |
| Current sampling interval | 20 ms |
| Current moving average | 5 samples |
| Current rise threshold | 0.08 A above baseline |
| RPM drop threshold | 2.5% below baseline magnitude |
| RPM confirmation | Two low-RPM checks, nominally at least 100 ms apart |
| Coincidence window | Current rise within 200 ms of detection |
| Baseline validity | At least 40 samples; mean \|RPM\| ≥ 20; RPM range ≤ 10% of mean |
| Descent timeout / finishing window | 10 s / 3 s (configured Python request) |

### Serial request

```text
UNSCREW_ENGAGE 120.400 149.900 207.000 180 3000
```

Example only: X, Y, maximum Z, signed PWM, finishing duration in milliseconds. Positive PWM assumes the direction correction has been physically verified.

### Serial responses

| Response | Python action |
| --- | --- |
| `ENGAGEMENT_Z:206.500`<br>`ENGAGEMENT_RESULT:DETECTED` | Use reported Z and request manual seating confirmation. |
| ENGAGEMENT_RESULT:NOT_DETECTED | Cancel sequence; no automatic retry or retraction. |
| ENGAGEMENT_RESULT:ABORTED | Cancel sequence; operator recovery required. |
| Timeout / malformed result | Raise exception; machine state may be unknown. |

Telemetry fields: time_ms, phase, z_mm, rpm, current_A, current_avg_A, engaged. The sensing stage spins continuously, not for a fixed number of turns. Some screw rotation may occur before detection.

## 6. Operator instructions and terminal prompts

### Preparation and launch

```text
git status
```

```text
git switch main
```

```text
git pull --ff-only origin main
```

```text
python3 -m py_compile unscrew_v2.py unscrew_v2_helper.py
```

Preserve any local changes before switching branches. Confirm matching Arduino firmware is flashed, correct direction, clear travel path and functioning physical emergency stop. Only after supervised validation, launch from the project directory:

```text
python3 unscrew_v2.py
```

| Prompt / input | Action |
| --- | --- |
| Align: F/B/L/R/U/D [mm], Enter repeat, DONE finish: | Appears for coarse and fine alignment. F/B adjust Y; L/R adjust X; U/D adjust Z. Default step 0.1 mm. |
| R 0.5 / L 0.1 | Example right 0.5 mm / left 0.1 mm. |
| DONE or . | Finish alignment. Empty Enter repeats previous movement; if none, finishes. |
| Confirm bit seated: Enter to unscrew, S to stop: | Enter only after verifying seating. Any nonempty response stops the prepared routine. |
| Press Enter when the screw is off the bit: | Confirm release at magnet; program lifts and continues. |

### Example removal heights

For detected Z = 206.5 mm and PRELOAD_MM = 0.0: after turns 1, 2 and 3, Z becomes 206.0, 205.5 and 205.0 mm. Final climb position is 201.5 mm. The helper uses 1600 command units per calibrated physical turn; verify this calibration.

## 7. Testing, limitations and handover

### Validation checklist

- [ ] Verify the actual merged Python and Arduino versions and motor direction with the tool clear.
- [ ] Verify approach clearance, maximum descent, actual stopped Z and physical emergency stop.
- [ ] Test the Arduino engagement command independently with a secured fixture.
- [ ] Record free-spin, aligned contact and misaligned contact telemetry; compare detections.
- [ ] Verify NOT_DETECTED, ABORTED and serial timeout handling without further automatic motion.
- [ ] Perform one supervised removal and drop-off; test multiple screws only after success.
### Known limitations

Motor runout can cause side contact and false detections. Current/RPM thresholds are experimental. Cached RPM readings may not correspond to independent encoder updates. The baseline validity check does not enforce current stability. Automatic preload is disabled in the prepared integration. Alignment permits Z nudges but returns only X/Y. The general serial helper waits indefinitely for completion; the engagement helper has a 45 s watchdog, which is not a physical stop. The uploaded motor rotation implementation also has its timeout check commented out. Initial blocking approach moves may not service BRAKE. On a failed detection, abort or unknown machine state, do not automatically retry or move to another screw. Verify stopping and clearance; use the physical emergency stop as needed and recover under supervision.

### Source and revision notes

Sources: 2026_robo_recycle-main (1).zip, System Integration/main firmware; RoboRecycle_Engagement_Integration.zip, prepared Python files. The GitHub merge was shown in the conversation (0217a3b), but subsequent live changes, direction correction and hardware results have not been independently verified. Settings in this guide may differ from later main-branch revisions.

