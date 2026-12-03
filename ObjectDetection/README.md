# YOLO26 Real-Time Object Detection using Python and OpenCV

A real-time object detection project using **YOLO26n (Nano)**, Ultralytics, and OpenCV. This project captures live video from a webcam, detects objects, and displays bounding boxes with class labels and confidence scores.

## 1. Project Overview

Object Detection is a Computer Vision technique used to identify and locate multiple objects in an image or video.

This project uses YOLO26n to detect objects from a webcam in real time.

### Features

- Real-time webcam object detection
- Detects multiple objects simultaneously
- Displays bounding boxes around detected objects
- Shows object class names
- Displays confidence scores
- Adjustable confidence threshold
- Configurable webcam resolution

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Ultralytics | YOLO26 object detection |
| OpenCV | Webcam access and image processing |
| COCO Dataset | Pre-trained object classes |

## 3. Project Structure

```text
YOLO/
│
├── images/
│   └── 1.png
│
├── Yolo_Weights/
│   └── yolo26n.pt
│
├── main.py
├── Webcam.py
├── coco.names
└── README.md
```

## 4. Installation

Make sure Python and `uv` are installed.

Install the required libraries using:

```bash
uv pip install ultralytics opencv-python
```

If you are not using `uv`:

```bash
pip install ultralytics opencv-python
```

## 5. Download YOLO26n Weights

The project uses the YOLO26 Nano model.

```python
from ultralytics import YOLO

model = YOLO("yolo26n.pt")
```

Ultralytics automatically downloads the model weights if they are not available locally.

You can also keep the weights inside the `Yolo_Weights` folder.

## 6. Understanding the Code

### Import Libraries

```python
from ultralytics import YOLO
import cv2
```

- `ultralytics`: Loads the YOLO model and performs object detection.
- `cv2`: Handles webcam input and displays processed frames.

### Initialize Webcam

```python
cap = cv2.VideoCapture(0)

cap.set(3, 640)
cap.set(4, 480)
```

- `VideoCapture(0)` accesses the default webcam.
- `cap.set(3, 640)` sets the frame width.
- `cap.set(4, 480)` sets the frame height.

### Load YOLO Model

```python
model = YOLO('../Yolo_Weights/yolo26n.pt')
```

Loads the pre-trained YOLO26 Nano model.

### Capture Webcam Frames

```python
success, img = cap.read()
```

Captures a single frame from the webcam.

### Perform Object Detection

```python
results = model(img, stream=True, conf=0.5)
```

- `img`: Input webcam frame.
- `stream=True`: Returns detection results as an iterable.
- `conf=0.5`: Sets the minimum confidence threshold to 50%.

### Extract Bounding Box Coordinates

```python
for r in results:
    boxes = r.boxes

    for box in boxes:
        x1, y1, x2, y2 = box.xyxy[0]
```

YOLO returns four coordinates:

- `x1`: Left coordinate
- `y1`: Top coordinate
- `x2`: Right coordinate
- `y2`: Bottom coordinate

### Extract Class and Confidence

```python
confidence = float(box.conf[0])

cls = int(box.cls[0])
class_name = model.names[cls]
```

- `box.conf`: Confidence score of the detected object.
- `box.cls`: Class ID of the detected object.
- `model.names`: Maps class IDs to their corresponding class names.

### Draw Bounding Boxes

```python
cv2.rectangle(
    img,
    (x1, y1),
    (x2, y2),
    (255, 0, 255),
    2
)
```

Draws a rectangle around the detected object.

### Display Class Name and Confidence

```python
label = f'{class_name} {confidence:.2f}'

cv2.putText(
    img,
    label,
    (x1, y1 - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (255, 0, 255),
    2
)
```

Displays the object's class name and confidence score above its bounding box.

## 7. Understanding Confidence Threshold

The confidence threshold determines the minimum confidence required for a detection to be accepted.

| Threshold | Behaviour |
|---|---|
| 0.1 | Accepts more detections |
| 0.3 | More relaxed detection |
| 0.5 | Balanced detection |
| 0.7 | Strict detection |
| 0.9 | Very strict detection |

For example, if YOLO detects a car with a confidence score of `0.65`:

- With `conf=0.5`, the detection is accepted.
- With `conf=0.9`, the detection is rejected.

**Important:** Increasing the threshold does not increase the model's confidence. It only filters out predictions below that threshold.

## 8. COCO Dataset

YOLO26n comes pre-trained on the COCO dataset, which contains 80 object categories.

Examples include:

- Person
- Car
- Bicycle
- Motorcycle
- Bus
- Truck
- Dog
- Cat
- Bottle
- Laptop
- Cell Phone
- Chair

You can access the class names directly using:

```python
print(model.names)
```

A separate `coco.names` file is not required when using Ultralytics YOLO.

## 9. Performance Optimization

For systems with limited hardware resources, try reducing the inference image size:

```python
results = model(
    img,
    stream=True,
    conf=0.5,
    imgsz=320
)
```

A smaller inference size may improve processing speed but can reduce detection accuracy for small objects.

## 10. Controls

| Key | Action |
|---|---|
| Q | Quit webcam detection |

## 11. Future Improvements

- Add an FPS counter.
- Add object tracking using object IDs.
- Detect and count objects.
- Save detected video output.
- Add custom object detection.
- Compare YOLO Nano, Small, and Medium models.
- Experiment with different confidence thresholds.

## 12. Learning Outcomes

After completing this project, students can understand:

1. Fundamentals of object detection.
2. Working with pre-trained YOLO models.
3. Accessing webcam frames using OpenCV.
4. Extracting bounding box coordinates.
5. Understanding class IDs and confidence scores.
6. Real-time Computer Vision applications.

---

**Project:** YOLO26 Real-Time Object Detection  
**Language:** Python  
**Framework:** Ultralytics YOLO26  
**Computer Vision Library:** OpenCV