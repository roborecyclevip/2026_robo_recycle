import cv2, csv
from ultralytics import YOLO
import math
import os
import numpy as np
from itertools import permutations
os.environ["QT_LOGGING_RULES"] = "qt.qpa.fonts.warning=false"

from screw_finding.calibration_transform import pixel_to_mm, calibrate

# Total number of screws to unscrew the hard drive
TOTAL_SCREWS = 5

# Number of frames to collect
NUM_FRAMES = 15

# Maximum number of frames attempted to capture - including failures
MAX_ATTEMPTS = 50

# Maximum allowed distance between a screw's
# reference position and its detected position (pixels)
MAX_MATCH_DISTANCE = 30

# colour mappings on the HSV scale
HSV_COLOURS = {
    "purple":  [[130, 50, 50],  [160, 255, 255]],
    "blue":   [[90, 80, 60], [128, 255, 255]],
    "orange": [[10, 100, 60], [25, 255, 255]],
}

# gantry coordinates of the calibration dots
DOTS_MM = {
    "purple": (0.4, 55.3),
    "blue": (0.4, 8.9),
    "orange": (67.9, 8.1)
}

# max and min ranges of pixel coordinates
# x_min, x_max, y_min, y_max
DOT_RANGES = {
    "purple":    (10, 100, 150, 230),
    "blue":  (10, 100, 10, 100),
    "orange":   (210, 280, 10, 100),
}


