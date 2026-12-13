# 2026 engineering record

[Final workflow](SYSTEM_FLOWCHART.md) · [Experiments](testing/README.md) · [Open evidence requests](HANDOVER.md)

The 2026 team worked towards removing exposed HDD lid screws using vision-guided positioning. Three decisions connect the weekly records to the final build.

- **Control** · A full move to the Pi was considered. The final split keeps timed motor and sensor operations on the Mega and lets Python orchestrate the sequence, camera and operator interaction.
- **Registration** · A fixed pixel scale depended on an unchanged camera and workpiece. The team stiffened the mount, added light, levelled the marker plane and switched to three-point registration.
- **Engagement** · Force hardware proved unreliable. The team explored motor current and speed, while preserving a manual decision where alignment and contact remain uncertain.

## Source coverage

The 2026 ROBO RECYCLERS folder held 22 weekly presentations and one additional test plan. The separate progress review brings the total to 24 presentation files. The links below use the 2026 folders. Identically named older term decks were excluded. Drive access depends on the project’s sharing settings.

| Additional 2026 record | Use |
| --- | --- |
| [Education Festival poster · 2 November](poster/VIP_Poster_Robo-re-cycle.pdf) | Team overview, annotated robot, system flow, wiring, webcam confusion matrix and current spike. [Compare with the final implementation](poster/README.md). |
| [Meeting minutes and planning notes](https://docs.google.com/document/d/1xMygs5BuH2woQQvqzBPpKHNG7bS-MpzHonuFcLbK5tQ/edit) | Initial scope, subsystem alternatives, term plans and proposed tests. |
| *Workpiece Research* (internal notes) | Fastener assumptions, force analysis, workholding alternatives and manufacturing narrative. |
| [CV Model Process](https://docs.google.com/document/d/1X32gtT6UQYq_DP36-qoqvC3foMV0RIVLwYZy7rOCgAo/edit) | Model development, annotation, single-point conversion, affine calibration and future distortion correction. |
| [S5 accuracy test plan](https://drive.google.com/file/d/1B-vbXSYVn7E7ROQ0KoviLqzTFQEaqais/view) | Proposed tolerances, marking methods, grids and repeatability analysis. |
| [Term 2 progress review](https://drive.google.com/file/d/1c8wX2_itPn9b5X8-GIxAzA_oGXizKCfN/view) | Gantry research, setup automation, troubleshooting and outstanding tests. |

Only T1 weeks 7–10 and T2/T3 weeks 1–5 and 7–10 were located as weekly decks. A gap in this table does not imply no work took place. Plans described in a slide only establish intent. Use the [mechanical guide](mechanical/README.md) for the final reports and [software map](CODEBASE_GUIDE.md) for the final checkout.

## Term 1

| Presentation | What changed or was learned |
| --- | --- |
| [Week 7](https://docs.google.com/presentation/d/1qldCN4UFbO9MH3dm39f1BAE0Twmwg95lsN7a6iDzwjU/edit) | Investigated YOLOv8 and OpenCV to replace hard-coded targets. Considered multiple small load cells for contact sensing. |
| [Week 8](https://docs.google.com/presentation/d/1LeJNply_nz5Era3FRNznqOM5W_0hwqvKs87Z1_FY1NM/edit) | Compared Pi camera and lightweight model options, illumination and host performance. Reviewed the existing shield, pin allocation and constraints on replacing the Mega. |
| [Week 9](https://docs.google.com/presentation/d/1DWD5M2KYeiQ1X9hiDum7DIOyaXbYlaCtR2dqB_hs9Fg/edit) | Explored a second camera to observe screw removal, fastener geometry and reaction torque. Considered controller alternatives and a direct Pi interface. |
| [Week 10](https://docs.google.com/presentation/d/1v7B8rL-WArcsgjGJ5wwuM2tg-r29Fs3GhsgYbezIyiQ/edit) | Compared YOLOv8n and YOLOv8s. Manual disassembly highlighted drive wobble, low loosening effort and unreliable force hardware. These observations shaped workholding and sensing priorities. |

## Term 2

| Presentation | What changed or was learned |
| --- | --- |
| [Week 1](https://docs.google.com/presentation/d/1Lc41yuF5Dpr27k8Qu4-EUaCDCHBKH_0Bov92XwklzUg/edit) | Planned camera selection, training and coordinate mapping alongside a more rigid fixture. Split the integration work into vision, workholding and control tasks. |
| [Week 2](https://docs.google.com/presentation/d/1OxdE5h9p2VPngiEo0yl9AQqndhXpufdq3QTkyFKcZpc/edit) | Merged image annotations and datasets. Proposed a permanent locating corner with adjustable edge clamps. Began Pi setup automation. |
| [Week 3](https://docs.google.com/presentation/d/1H_2ZgInOlw4X3qAufDvoy8j09DdqEz6a962jMPtqTj8/edit) | Reworked clamp adjustability. Investigated augmentation, bounding-box loss and USB versus Pi camera options. Continued debugging installation. |
| [Week 4](https://docs.google.com/presentation/d/1nadu8BNFR_Z1Gldbk--LvtOCKChzAE8LEWZBfQDjHH8/edit) | Wired the current sensor. Small commanded moves looked inconsistent, prompting motion calibration work. Reviewed a more sensitive 5 A sensor. |
| [Week 5](https://docs.google.com/presentation/d/12rFT32B0N58X6GZGtovK0i23MXisZ48qpdMswxzra9I/edit) | Established a video feed, corrected labels and added negative images. Changed to the 5 A sensor. Large moves appeared more consistent than small ones. |
| [Week 7](https://docs.google.com/presentation/d/1zKSgfW3jYN8PjpabyHI00Vzk1LXd2dsqePBgNVySFKE/edit) | Connected webcam inference and explored mounting. A partial 5 mm pen grid exposed problems with paper curvature, tape, tool pressure and integer step truncation. |
| [Week 8](https://docs.google.com/presentation/d/1BIr41xVlQm0yMz-pAMKOF1iZBtOWtEbtQUeHJKs676U/edit) | Used bounding-box centres and an initial 100 mm / 436 px scale. Planned a measured fixture origin and redesigned the accuracy experiment. Investigated distorted current readings. |
| [Week 9](https://docs.google.com/presentation/d/16FibIyra0AjRFnOSKgl6PECKPnvtcWgyq3no9XMqZy8/edit) | Machined the wooden L-fixture and drilled the plate. Continued scale calibration and investigated finer step resolution. |
| [Week 10](https://docs.google.com/presentation/d/1qoqk5K78M0q5MSJo-mXptwimIXNlvGF7rpJyJqz1I-g/edit) | Reviewed finished prototypes, camera training and unreliable current readings. Identified TMC2208 drivers and MOONS’ motors. The full accuracy campaign remained unfinished. |

## Term 3

| Presentation | What changed or was learned |
| --- | --- |
| [Week 1](https://docs.google.com/presentation/d/1C6ESfaAoVYfQ1_3440i1DXwvwEXEVKnmAjg1D7kQB7A/edit) | Reported a change to 1/16 microstepping and corrected swapped end stops. Set priorities for sensor checks, fixed lighting and integration. |
| [Week 2](https://docs.google.com/presentation/d/1-q6N7JLw7tHXeaSQtTjkooQpcjVTF5YUsdglPvBEf_A/edit) | Prototype clamps held during manual loosening. Plate features confused vision. Selected saddle clips for the webcam pole and set up scope/current-probe measurements. |
| [Week 3](https://docs.google.com/presentation/d/1kRJ-xMkcBVT23ltR2WdV44MQxiqsKLpqNDX852jGKO8/edit) | Secured the webcam, identified remaining pole movement and planned recalibration. Reported free-running and screw-contact peaks with 96 mA separation. |
| [Week 4](https://docs.google.com/presentation/d/1iWNgUEp9ShSCFvBYO-SNkjc3LH_pTblRHCkxQl1qE7Y/edit) | Cut aluminium clamp stock. Installed LED lighting, gathered examples of the missed bottom-middle screw and integrated the vision routine on the Pi. The old Z111 observation belongs to this setup. |
| [Week 5](https://docs.google.com/presentation/d/1IZ8pdxcDu3MP1wUoqD6HJmG5RkJTmO7QRh4YYnyqqR4/edit) | Reported five detected screws and a temporary scale near 0.4367 mm/px. Shifted sequencing to Python and tested transfer towards the magnet. Improved current logging and changed sensitivity to 185 mV/A. |
| [Week 7](https://docs.google.com/presentation/d/10UpAn7yX7qxCMG7qmtVbor4SSYSLAU3_cxxScRJrgog/edit) | Began machining aluminium clamps. Restrained rotation of the camera pole. Investigated carriage play and bit straightness. Moving-average filtering exposed a load spike. |
| [Week 8](https://docs.google.com/presentation/d/1q1nUSS1c5GyhoptotADlvaRfE6HNOskqewQ7rI6cerk/edit) | Continued clamp production and prepared the poster. Built a brass coupling prototype and investigated alignment. Reused the S5 display with the Pi. |
| [Week 9](https://docs.google.com/presentation/d/1VGj01ItNqK_igEb8Jckw1ot-pTxT85oIpvhTzfHZGeI/edit) | End-to-end work showed plausible boxes but inaccurate millimetres. Considered affine mapping, camera distortion and tilt. Reported improved prototype runout and proposed compliance. |
| [Week 10](https://docs.google.com/presentation/d/14I_bOw95q-J7ZxAK7SCl2emQmFwAsTAV51O1ay2w6w4/edit) | Reported completed toe clamps and a three-colour reference system. Identified the need for a common dot and screw plane. Proposed spring travel and built an M6 mock HDD. |

## After the last weekly deck

| Date | Repository evidence |
| --- | --- |
| 23 November | [Separate entry points](https://github.com/roborecyclevip/2026_robo_recycle/commit/f8eec8f91bf7097e7175d5e4ae255b681799096c) share the same removal loop for manual and stationary probe workflows. |
| 24 November | [Final control change](https://github.com/roborecyclevip/2026_robo_recycle/commit/69f375206394ad28032dd95644a322bd4d787324) stabilised the high-speed probe timing. This supersedes the earlier low-speed proposal. |
| 10 December | [Mechanical reports](../Mechanical%20Documentation/README.md) and [current-sensor handover](https://github.com/roborecyclevip/2026_robo_recycle/blob/e7fbf3d/docs/Current_Sensor_Documentation.md) were added. The latter also describes a prepared software revision. The final implementation takes precedence where behaviour differs. |

On 13 December the team added [the original vision guide](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md), separated calibration and training code and moved the active model to the root. See [both layouts](VISION.md). This change did not alter the motion and operator sequence.

The team also uploaded the [L-fixture prototype, CAM assembly and toe-clamp jaw](../Mechanical%20Documentation/README.md#cad-and-cam) on 13 December. See [future work for 2027](../ROADMAP.md) for the team’s recommendations.

The [October overview](archive/2026-10/README.md) preserves earlier documentation and artwork. Its heights, prompt sequence and assumptions about future work are historical. The [earlier roadmap](https://github.com/roborecyclevip/2026_robo_recycle/blob/e7fbf3d/ROADMAP.md) records controller migration ideas that were only partly adopted.
