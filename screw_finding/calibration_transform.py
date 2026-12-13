"""
Series of functions that provide the calibration and transformation mechanics
for the CV system. These functions are imported in /find_screws.py in order to 
link to the rest of the vision system
"""



import cv2, csv
from ultralytics import YOLO
import math
import os
import numpy as np
from itertools import permutations
os.environ["QT_LOGGING_RULES"] = "qt.qpa.fonts.warning=false"

HSV_COLOURS = {
    "purple":  [[130, 50, 50],  [160, 255, 255]],
    "blue":   [[90, 80, 60], [128, 255, 255]],
    "orange": [[10, 100, 60], [25, 255, 255]],
}

DOTS_MM = {
    "purple": (0.4, 55.3),
    "blue": (0.4, 8.9),
    "orange": (67.9, 8.1)
}

DOT_RANGES = {
    "purple":    (10, 100, 150, 230),
    "blue":  (10, 100, 10, 100),
    "orange":   (210, 280, 10, 100),
}


# finds center of largest blob of specified colour
def find_coloured_dot(frame, lo, hi):
    blurred = cv2.GaussianBlur(frame, (7,7), 0)
    hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array(lo), np.array(hi))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        return None
    c = max(cnts, key=cv2.contourArea)
    m = cv2.moments(c)
    if m["m00"] == 0:
        return None
    return (m["m10"] / m["m00"], m["m01"] / m["m00"])


# finds the constants for the affine transformation and performs it
def get_affine(frame):
    src, dst = [], []
    for name, (lo, hi) in HSV_COLOURS.items():
        p = find_coloured_dot(frame, lo, hi)
        print(name, p)
        if p is None:
            return None            # a dot was not found
        src.append(p)
        dst.append(DOTS_MM[name])
    return cv2.getAffineTransform(np.float32(src), np.float32(dst))

# using constants from affine transform, converts pixels to mm distances
def pixel_to_mm(M, cx, cy):
    x, y = M @ np.array([cx, cy, 1.0])
    return (x, y)


# handles main calibration logic
def calibrate(cap, n=10):
    positions = {name: [] for name in HSV_COLOURS}

    for _ in range(n):
        ok, frame = cap.read()
        if not ok:
            continue

        for name, (lo, hi) in HSV_COLOURS.items():
            p = find_coloured_dot(frame, lo, hi)

            if p is None:
                print(f"{name} not found!")
                continue

            if not in_range(name, p):
                print(f"{name} rejected, out of range: ({p[0]:.0f}, {p[1]:.0f})")
                continue

            positions[name].append(p)

            cx, cy = map(int, p)
            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 3, (0, 0, 255), -1)
            cv2.putText(frame, f"{name}: ({cx}, {cy})", (cx + 15, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

        # Display the camera frame
        cv2.imshow("Calibration Dots", frame)
        cv2.imwrite("calibration_dots.jpg", frame)
        cv2.waitKey(100)

    cv2.destroyWindow("Calibration Dots")

    # Make sure every dot was detected
    if any(len(points) == 0 for points in positions.values()):
        return None

    # Average the pixel coordinates of each dot
    src = []
    dst = []

    for name in HSV_COLOURS:
        avg_position = np.median(positions[name], axis=0)
        print(name, avg_position)
        src.append(avg_position)
        dst.append(DOTS_MM[name])

    return cv2.getAffineTransform(
        np.float32(src),
        np.float32(dst)
    )

# checks if given claibration dot is within the specified range
# since these are known constants and arent going to move, we know it must
# be within a certain range on the frame
def in_range(name, p):
    x_min, x_max, y_min, y_max = DOT_RANGES[name]
    x, y = p
    return x_min <= x <= x_max and y_min <= y <= y_max