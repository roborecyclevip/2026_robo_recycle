"""
Training script used to train YOLOv8 models. 
Takes paths to files from config.yaml
"""


from ultralytics import YOLO

# enter in name of model to train here:
model = YOLO("final_final_copy.pt")

model.train(
    data="config.yaml",
    epochs=100,         # runs training cycle for 100 epochs
    imgsz=640,           # resizes all images to 640px x 640px (default)

    # --- augmentation params ---
    fliplr=0.5,         # 50% chance of horizontal flip
    flipud=0.0,         # 0% chance of vertical flip - camera position doesnt change
    scale=0.5,          # image gets randomly resized to between 50% - 150% (+/- 50%)
    degrees=10.0,       # 10 degrees of random rotation
    translate=0.1,      # 0.1 (fraction of size) - will randomly translate image by this amount
    shear=2.0,          # skews image by +/- 2 degrees (accounts for camera warp)

    hsv_h=0.01,         # hue shift
    hsv_s=0.1,          # saturation shift
    hsv_v=0.4,          # brightness/value shift

    mosaic=1.0,         # mosaic augmentation probability (stitches 4 images together)

    # --- loss weighting ---
    box=10,             # increased weighting for box classification (box is in right place) 
    # default box = 7.5
    cls=0.3,            # decreased weighting for class classification (correct class - we only have 1 class)
    # default cls = 0.5
)