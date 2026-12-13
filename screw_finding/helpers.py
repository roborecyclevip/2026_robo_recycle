import cv2, csv
from ultralytics import YOLO
import math
import os
import numpy as np
from itertools import permutations


"""
Series of functions that were used in the creation of the vision system.
Not needed in order to run the current system.
"""

HSV_COLOURS = {
    "purple":  [[130, 50, 50],  [160, 255, 255]],
    "blue":   [[90, 80, 60], [128, 255, 255]],
    "orange": [[10, 100, 60], [25, 255, 255]],
}


# used to test the colour ranges for the calibration dots.
# input ot this function must match one of colours present in HSC_OLOURS
def test_coloured_dots(colour):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("Camera not opened")
    
    lo, hi = HSV_COLOURS[colour]
    while True:
        ok, frame = cap.read()
        if not ok:
           break
    
        p = find_coloured_dot(frame, lo, hi)
        if p is None:
            cv2.putText(frame, f"{colour}: NOT FOUND", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        else:
            cx, cy = int(p[0]), int(p[1])
            cv2.circle(frame, (cx, cy), 12, (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 2, (0, 255, 0), -1)
            cv2.putText(frame, f"{colour}: ({p[0]:.1f}, {p[1]:.1f})", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    
        cv2.imshow("detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
           break
    
    cap.release()
    cv2.destroyAllWindows()

# used by function above. cannot be run on its own.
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


# used to take photos of the harddrive from the camera. To be used for annotations.
def take_photos():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print(cap)
        raise Exception("Cap not opened, whatever that means")

    count = 0
    total = 80
    while count < total:
        ret, frame = cap.read()
        if not ret:
            print("End of stream or error reading frame.")
            return

        # change to location of where photos should be stored
        cv2.imwrite(f"18th-nov-photos/saved_image-{count}.jpg", frame)
        print(f"18th-nov-photos/saved_image-{count}.jpg")
        count += 1


    cap.release()
    cv2.destroyAllWindows()


# example usage
if __name__ == "__main__":
    test_coloured_dots("blue")