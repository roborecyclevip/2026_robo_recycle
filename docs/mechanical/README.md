# Mechanical design and manufacture

[Hardware inventory](../COMPONENTS_AND_WIRING.md) · [Machining reports](../../Mechanical%20Documentation/README.md) · [Carriage print guide](../../3d%20models/README.md)

Two assemblies are called clamps in this project. The **toe clamps** hold the HDD against a corner on the plate. The **carriage clamp** holds the tool assembly on the S5 bearings. Their parts are unrelated.

| Workpiece viewed from above | Tool over the workpiece |
| --- | --- |
| ![HDD located against the L and held by two clamps](../images/mechanical/clamped.jpg) | ![Tool, bed and clamp arrangement](../images/mechanical/assembly.jpg) |

## Locating the drive

We reused the [2025 team's](https://github.com/roborecyclevip/2025_robo_recycle) metal bed plate and drilled it for the L-fixture and toe clamps. We saw the plate flex under load. Check how it sits on its supports before levelling the drive. The alloy and thickness are unconfirmed.

The plate supports the drive. Two perpendicular faces define the XY datum and resist yaw. The jaws push the drive into the corner and down against the plate, leaving the screw heads visible and accessible. Take the image after clamping. The 3-2-1 locating principle lets the team shorten the locator while keeping the two reference faces.

The early *workpiece research* (internal notes) considered reaction torque, thread friction and axial lifting. Its approximate 11.04 N·m torque and 4.23 N axial force estimates depend on assumed fastener properties. The axial estimate included a safety factor. There is no measured breakaway torque or rated clamp load to support using it as a machine setting. The manual trial established holding qualitatively.

### Fastener assumptions

The research notes considered a #6-32 UNC fastener (nominal diameter 3.505 mm, 32 threads per inch, about 0.794 mm pitch). Confirm the actual lid screw on each drive. T8 describes the tool recess, not the thread. The final Python cycle commands a 0.5 mm rise per requested turn and does not identify the thread automatically. The M6 mock-up is a third consideration. Measure the installed combination before comparing expected and actual lift.

### L-fixture and plate

The [mechanical file index](../../Mechanical%20Documentation/README.md#cad-and-cam) links the SolidWorks prototype and Fusion CAM assembly uploaded on 13 December. Check the assembly against the installed fixture before treating it as a complete record of the machining work.

| First layout | Shortened locator and relief |
| --- | --- |
| ![Original L](../images/mechanical/original.png) | ![Revised L and mounting holes](../images/mechanical/locator.png) |
| ![Original sketch](../images/mechanical/original-dimensions.png) | ![Revised sketch showing R3.50](../images/mechanical/locator-dimensions.png) |

The revised drawing shows an 80 × 60 mm outline with 10 mm legs and a corner relief for the available 6 mm flat end mill. **Check the relief before remaking it.** The report says the radius changed from 6 to 7 mm, while its drawing labels R3.50, equivalent to 7 mm diameter. The drawing and wording disagree.

![Base plate layout with the HDD outline, locator holes and two opposing clamp positions](../images/mechanical/plate-layout.png)

The sketch shows a 146.99 × 101.85 mm drive outline, three Ø4 mm locator holes and two Ø6 mm clamp positions. The layout accounts for obstructions under the bed. Treat this as a design sketch until the plate datum, thickness, threads and as-built positions have been measured.

The team completed CNC training, prepared a Fusion CAM exercise and used the Symbiosis at Kirby Makerspace for the fixture and plate work. A second L located the plate during drilling. Wooden supports at the corners reduced bending. Much of the original fixture CAM was lost according to the [fixture report](../../Mechanical%20Documentation/Fixture%20and%20Plate%20Drilling%20Documentation.pdf).

| Machined locator | Supported drilling setup |
| --- | --- |
| ![Wooden fixture](../images/mechanical/wooden-locator.png) | ![Plate drilling with corner supports](../images/mechanical/drilling.png) |
| ![Drive on the plate](../images/mechanical/drive-on-plate.png) | ![Lid installed on the locator](../images/mechanical/levelled-lid.png) |

The team made a [flat lid](../images/mechanical/lid.png) on the Carvera to bring the reference markers to the HDD height. A different drive thickness may require a new reference height. Check [calibration](../VISION.md) after changing this part. More rigid material, repeatable lid location and adjustable height were suggested for future revisions.

## Toe clamps

A toggle clamp would make drive changes quicker, but its raised handle would consume space in the tool path. The team chose a low-profile toe clamp with a slotted fixed half for adjustment. Tightening draws the jaw along a ramp, generating inward and downward force. Only the jaw touches the drive.

| Double-ramp concept | Slot concept |
| --- | --- |
| ![Initial ramp geometry](../images/mechanical/double-ramp.png) | ![Slotted base concept](../images/mechanical/slot.png) |
| **Revised fixed half** | **Mating jaw** |
| ![Single-ramp fixed side](../images/mechanical/fixed.jpg) | ![Jaw side](../images/mechanical/jaw.jpg) |

Makerspace feedback led to a single ramp for easier machining. The printed prototype used an embedded nut because the small printed thread was unreliable. During T3 W2 the prototype held the HDD while a screw was loosened manually. The camera also picked up plate features, so the team identified a need to cover distracting holes.

| Printed prototype | Carvera manufacturing |
| --- | --- |
| ![Printed part and nut](../images/mechanical/prototype.jpg) | ![Clamp manufacturing](../images/mechanical/machining.jpg) |

T3 W4 records aluminium **stock** of 25 × 25 × 70 mm for the fixed half and 25 × 25 × 40 mm for the jaw. The team revised holes originally sized for printing and reported completion in W10. The [toe-clamp report](../../Mechanical%20Documentation/Toe%20Clamps%20Documenttaion.pdf) gives approximately 30 mm of adjustment. Check reach on a second drive before assuming it fits. The [Fusion jaw file](../../Mechanical%20Documentation/README.md#cad-and-cam) covers the moving half. The mating fixed half remains outstanding.

## Carriage, spindle and compliance

![Carriage assembly for the revision in the print folder](../../3d%20models/assembly_diagram.png)

The [revised print set](../../3d%20models/README.md) pairs the centre body with an upper cap and motor support. The [bearing measurements and videos](carriage/README.md) show why the team separated the two clamping points. The [earlier revision](https://github.com/roborecyclevip/2026_robo_recycle/tree/93040f3c0b7ef2af872225cff0b4ce3e7805cd08/3d%20models) uses motor feet and a separate `lower_cap.stl`. Keep the parts from each revision together.

The revised prototype clamps the measured 17.44 and 13.14 mm sleeves independently, with axes 18 mm apart. Test the bearing and nut coupons before committing to a full assembly. The support bolts to a separate [lower holder](../../3d%20models/lower-holder/top_loading_holder_PRINT_PROTOTYPE.stl). Outer mounting locations on the revised support need transfer from the existing hardware.

| Print file | Bounding box in millimetres, assuming slicer units | Role |
| --- | --- | --- |
| [upper_cap.stl](../../3d%20models/upper_cap.stl) | 48 × 48 × 12.17 | Upper bearing cap |
| [centre_body.stl](../../3d%20models/centre_body.stl) | 48 × 48 × 18 | Shared bearing body |
| [motor_support.stl](../../3d%20models/motor_support.stl) | 105 × 43 × 20 | Lower clamp and revised motor interface |
| [check_upper_bearing.stl](../../3d%20models/check_upper_bearing.stl), [check_lower_bearing.stl](../../3d%20models/check_lower_bearing.stl), [check_nut_fit.stl](../../3d%20models/check_nut_fit.stl) | Fit coupons | Separate sleeve and fastener checks |

The bounding boxes come from the STL meshes. A mesh check cannot establish fit or load capacity. The [October CAD commit](https://github.com/roborecyclevip/2026_robo_recycle/tree/28e84c070dee388643d5920d2016d9e27ba66bf7/3d%20models) preserves draft STEP assemblies, parameters and generators, including `independent_clamp_18mm_v2`. Those drafts predate the revised motor support. They are useful for recovering design intent, not interchangeable print sets.

### Why the head changed

The team shortened the screwdriver to reduce how far the tip moves sideways when the tool tilts. For a distance `L` from the pivot to the tip and a tilt of `θ` from vertical, the lateral offset is `L × sin(θ)`. At the same angle, halving that length halves this component of error. Recheck the contact height and clearances after changing the tool length. The [single grid scan](../testing/README.md#july-marking-trial) predates the change, so its effect on positioning was never measured in a repeat scan.

### Brass chuck and springs

Shayyan made the chuck from brass tube to centre the bit on the motor shaft. One grub screw locks the motor end to the shaft. Three grub screws at the other end hold the ¼-inch hex shank of the T8 bit and allow small centring adjustments. The [assembly photo](../images/mechanical/assembly.jpg) shows the chuck below the white motor holder.

Shayyan recalls more than 1 mm of runout before adjustment and roughly 0.2 mm or less afterwards. [Term 3 Week 9, slide 9](https://docs.google.com/presentation/d/1VGj01ItNqK_igEb8Jckw1ot-pTxT85oIpvhTzfHZGeI/edit#slide=id.h4cd1411577dff552_2_11) reports 0.07 mm on the adjusted prototype. The slides don't specify where along the bit we measured it. Measure the fitted chuck before remaking it. We don't have a dimensioned drawing or a repeatable runout tolerance.

As the screw backs out it pushes up against the bit. We fitted an external compression spring over each of two long motor faceplate screws, one on either side of the chuck. The screws guide the motor vertically and the springs keep pressure on the bit. The [Week 10 sketch](https://docs.google.com/presentation/d/14I_bOw95q-J7ZxAK7SCl2emQmFwAsTAV51O1ay2w6w4/edit#slide=id.h4cd1411577dff552_2_11) shows the proposed travel of at least 1 mm. The photo shows where we fitted the springs. Check the travel, screw thread and length on the machine. The M3 × 15 mm bolts in the print guide are for the bearing clamps.

The grub screws hold the **bit** in the chuck. The magnetic tip still had trouble [holding the loose HDD screw](../HANDOVER.md#screws-falling-off-the-bit) during transfer.

### Test drive

Sachin made a PLA test drive with M6 heat-set brass inserts and round-head Phillips screws. The larger recesses made alignment easier. We used a real HDD for the final presentation. The [18 November trial](../testing/README.md#hdd-trial) was a separate lab test.
