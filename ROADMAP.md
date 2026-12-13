# Future work for the 2027 team

[Final 2026 system](README.md) · [Evidence requests](docs/HANDOVER.md) · [Test methods](docs/testing/README.md)

## Suggestions from the 2026 team

The links below lead to the authors’ original wording. The right column summarises their suggestions.

| Source | What to try next |
| --- | --- |
| [Hesandi’s Future Work section](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md#future-work) | Secure the camera so it returns to the same position. Investigate a sharper camera with lower distortion. Use a chessboard to estimate lens distortion and correct the frames before finding dots and screws. Tune the Hough parameters in `refine_screw_center`. |
| [Sachin’s validation checklist](docs/Current_Sensor_Documentation.md#validation-checklist) | Verify direction, clearance and stopping. Compare free spin, aligned contact and misalignment. Check failure handling before a supervised single-screw removal and drop-off. See the [final probe behaviour](docs/PROBE.md) for the implemented commands. |
| [Mechanical team’s fixture report](Mechanical%20Documentation/Fixture%20and%20Plate%20Drilling%20Documentation.pdf) | Accommodate different drive heights, locate the lid more repeatably and use a stiffer material to reduce long-term flex. |
| [Team poster](docs/poster/VIP_Poster_Robo-re-cycle.pdf) | Automate the fine alignment now done by the operator. Consider sensors such as lasers to verify gantry movement. Longer-term goals include lifting the lid and disassembling products beyond HDDs. |

## Suggested order for testing

The Pi already runs vision and sequences the job. The Mega owns motion and sensor timing. The order below is a proposed way to test the system. The next team can choose its own priorities.

| Priority | Question | Evidence to collect |
| --- | --- | --- |
| 1. Startup and stopping | Can the machine start, home and stop predictably with its current wiring? | Trace HX711 startup, end-stop behaviour, timeouts, isolation and what happens when serial replies or encoder counts stop. Test fault handling off-machine first. |
| 2. Separate error sources | Is the miss caused by the camera, the gantry or the rotating tool? | Measure independent points at the screw plane, repeat approaches after homing, then measure runout and bed alignment separately. |
| 2a. Reduce manual alignment | Which operator corrections can the robot reproduce reliably? | Log camera XY, coarse and fine corrections, Z nudges and outcomes per screw. Compare corrections by position and after re-homing. Validate on unseen drives before removing operator checks. |
| 3. Seating | Does the stationary probe distinguish a seated bit from surface contact? | Label aligned, offset, free and stalled trials. Compare false positives and missed engagements at matched speed. |
| 4. Removal | Does commanded rotation match actual turns and thread rise? | Compare witness marks, Z travel, compliance and release on the mock-up, then on real hardware. Record failure stage per screw. |
| 5. Generalisation | Can a second drive be located, clamped and cleared? | Record clamp reach, new dot plane, detection errors and retention by screw material. |

Review the existing evidence before buying linear scales or changing controllers. The [weekly record](docs/HISTORY.md) explains why those options were considered.