# main function that handles all the logic
def find_screws():

    # these two lines pick the YOLO model to use. 
    # if using the fake harddrive, please use the second model instead (fake_hdd_model)
    model = YOLO("final_final.pt")
    #model = YOLO("fake_hdd_model.pt")


    cap = cv2.VideoCapture(0)
    zoom_scale = 1.5
    if not cap.isOpened():
        print(cap)
        raise Exception("Cap not opened, whatever that means")

    M = calibrate(cap)
    if M is None:
        raise Exception("Could not find all 3 calibration dots")
    
    class_names = model.names
    
    screw_coordinates = []
    screw_coordinates.extend(photo_capture2(zoom_scale, cap, model, class_names))
    final_coords = [("x_coord", "y_coord")]

    for screw in screw_coordinates:
        # final_coords.append(calculate_distance(screw[0], screw[1]))
        x_mm, y_mm = pixel_to_mm(M, screw[0], screw[1])
        final_coords.append((float(x_mm), float(y_mm)))

    cap.release()
    cv2.destroyAllWindows()

    with open("coordinates.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(final_coords)

    with open('coordinates.csv', 'r') as file:
        print("File is generated with coordinates!")
        return True
    
    return False



# finds the center of a circle - general helper function
def find_center(x1, x2, y1, y2):
    center_x = math.ceil((x1 + x2) / 2.0)
    center_y = math.ceil((y1 + y2) / 2.0)

    return (center_x, center_y)

# Match screw detections in the current frame to the reference frame.
# returns detections in the same order as references
# purpose is to be able to maintain order when comparing and averaging screws across
# multiple frames.
def match_screws(reference, current):
    num_screws = len(reference)

    # if len(reference) != TOTAL_SCREWS:
    #     return None

    if len(current) != num_screws:
        return None

    best_permutation = None
    best_cost = float("inf")

    # Try every possible ordering of the six detections
    for perm in permutations(range(num_screws)):

        distances = []

        for i in range(num_screws):
            ref_x, ref_y = reference[i]
            curr_x, curr_y = current[perm[i]]

            distance = math.sqrt(
                (ref_x - curr_x) ** 2 +
                (ref_y - curr_y) ** 2
            )

            distances.append(distance)

        cost = sum(distances)

        if cost < best_cost:
            best_cost = cost
            best_permutation = perm
            best_distances = distances

    # Reject frames where a detection is too far
    if max(best_distances) > MAX_MATCH_DISTANCE:
        return None

    # Return detections in reference order
    return [
        current[i] for i in best_permutation
    ]


# captures frames using the camera and runs the detection logic on them
def photo_capture2(zoom_scale, cap, model, class_names):
    # Stores the detections from each accepted frame.
    # Each frame contains six screw centres.
    all_frames = []

    reference = None

    attempts = 0

    best_count = 0

    while len(all_frames) < NUM_FRAMES and attempts < MAX_ATTEMPTS:

        attempts += 1

        ret, frame = cap.read()

        if not ret:
            print("Error reading frame.")
            continue

        # Run YOLO inference
        results = model(frame, conf=0.5, verbose=False)

        current_centres = []
        current_boxes = []

        for r in results:

            boxes = r.boxes.xyxy.cpu().numpy()
            class_ids = r.boxes.cls.cpu().numpy()

            for box, class_id in zip(boxes, class_ids):

                # If you have multiple classes, filter here.
                # For a single-class model, this is unnecessary.

                x1, y1, x2, y2 = map(int, box)

                # First calculate the approximate centre
                # using the bounding box.
                bbox_cx, bbox_cy = find_center(x1, x2, y1, y2)
                
                # Refined OpenCV centre
                refined_cx, refined_cy = refine_screw_center(frame,(x1, y1, x2, y2))

                # Draw original centre in red
                cv2.circle(frame, (int(bbox_cx), int(bbox_cy)), 5, (0, 0, 255), -1)

                # Draw refined centre in blue
                cv2.circle(frame, (int(refined_cx), int(refined_cy)), 5, (255, 0, 0), -1)
                cv2.imwrite("saved_image.jpg", frame)


            # print("found center: (x = ", center_x, "y = ", center_y, ")")
                current_centres.append((refined_cx, refined_cy))

                current_boxes.append((x1, y1, x2, y2))


        num_detected = len(current_centres)
        if num_detected == 0:
            continue

        if num_detected > best_count:
            best_count = num_detected
            all_frames = []
            reference = current_centres.copy()

            matched_centres = current_centres
        elif num_detected < best_count:
            continue
        else:
            matched_centres = match_screws(
                reference,
                current_centres
            )

            if matched_centres is None:
                print("Rejected frame: screw matching failed")
                continue


        all_frames.append(matched_centres)
        print(
            f"Accepted frame {len(all_frames)}/{NUM_FRAMES} "
            f"({best_count} screws detected)"
        )

        # Display detections
        for (x1, y1, x2, y2), (cx, cy) in zip(
            current_boxes, current_centres
        ):

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.circle(
                frame,
                (int(cx), int(cy)),
                4,
                (0, 0, 255),
                -1
            )

        cv2.imshow("YOLOv8 Object Detection", frame)
        cv2.waitKey(1)

    if len(all_frames) == 0:
        raise RuntimeError("No screws were detected!")

    print(f"\nHighest number of screws detected: {best_count}")
    print(f"Number of frames collected: {len(all_frames)}")

    # Convert to numpy array:
    # Shape = (NUM_FRAMES, TOTAL_SCREWS, 2)
    all_frames = np.array(all_frames)

    # Calculate median position for each screw
    median_centres = np.median(all_frames, axis=0)

    print("\nFinal averaged screw centres:")

    for i, (x, y) in enumerate(median_centres):
        print(f"Screw {i + 1}: ({x:.2f}, {y:.2f})")

    return [
        (float(x), float(y))
        for x, y in median_centres
    ]


# given a bounding box in a camera frame, it runs Hough circle detection to determine
# circular centre of the screw and thus return the coordinates of the screw center (x, y)s
def refine_screw_center(frame, box):

    x1, y1, x2, y2 = box

    # Calculate bounding box dimensions
    width = x2 - x1
    height = y2 - y1

    # Original YOLO bounding box centre
    bbox_cx = (x1 + x2) / 2.0
    bbox_cy = (y1 + y2) / 2.0

    # Add some padding around the bounding box
    # This helps capture the entire screw head
    padding = int(0.2 * max(width, height))

    img_h, img_w = frame.shape[:2]

    crop_x1 = max(0, x1 - padding)
    crop_y1 = max(0, y1 - padding)

    crop_x2 = min(img_w, x2 + padding)
    crop_y2 = min(img_h, y2 + padding)

    # Crop the screw region
    crop = frame[crop_y1:crop_y2, crop_x1:crop_x2]

    if crop.size == 0:
        return bbox_cx, bbox_cy

    # Convert to grayscale
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)

    # Reduce noise
    blurred = cv2.GaussianBlur(
        gray,
        (5, 5),
        1.5
    )

    # Estimate screw radius from bounding box dimensions
    min_dim = min(width, height)

    min_radius = max(2, int(min_dim * 0.2))
    max_radius = max(min_radius + 1, int(min_dim * 0.65))

    # Detect circles
    circles = cv2.HoughCircles(
        blurred,
        cv2.HOUGH_GRADIENT_ALT,
        dp=1,
        minDist=max(8, min_dim // 2),
        param1=70,
        param2=0.7,
        minRadius=min_radius,
        maxRadius=max_radius
    )

    # If no circles are found, fall back to YOLO centre
    if circles is None:
        return bbox_cx, bbox_cy

    circles = np.round(circles[0]).astype(int)

    # Find the circle closest to the YOLO bounding box centre
    best_circle = None
    best_distance = float("inf")

    for cx, cy, radius in circles:

        # Convert crop coordinates back to full-frame coordinates
        global_x = cx + crop_x1
        global_y = cy + crop_y1

        distance = math.sqrt(
            (global_x - bbox_cx) ** 2 +
            (global_y - bbox_cy) ** 2
        )

        if distance < best_distance:
            best_distance = distance
            best_circle = (global_x, global_y)

    # Reject circles that are too far from the YOLO detection
    if best_distance > 0.35 * max(width, height):
        return bbox_cx, bbox_cy

    
    return (
        float(best_circle[0]),
        float(best_circle[1])
    )


if __name__ == "__main__":
    find_screws()