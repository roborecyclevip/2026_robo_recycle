# Mega serial reference

[Parser and setup](../System%20Integration/main/main.ino) · [Host helper](../unscrew_v2_helper.py) · [Startup precautions](GETTING_STARTED.md)

USB serial at **115200 baud**. Send a single space between fields, one command per line and wait for its result. The firmware uppercases input, trims the ends, accepts CR or LF, buffers up to 60 characters and echoes the command with `> `. There is no command queue or transaction identifier. Extra spaces in `GOTO` can change its field parsing. Diagnostic lines can appear between command and completion.

## Commands used by the final launchers

| Request | Reply consumed by Python | Meaning |
| --- | --- | --- |
| `HOME` | `Homed.` | Calls Z, X then Y. Check the preceding diagnostics for failures. |
| `GOTO X Y Z` | `Move complete.` | Absolute millimetres. The host sends three decimal places. No general soft limits in this handler. |
| `DRILL angle [speed]` | `Done.` | Signed command angle and PWM magnitude, default 180, clamped 0–255. Encoder target is based on absolute counts. |
| `BRAKE` | `Drill stopped.` | Brakes the spindle when processed. No general XYZ stop. |
| `PROBE_BASELINE` | `PROBE_BASELINE:` plus status | `READY`, `UNSTABLE` or `OVERLOAD`. |
| `PROBE_SCREW` | `PROBE_RESULT:` plus status | Consumes baseline. Returns `POSSIBLE_ENGAGEMENT`, `NOT_DETECTED`, `NO_BASELINE` or `OVERLOAD`. |

Ordinary commands wait for exact lines. A one-second read timeout merely returns to the loop. An error or missing completion can leave it waiting indefinitely. Probe requests use a ten-second host deadline and recognise error prefixes. That deadline does not stop hardware.

## Other commands

| Request | Purpose or limitation |
| --- | --- |
| `HELP` · `READ_ENDSTOP` | Print help or current switch states. Reading switches does not home. |
| `POS` · `RPM` | Spindle encoder count and cached speed. POS is unrelated to XYZ. |
| `READCURRENT` · `LOAD` | Signed current in amperes or legacy HX711 raw average. |
| `PULSE axis direction count` | Direct step diagnostics for scale measurements. This moves hardware. |
| `LOGDRILL ms speed [dt]` | Timed rotation and CSV logging, default interval 50 ms, minimum 20 ms. Columns are `time_ms,rpm,current_A,encoder_count,current_avg_A`. Ends with `LOGDRILL complete.`. |
| `UNSCREW X Y` | Older firmware-controlled manual flow with Z80 travel, its own alignment and approach prompts and a separate drop-off route. |
| `UNSCREWCHAIN n X1 Y1 …` | Repeats the older flow. A failure can be followed by another point. The input length limit still applies. |
| `UNSCREW_ENGAGE X Y Z [signed_speed] [finish_ms]` | Separate descending experiment. Approaches 20 mm above target, samples free spin, brakes, restarts, descends and checks load. Reports `ENGAGEMENT_RESULT:` with `DETECTED`, `NOT_DETECTED` or `ABORTED`. Detection also reports `ENGAGEMENT_Z:`. No automatic removal. |

## Why a reply can be misleading

- Startup checks for released switches before its own home. A later explicit `HOME` calls the homing routine directly. An already LOW switch returns early. After a 20 s axis timeout the caller can continue to other axes and print completion. Verify each axis independently.
- [Stepper motion](../System%20Integration/main/STEPPERmotor.cpp) truncates each requested displacement to whole steps, runs the axes and records the requested coordinates. Missed steps and fractional losses are invisible to this stored position.
- [Motor rotation](../System%20Integration/main/DCmotor.cpp) has its timeout check commented out. Serial processing can be blocked during motion. Only some phases of the descending experiment explicitly service a brake request. The stationary probes do not run that local brake reader.
