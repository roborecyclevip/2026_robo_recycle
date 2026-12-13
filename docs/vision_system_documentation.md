# Screw Detection Vision System

## General notes for this documentation:
Gantry coordinates refers to the millimetric coordinates that is used by the actual system.
CV coordinates refers to the pixel coordinates given by the openCV system after detecting a screw.

Finally, the commented code and file changes have not been pushed onto the Raspberry Pi yet, so please run git-pull on that system in order to get these changes reflected there. The underlying code remains the same. 


## Training

We needed to create a dataset, and CVAT is a great tool for this as it records all the coordinates for us: all we need to do is draw the bounding boxes. After completing the bounding boxes, we exported the file containing all the annotations and trained our model using them. We used OpenCV to take photos and videos from our webcam and included these in our training datasets. We augmented the photos by changing factors such as lighting, position and flipping the frame, to increase the size of our training sets. After training was completed, we tested on our physical hard disk drives, which then led to further retraining and calibration.

To supplement the annotations, we used two methods to increase the robustness of our model. First, we used data augmentation with parameters such as scale, rotation and colour shading to increase both the size of our dataset and the variation within it. Second, we increased the weighting of the `box` loss and decreased the `cls` (class) loss when training. As we only had one class (screw), classification mattered much less, so we could put more weight on the accuracy of the bounding box.

Resources and guides we followed for training:
https://medium.com/@ahsaanraazaa/yolov8-and-opencv-quick-start-guide-c5603111ed56
https://github.com/ultralytics/ultralytics/issues/13419
https://medium.com/@yudarw/getting-started-with-yolov8-f7f415703293
https://medium.com/data-science/the-comprehensive-guide-to-training-and-running-yolov8-models-on-custom-datasets-22946da259c3
https://medium.com/@chinmayiadsul/my-yolo-models-talking-here-s-what-it-s-really-saying-85298b256e34


## Initial Method for Detection

Our first approach relied on a single home point, a black dot on the L-fixture. We hardcoded both its gantry coordinates (millimetres) and its CV coordinates (pixels), along with a fixed conversion ratio between pixels and millimetres. When the YOLOv8 model detected a screw, we measured its pixel distance from the home point, converted that distance to millimetres and added it to the home point's gantry position.

This was problematic because it depended on several hardcoded values that could easily become invalid if the system was moved. It assumed the camera stayed in exactly the same position, height and orientation, so even a small bump could throw off every screw coordinate. A single reference point and fixed ratio also gave no way of detecting or correcting camera rotation, and recalibrating meant measuring the values again and editing the code.

## Final Method for Detection

We replaced the single home point with three calibration dots placed around the hard drive at known gantry positions. Each dot was given a distinct colour so the CV system could tell them apart using HSV colour detection and find the pixel coordinates of each one.

Matching each dot's pixel coordinates to its known gantry coordinates lets us calculate an affine transform, a mapping between the two coordinate systems. Applying it to the centre of each detected screw gives that screw's position in gantry coordinates. The transform accounts for translation, rotation, scale and shear, so it replaces both the fixed origin and the hardcoded ratio.

The main benefit is that small camera movements are tolerated, provided the dots remain visible and the transform is recalculated from the current image. The camera's pixel position and ratio no longer need to be measured by hand, setup is quicker, and slight tilt can be approximately compensated for. Only the dots' gantry positions need to be known, and distinct colours prevent them from being confused with one another.

## Brief Summary of Files/Folders

Please open each of these for more detailed comments on individual functions and code snippets.

| File | Summary |
|---|---|
| `find_screws.py` | Main script that controls the entire vision system. Located in the root folder. |
| `screw_finding/calibration_transform.py` | Stores all the calibration logic and transforms pixel coordinates to millimetres. |
| `screw_finding/train_model.py` | Training script for the model. Includes data augmentation to increase the robustness of the final system. |
| `screw_finding/config.yaml` | Used by `train_model.py`. Specifies the paths to the images and labels folders, and the label names (only one: screw). |
| `screw_finding/webcam.py` | Initial file from early testing and development. Used to test the camera connection and view what the webcam sees, in either video or saved photo mode. |
| `screw_finding/helpers.py` | Older functions used in testing and development. No longer run by the system, but kept for reference. |

