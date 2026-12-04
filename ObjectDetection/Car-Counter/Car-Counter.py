
import numpy as np
from ultralytics import YOLO
import cv2
import cvzone
from sort import *

#  CONFIGURATION

cap = cv2.VideoCapture('../Videos/cars.mp4')

model = YOLO('../Yolo_Weights/yolo26n.pt')

classFile = '../coco.names'

with open(classFile, 'rt') as f:
    classNames = f.read().rstrip('\n').split('\n')

mask = cv2.imread("mask.png")
imgGraphics = cv2.imread("graphics.png", cv2.IMREAD_UNCHANGED)

if mask is None:
    raise FileNotFoundError("mask.png not found!")

if imgGraphics is None:
    raise FileNotFoundError("graphics.png not found!")

tracker = Sort(max_age=20, min_hits=2, iou_threshold=0.3)

# Counting Line
limits = [400, 297, 673, 297]
lineY = limits[1]

# Vehicle Classes
vehicleClasses = ["car", "truck", "bus", "motorcycle"]

# Tracking Data
totalCount = set()
previousCenters = {}

#  MAIN LOOP

while True:

    success, img = cap.read()

    if not success:
        break

    if mask.shape[:2] != img.shape[:2]:
        mask = cv2.resize(mask, (img.shape[1], img.shape[0]))

    # Apply Mask
    imgRegion = cv2.bitwise_and(img, mask)

    # Overlay Graphics
    cvzone.overlayPNG(img, imgGraphics, (0, 0))

    # YOLO Detection
    results = model(imgRegion, stream=True, verbose=False)

    detections = np.empty((0, 5))

    for r in results:

        for box in r.boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            conf = float(box.conf[0])

            cls = int(box.cls[0])
            currentClass = classNames[cls]

            if currentClass in vehicleClasses and conf > 0.3:

                currentArray = np.array([
                    x1, y1, x2, y2, conf
                ])

                detections = np.vstack((
                    detections,
                    currentArray
                ))

    # SORT Tracking
    resultsTracker = tracker.update(detections)

    # Draw Counting Line
    cv2.line(
        img,
        (limits[0], limits[1]),
        (limits[2], limits[3]),
        (0, 0, 255),
        5
    )

    #  TRACKING & COUNTING

    for result in resultsTracker:

        x1, y1, x2, y2, id = result

        x1, y1, x2, y2 = map(int, result[:4])
        id = int(id)

        w, h = x2 - x1, y2 - y1

        # Bounding Box
        cvzone.cornerRect(
            img,
            (x1, y1, w, h),
            l=9,
            rt=2,
            colorR=(255, 0, 0)
        )

        # Vehicle ID
        cvzone.putTextRect(
            img,
            f"ID: {id}",
            (max(0, x1), max(35, y1)),
            scale=0.9,
            thickness=1,
            offset=5
        )

        # Center Point
        cx = x1 + w // 2
        cy = y1 + h // 2

        cv2.circle(
            img,
            (cx, cy),
            5,
            (205, 0, 230),
            cv2.FILLED
        )

        # Check Previous Center
        if id in previousCenters:

            prev_cx, prev_cy = previousCenters[id]

            # Detect Line Crossing
            crossed = (
                (prev_cy < lineY <= cy) or
                (cy < lineY <= prev_cy)
            )

            if crossed:

                # Calculate exact crossing X coordinate
                crossingX = prev_cx + (
                    (lineY - prev_cy) *
                    (cx - prev_cx) /
                    (cy - prev_cy)
                )

                # Check if crossing occurred within line
                if limits[0] <= crossingX <= limits[2]:

                    if id not in totalCount:

                        totalCount.add(id)

                        cv2.line(
                            img,
                            (limits[0], limits[1]),
                            (limits[2], limits[3]),
                            (0, 255, 0),
                            5
                        )

        # Update Previous Center
        previousCenters[id] = (cx, cy)

    # COUNTER

    cvzone.putTextRect(
        img,
        f"Count: {len(totalCount)}",
        (220, 70),
        scale=1,
        thickness=2,
        colorR=(50, 50, 255),
        colorT=(255, 255, 255)
    )

    # Display
    cv2.imshow("Vehicle Tracking", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
