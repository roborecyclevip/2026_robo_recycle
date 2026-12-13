# Camera calibration and screw coordinates

[Hesandi’s vision guide](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md) · [Root detector](../find_screws.py) · [Host reader](../unscrew_v2_helper.py) · [Fixture](mechanical/README.md) · [2026 development](HISTORY.md)

At first we measured a fixed number of pixels per millimetre. We could draw a box around the right screw and still miss it with the bit. We now match three points in the image to three positions on the gantry.

## Which files belong together?

Check which version is on the Pi. On 13 December we moved the weights to the root and split calibration into its own module. The Pi update was still pending at the time.

| Checkout | Active weights relative to repository root | Where calibration runs |
| --- | --- | --- |
| [13 December · 0f95b32](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/find_screws.py) | `final_final.pt` | Root detector imports `calibrate` and `pixel_to_mm` from [screw_finding/calibration_transform.py](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/calibration_transform.py). This module owns the constants used during calibration even though the root script also lists them. |
| [Earlier layout · e7fbf3d](https://github.com/roborecyclevip/2026_robo_recycle/blob/e7fbf3d/find_screws.py) | `screw_finding/final_final.pt` | Calibration functions are inside the root detector. |

In either layout the host uses `find_screws.py` at the root. `fake_hdd_model.pt` is the alternative for the mock drive. The script has no automatic workpiece classifier. Inspect the active model before interpreting a run.

## Reference plane

We put purple, blue and orange dots on the raised lid of the L-fixture, close to the height of the screw heads. With the gantry homed, we moved the bit over each dot and recorded the X and Y readings in [`DOTS_MM`](../screw_finding/calibration_transform.py). For example, the blue dot was at X 0.4, Y 8.9 on our gantry. These are the coordinates the machine reported in nominal millimetres.

For each job the camera finds the same three dots. An affine transform maps pixels directly to gantry coordinates. This lets us work in the machine's own scale without assuming that a commanded millimetre is exactly a millimetre on the bed. It can't correct backlash, lens distortion or a difference in height between the dots and the screw heads.

We mounted two LED bars inside the frame. [Term 2 Week 9, slide 7](https://docs.google.com/presentation/d/16FibIyra0AjRFnOSKgl6PECKPnvtcWgyq3no9XMqZy8/edit#slide=id.g3f970f3849b_0_26) links to rechargeable, dimmable strips (B0DDJCS3P5). The team discussed a Logitech C270 USB webcam in June. Check the labels on the camera and lights before ordering replacements.

![Example camera frame with calibration markers](../calibration_dots.jpg)

| Colour | HSV lower → upper (OpenCV) | Accepted pixel x, y (inclusive) | Gantry X, Y (nominal mm) |
| --- | --- | --- | --- |
| Purple | (130, 50, 50) → (160, 255, 255) | 10–100, 150–230 | 0.4, 55.3 |
| Blue | (90, 80, 60) → (128, 255, 255) | 10–100, 10–100 | 0.4, 8.9 |
| Orange | (10, 100, 60) → (25, 255, 255) | 210–280, 10–100 | 67.9, 8.1 |

`calibrate()` attempts ten frames, blurs the image, thresholds HSV, applies a 3 × 3 morphological opening and finds the centroid of the largest external contour for each colour. It discards out-of-window candidates, requires at least one valid observation per colour and takes the median pixel position of each. OpenCV fits a 2 × 3 matrix M from those three pairs. For image centre (u, v), the machine coordinate is `M @ [u, v, 1]`. An exact fit to the three calibration markers is expected. Check other measured landmarks to test accuracy.

## From boxes to the CSV

1. `find_screws()` loads `final_final.pt` from the path for its revision and opens camera 0. The working directory must be the repository root. It calls `photo_capture2()`, not the older fixed-count function.
2. YOLO uses confidence 0.5. The loop accepts boxes without a class filter. For each, `refine_screw_center()` uses a greyscale blurred crop and Hough circles. It keeps the nearest circle unless it lies farther than 35% of the longer box side. An unusable crop or missing circle falls back to the box centre.
3. A higher detection count resets the reference and collected frames. Lower counts are skipped. Equal counts are reordered by trying permutations and minimising total distance to the reference. Any match over 30 pixels rejects that frame. Extra detections can inflate the chosen count and make matching slow.
4. Collection targets 15 accepted frames in at most 50 attempts. Even one accepted frame can produce a result. Zero accepted frames raises an error. The active loop does not enforce the `TOTAL_SCREWS = 5` constant or the six-screw comments.
5. Take the per-screw median centre, transform it to millimetres and overwrite root `coordinates.csv` with header `x_coord,y_coord`. The helper reads the file next to its source, skips the header and drops rows with a negative axis. It does not apply `X_OFFSET` or `Y_OFFSET`. The old fixed origins and ratio also sit outside this path.

![Example detector output with red box centres and blue refined centres](../saved_image.jpg)

Both images above are working snapshots, overwritten during captures. In the earlier `e7fbf3d` calibration image only two markers have green rings. The 13 December update replaced this example. Each colour can be accepted on a different frame, so inspect the per-colour medians in the console as well. The saved detection image is a frame overlay. The CSV reflects aggregation across accepted frames. A high count can include a false positive such as a plate screw, and the host has no upper workspace check here.

## Re-establishing calibration

If you move a dot, change the fixture or shift the home switches, repeat the three gantry readings under supervision. Update `DOTS_MM` in the calibration module for this checkout. Editing the duplicate table in the root detector alone has no effect. If you move only the camera, check the pixel windows first.

With motion isolated, check the drive is seated against the same faces, the pole cannot twist, all three markers are visible and the lid matches the screw plane. Keep the same camera resolution and check that detected centres land within the table windows. Compare several independently measured screw or test points across the plane. Record commanded and observed X/Y and repeat after homing. A uniform shift suggests a datum or tool offset. Errors that vary across the frame warrant checking scale, tilt, height and distortion. Check gantry repeatability separately before modifying the transform.

## Poster results

The [Education Festival poster](poster/VIP_Poster_Robo-re-cycle.pdf) reports that the model correctly identified 92.2% of screws in webcam images. Its confusion matrix has predictions down the rows and ground truth across the columns.

| Predicted class | Labelled screw | Background |
| --- | ---: | ---: |
| Screw | 272 | 20 |
| Background | 3 | — |

The reported figure matches 272 / (272 + 20 + 3) = 92.2% across the populated cells. From the same counts, precision is 272 / 292 = 93.2% and recall is 272 / 275 = 98.9%. The 0.5 confidence setting is the cutoff for accepting a detection. None of these measures tests the pixel-to-millimetre conversion, bit alignment or successful removal. The poster does not identify a held-out set or the exact weights used for this matrix.

## Training history

The team used CVAT to label images for YOLOv8, merged single-class screw annotations, reviewed box placement, added negatives and varied lighting. They used augmentation and weighted box loss more heavily than classification. Missing a bottom-middle screw prompted more in-gantry photos with the clamp prototypes. The October and November photo collections are linked in the [repository map](CODEBASE_GUIDE.md). Their inclusion in a particular training run remains unverified.

The [13 December training script](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/train_model.py) specifies 100 epochs, 640 px images, horizontal flip probability 0.5, no vertical flip, scale 0.5, rotation 10°, translation 0.1, shear 2°, HSV changes of 0.01/0.1/0.4 and mosaic probability 1.0. Box loss weight is 10 and classification weight 0.3. Confirm the run that produced the deployed weights.

The script expects `final_final_copy.pt` and a relative `config.yaml`. The [shared configuration](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/screw_finding/config.yaml) has a machine-specific dataset path and points training, validation and test entries at the same image folder. The seed weights and independent labelled splits are missing from the reviewed tree. Do not infer performance on unseen drives from these settings. Training is separate from runtime inference.

## Future work

[Hesandi’s recommendations](https://github.com/roborecyclevip/2026_robo_recycle/blob/0f95b3200e0fca732dd8a1f8d60c42bf00aa2165/docs/vision_system_documentation.md#future-work) cover chessboard calibration, a sharper low-distortion camera, a repeatable camera mount and Hough-circle tuning. The final runtime uses the three-marker transform. Compare changes at the centre and edges of the image using the same independently measured points. Keep the model hash, annotation format, split, lighting, camera configuration and performance on each real or mock drive with any replacement model.
