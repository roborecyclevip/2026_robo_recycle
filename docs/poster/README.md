# R² · Robo-Re-Cycle — Automated Screw Removal

[Open the A0 poster (PDF, 3.9 MiB)](VIP_Poster_Robo-re-cycle.pdf) · [Final workflow](../SYSTEM_FLOWCHART.md) · [2026 handover](../HANDOVER.md)

**UNSW VIP · Education Festival · 2 November 2026**

Hesandi Kariyawasam, Katherine Ong, Mahika Mitra, Malisha Octian, Sachin Mohanbabu and Shayyan Ali

[![Team poster with the system flowchart above the annotated gantry, clamp designs on the left, and vision results, electronics and an oscilloscope capture on the right](preview.png)](VIP_Poster_Robo-re-cycle.pdf)

## Reading the poster alongside the final build

The later assembly used a [brass chuck and two external springs](../mechanical/README.md#brass-chuck-and-springs). You can see them moving in the [18 November test](../testing/README.md#hdd-trial).

| Find on the poster | Follow through to the handover |
| --- | --- |
| Centre · System flowchart | The flowchart names `unscrew_v2.py`. The final [manual and probe workflows](../SYSTEM_FLOWCHART.md) both move automatically to the camera target, then allow the operator to correct X, Y and Z at two heights. Automating those corrections remains open. |
| Lower left and centre · Clamping system and annotated structural design | The L-fixture locates the drive and two aluminium toe clamps hold it in place. See [drawings, manufacturing notes and the revised tool head](../mechanical/README.md). |
| Upper right · Computer vision system | The poster reports 92.2% on webcam images. The [vision notes](../VISION.md#poster-results) explain the counts and why a correct detection can still miss the screw. The flowchart aims for at least five screws. The final detector uses the highest count seen during capture. |
| Lower right · Hardware integration | The Pi runs vision and coordinates the job. The Mega handles the gantry, spindle and sensors. Use the [pin map](../COMPONENTS_AND_WIRING.md) to trace signals. The poster drawings show only part of the wiring. |
| Bottom right · Current detection | The scope photo shows a spike when the screwdriver contacts a screw. Compare [free spin and contact side by side](../testing/README.md#oscilloscope-readings) and follow the [firmware decision](../PROBE.md). The operator still checks seating. |

The poster proposes lifting the cover, adapting the robot to other products and checking gantry travel with sensors such as lasers. The [roadmap](../../ROADMAP.md) starts with measuring what happens between the initial camera target and successful removal.
