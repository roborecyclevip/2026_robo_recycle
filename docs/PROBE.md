# Stationary probe and final firmware behaviour

[Experiment and logs](testing/README.md) · [Wiring](COMPONENTS_AND_WIRING.md) · [Operator flow](SYSTEM_FLOWCHART.md) · [Sachin’s original 10 December sensor notes](Current_Sensor_Documentation.md)

Sachin investigated whether the spindle draws more current when the bit contacts a screw. Additional load can increase current and reduce RPM. Contact with the casing, runout and a jam can also cause those changes. The final stationary probe reports **possible engagement** and requires the operator to verify seating.

## Measurement chain

The ACS712 5 A module measures one motor lead in series. Its output feeds Mega A9. [Current.cpp](../System%20Integration/main/Current.cpp) calculates signed amperes as `(ADC / 1023 × 5.0 − 2.5) / 0.185`. Direction and sensor orientation affect the sign. The static probe takes the absolute current. The log and descending experiment retain signed values.

The smallest increase quoted in the sensor handover is 104 mA. At 185 mV/A that is 19.24 mV. A nominal 5 V, 10-bit ADC has about 4.88 mV per count, so the signal spans roughly four counts. Noise, PWM, supply variation and offset drift matter. The [oscilloscope slide](testing/README.md#oscilloscope-readings) separately compares the smallest contact peak with the largest free-running peak, giving 96 mA.

### Calibration to record

Measure zero with no motor current and record the mean and spread. Under supervised bench conditions use a current-limited supply, rated load and independent series reference meter to compare measured sensitivity with the nominal values below. Do not put a current path directly across a supply. Record the reference voltage, polarity, temperature, PWM, motor direction and noise. The firmware still uses the fixed constants above.

| Reference current | Expected change at 185 mV/A |
| --- | --- |
| 0 A | 0 mV |
| 0.1 A | 18.5 mV |
| 0.2 A | 37 mV |
| 0.5 A | 92.5 mV |
| 1 A | 185 mV |

These are theoretical calibration points. Compare aligned contact, lateral rubbing and free spin using the same conditions. Preserve original scope screenshots and raw samples alongside each result.

## Final stationary check

[Probe launcher](../unscrew_v2_probe.py) · [Firmware](../System%20Integration/main/ScrewEngagement.cpp) · [Detector](../System%20Integration/main/EngagementDetection.h)

1. After fine alignment the host returns to travel height. `PROBE_BASELINE` resets the previous baseline, runs forward at PWM 180, allows one second for spin-up and collects approximately one second of baseline samples at 20 ms intervals. It brakes before replying.
2. A valid baseline requires at least 40 samples, mean absolute speed ≥20 RPM and speed range ≤10% of its mean. The code tracks current extrema but does not require current stability.
3. On `READY` the host goes to the target height with the drill stopped. `PROBE_SCREW` consumes the baseline. XYZ remains stationary. The probe allows one second for spin-up and up to three seconds of sensing. The count cap is 100,000. The probe brakes before reporting its result.
4. A five-sample moving average must reach baseline current +0.08 A. Speed magnitude must fall at least 2.5% below baseline on two consecutive checks spaced at least 100 ms apart. The last qualifying current rise must be within 200 ms when both conditions hold. The encoder updates RPM every 100 ms, so repeated 20 ms rows can share a speed.
5. Instantaneous magnitude ≥2 A triggers overload in either phase. After probe spin-up a smoothed increase ≥0.5 A also triggers overload. These experimental cutoffs do not establish hardware ratings.
6. Only `POSSIBLE_ENGAGEMENT` followed by operator `YES` reaches removal. A missing or unstable baseline, overload, negative result, timeout or declined confirmation ends the host routine without an automatic retreat. Check actual machine state before recovery.

## Distinguish the three control paths

| Path | Decision |
| --- | --- |
| `unscrew_v2.py` | Manual confirmation with no sensor gate. Current may still appear in rotation diagnostics. |
| `unscrew_v2_probe.py` | Two stationary checks, then explicit confirmation. The helper uses a 10 s result deadline per check. |
| `UNSCREW_ENGAGE` | Standalone descending firmware experiment with an approach 20 mm above the target, a baseline, a 500 ms pause, restart and bounded descent. It can stop early and report the stopped Z. Neither final Python launcher invokes it. |

The original notes describe a prepared integration with other prompts, direction changes and timeout values. Use the [serial reference](SERIAL_PROTOCOL.md) for the final revision. Timing and thresholds are implementation details. Reliable separation of seated and misaligned cases still requires labelled trials.