## General Steps the System Goes Through

### 1. Setup

- The main settings are 15 target frames (`NUM_FRAMES`), at most 50 capture attempts (`MAX_ATTEMPTS`) and a 30 px matching limit (`MAX_MATCH_DISTANCE`).
- The custom YOLOv8 model `final_final.pt` is loaded (`fake_hdd_model.pt` is the alternative for the fake hard drive).
- The camera at index 0 is opened, and the program raises an error if this fails.

### 2. Calibration

- Each calibration dot (purple, blue, orange) has a known HSV colour range, gantry position in mm and allowed region in the image.
- Up to 10 frames are read, skipping any failed reads.
- For each colour in each frame:
  - The frame is Gaussian blurred and converted to HSV.
  - A mask is made of the pixels within the colour range, and morphological opening removes small specks.
  - The centroid of the largest contour is taken as the dot's position.
  - Detections outside the dot's allowed region (`DOT_RANGES`) are rejected.
- Accepted dots are drawn and labelled on screen, and the image is saved to `calibration_dots.jpg`.
- Calibration fails if any dot has no accepted detections.
- The median pixel position of each dot is calculated, which reduces the effect of noise and outliers.
- The three pixel and gantry point pairs are used to compute the affine transform matrix `M`.

### 3. Screw Detection (per frame)

- A frame is captured and YOLOv8 is run with a confidence threshold of 0.5.
- Each detection gives a bounding box around a screw.
- A centre is then refined for each box (below), and both the box centre and refined centre are drawn for debugging.

### 4. Hough Circle Refinement (per screw)

- The bounding box is padded by 20% of its larger side, limited to the image edges, and cropped.
- The crop is converted to greyscale and Gaussian blurred.
- The expected radius is set to roughly 20–65% of the box's smaller side.
- `cv2.HoughCircles` (using `HOUGH_GRADIENT_ALT`) searches for circles.
- The circle closest to the box centre is selected and converted back to full-frame coordinates.
- The box centre is used instead if the crop is empty, no circle is found, or the closest circle is more than 35% of the box's larger side away.

### 5. Frame Selection and Matching

- Frames with no detections are skipped.
- The highest screw count seen so far is tracked. A higher count discards earlier frames and becomes the new reference.
- Frames with fewer screws are ignored.
- Frames with an equal count are matched to the reference by trying every ordering and keeping the one with the smallest total distance.
- A frame is rejected if any matched screw is more than 30 px from its reference.
- Accepted frames are stored and displayed with boxes and centres.
- Collection stops after 15 accepted frames or 50 attempts.

### 6. Averaging, Conversion and Output

- An error is raised if no frames were accepted.
- The median x and y of each screw is calculated across the accepted frames.
- Each median pixel position is multiplied by `M` to get gantry coordinates in mm.
- The camera is released and the windows are closed.
- The coordinates are written to `coordinates.csv` under the header `x_coord, y_coord`, overwriting any previous file.

## Future Work

One improvement would be chessboard calibration, where several images of a chessboard pattern are used to estimate the camera's internal parameters and lens distortion. Images could then be undistorted before detecting the dots and screws, improving accuracy, particularly near the edges of the frame.

A better camera would also help. Lower lens distortion and a sharper image would give more consistent detection of the dot and screw centres, and therefore more accurate gantry coordinates.

We also did not have a consistent way to fix the camera in place. At the moment, it tends to stay in place when the system isn't moved, but small millimetric differences can cause bigger inconsistencies in the CV system. A more secure camera mount would be worthwhile.

Additionally, we did not get a chance to fine-tune the Hough parameters in the `refine_screw_center` function. These values could be adjusted to better suit the screws being detected.
