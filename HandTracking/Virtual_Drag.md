# 🖐️ Virtual Drag and Drop Using Hand Tracking

## 1. Project Overview

This project demonstrates how to create a virtual drag-and-drop interface using computer vision and hand tracking.

Instead of using a physical mouse, we can interact with virtual rectangles on the screen using our fingers.

The system detects hand landmarks through a webcam using **OpenCV and MediaPipe**. By tracking the index finger and measuring the distance between the thumb tip and index/middle finger tip, we can simulate a grabbing or pinching gesture.

When the user pinches their fingers while pointing inside a rectangle, the rectangle can be dragged across the screen.

### Key Features

- Real-time hand tracking using a webcam.
- Detection of 21 hand landmarks.
- Pinch gesture recognition.
- Virtual object selection.
- Drag-and-drop interaction.
- Multiple draggable rectangles.
- Green corner indicators for active objects.
- No physical mouse required.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe Tasks | Hand landmark detection |
| Math | Calculating distance between fingers |

### Useful Resources

- [OpenCV Documentation](https://docs.opencv.org/)
- [MediaPipe Documentation](https://ai.google.dev/edge/mediapipe/solutions/guide)
- [Python Documentation](https://docs.python.org/3/)

---

## 3. How Does It Work?

The application follows a simple computer vision pipeline:

```text
       Webcam Input
            |
            v
      OpenCV Capture
            |
            v
      Hand Detection
            |
            v
     Landmark Detection
            |
            v
   Detect Finger Positions
            |
            v
    Calculate Finger Distance
            |
            v
      Pinch Recognition
            |
            v
   Check Rectangle Collision
            |
            v
     Update Rectangle Position
            |
            v
       Display Output
```

### Hand Landmark Detection

MediaPipe detects 21 landmarks on each hand.

Some important landmarks:

| Landmark ID | Finger Position |
|---|---|
| 0 | Wrist |
| 4 | Thumb Tip |
| 8 | Index Finger Tip |
| 12 | Middle Finger Tip |
| 16 | Ring Finger Tip |
| 20 | Pinky Tip |

In this project, we use:

- Landmark 8: Index finger tip.
- Landmark 12: Middle finger tip.

These two landmarks are used to calculate the distance for our pinch gesture.

---

## 4. Understanding the Pinch Gesture

A pinch gesture is detected by measuring the distance between two finger landmarks.

We use the Euclidean distance formula:

\[
D = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

Where:

- \(x_1,y_1\) represent the first landmark coordinates.
- \(x_2,y_2\) represent the second landmark coordinates.
- \(D\) represents the distance in pixels.

### Implementation

```python
length, _, img = detector.findDistance(
    8, 12, img, draw=False
)

if length < 30:
    cursor = lmList[8][1:3]
```

**Explanation:**

1. Get the index fingertip and middle fingertip coordinates.
2. Calculate the distance between them.
3. If the distance is below 30 pixels, consider it a pinch.
4. Use the index finger tip as the virtual cursor.

The threshold of 30 pixels is configurable and depends on camera resolution and hand position.

---

## 5. Understanding the DragRect Class

We create a custom class called `DragRect` to represent each draggable rectangle.

### Why use a class?

Instead of managing every rectangle separately, we can create multiple objects from one class.

Each rectangle stores:

- Its center position.
- Its width and height.
- Its active state.

### Class Implementation

```python
class DragRect:

    def __init__(self, posCenter, size=(100, 100)):
        self.posCenter = posCenter
        self.size = size
        self.active = False

    def update(self, cursor):

        cx, cy = self.posCenter
        w, h = self.size

        if (cx - w//2 < cursor[0] < cx + w//2 and
                cy - h//2 < cursor[1] < cy + h//2):

            self.posCenter = cursor
            self.active = True
            return True

        self.active = False
        return False
```

### Understanding the Constructor

```python
def __init__(self, posCenter, size=(100, 100)):
```

Initializes the rectangle with its center position and dimensions.

### Understanding the Update Method

```python
def update(self, cursor):
```

Receives the current index fingertip position.

We calculate the rectangle boundaries:

\[
x_1 = cx - \frac{w}{2}
\]

\[
x_2 = cx + \frac{w}{2}
\]

\[
y_1 = cy - \frac{h}{2}
\]

\[
y_2 = cy + \frac{h}{2}
\]

If the cursor falls inside these boundaries, the rectangle follows the cursor.

This is called **point-in-rectangle collision detection**.

---

## 6. Creating Multiple Rectangles

Instead of manually creating multiple rectangles, we use a loop.

```python
rectList = []

for x in range(5):
    rectList.append(
        DragRect([x * 125 + 80, 120])
    )
```

### Explanation

- `rectList` stores all rectangle objects.
- `range(5)` creates five rectangles.
- `x * 125 + 80` determines their horizontal positions.
- `120` determines their vertical position.

Each rectangle is an independent object.

The spacing can be adjusted by changing the value `125`.

---

## 7. Drawing Green Corner Indicators

When a rectangle becomes active, we display four green corner brackets instead of filling the entire rectangle.

This provides a clean visual indication of the selected object.

### Implementation

```python
def drawCornerRect(img, rect, color=(0, 255, 0),
                   thickness=3, length=20):

    cx, cy = rect.posCenter
    w, h = rect.size

    x1, y1 = cx - w//2, cy - h//2
    x2, y2 = cx + w//2, cy + h//2

    # Top-left
    cv2.line(img, (x1, y1), (x1 + length, y1), color, thickness)
    cv2.line(img, (x1, y1), (x1, y1 + length), color, thickness)

    # Top-right
    cv2.line(img, (x2, y1), (x2 - length, y1), color, thickness)
    cv2.line(img, (x2, y1), (x2, y1 + length), color, thickness)

    # Bottom-left
    cv2.line(img, (x1, y2), (x1 + length, y2), color, thickness)
    cv2.line(img, (x1, y2), (x1, y2 - length), color, thickness)

    # Bottom-right
    cv2.line(img, (x2, y2), (x2 - length, y2), color, thickness)
    cv2.line(img, (x2, y2), (x2, y2 - length), color, thickness)
```

### OpenCV Functions Used

- `cv2.line()` – Draws individual corner lines.
- `cv2.rectangle()` – Draws the rectangle outline.
- `cv2.imshow()` – Displays the final output.

---

## 8. Complete Project Code

### File: `VirtualDragDrop.py`

```python
import cv2
import HandTrackingModule as htm


# Camera setup
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

detector = htm.handDetector(detectionCon=0.8)


# Rectangle class
class DragRect:

    def __init__(self, posCenter, size=(100, 100)):
        self.posCenter = posCenter
        self.size = size
        self.active = False

    def update(self, cursor):

        cx, cy = self.posCenter
        w, h = self.size

        if (cx - w//2 < cursor[0] < cx + w//2 and
                cy - h//2 < cursor[1] < cy + h//2):

            self.posCenter = cursor
            self.active = True
            return True

        self.active = False
        return False


# Draw green corner brackets
def drawCornerRect(img, rect, color=(0, 255, 0),
                   thickness=3, length=20):

    cx, cy = rect.posCenter
    w, h = rect.size

    x1, y1 = cx - w//2, cy - h//2
    x2, y2 = cx + w//2, cy + h//2

    # Top-left
    cv2.line(img, (x1, y1), (x1 + length, y1), color, thickness)
    cv2.line(img, (x1, y1), (x1, y1 + length), color, thickness)

    # Top-right
    cv2.line(img, (x2, y1), (x2 - length, y1), color, thickness)
    cv2.line(img, (x2, y1), (x2, y1 + length), color, thickness)

    # Bottom-left
    cv2.line(img, (x1, y2), (x1 + length, y2), color, thickness)
    cv2.line(img, (x1, y2), (x1, y2 - length), color, thickness)

    # Bottom-right
    cv2.line(img, (x2, y2), (x2 - length, y2), color, thickness)
    cv2.line(img, (x2, y2), (x2, y2 - length), color, thickness)


# Create rectangles
rectList = []

for x in range(5):
    rectList.append(DragRect([x * 125 + 80, 120]))


# Main loop
while True:

    success, img = cap.read()

    if not success:
        break

    # Mirror the webcam feed
    img = cv2.flip(img, 1)

    # Detect hands
    img = detector.findHands(img)

    # Get landmark positions
    lmList = detector.findPosition(img)

    cursor = None

    if lmList:

        # Calculate distance between index and middle fingertips
        length, _, img = detector.findDistance(
            8, 12, img, draw=False
        )

        # Detect pinch gesture
        if length < 30:
            cursor = lmList[8][1:3]

    # Update and draw rectangles
    for rect in rectList:

        if cursor is not None:
            rect.update(cursor)
        else:
            rect.active = False

        cx, cy = rect.posCenter
        w, h = rect.size

        x1, y1 = cx - w//2, cy - h//2
        x2, y2 = cx + w//2, cy + h//2

        # Draw normal rectangle outline
        cv2.rectangle(
            img,
            (x1, y1),
            (x2, y2),
            (255, 0, 255),
            2
        )

        # Draw green corners when active
        if rect.active:
            drawCornerRect(img, rect)

    cv2.imshow("Virtual Dragging", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# Release resources
detector.close()
cap.release()
cv2.destroyAllWindows()
```

---

## 9. Important Parameters

| Parameter | Value | Purpose |
|---|---:|---|
| Camera index | 0 | Laptop webcam |
| Resolution | 640 × 480 | Camera frame dimensions |
| Detection confidence | 0.8 | Minimum hand detection confidence |
| Rectangle width | 100 px | Rectangle width |
| Rectangle height | 100 px | Rectangle height |
| Pinch threshold | 30 px | Pinch detection sensitivity |
| Corner length | 20 px | Green corner bracket length |
| Corner thickness | 3 px | Corner line thickness |
| Rectangle gap | 25 px | Horizontal gap between rectangles |

---

## 10. Limitations and Possible Improvements

This is a basic drag-and-drop implementation. It can be improved further.

### Current Limitations

1. Multiple rectangles may move together if the cursor overlaps them.
2. There is no persistent selected-object state.
3. The pinch threshold is fixed.
4. There is no boundary restriction to prevent rectangles from leaving the screen.
5. The system currently uses one hand for interaction.

### Future Improvements

- Implement a `selectedRect` variable to drag only one rectangle.
- Add object selection and release logic.
- Add screen boundary detection.
- Add different shapes such as circles and triangles.
- Create a virtual keyboard.
- Build a virtual mouse.
- Add gesture-based object resizing.
- Implement a multi-hand interaction system.

---

## 11. Learning Outcomes

After completing this project, students will understand:

- Real-time webcam access using OpenCV.
- Hand landmark detection using MediaPipe.
- Euclidean distance calculation.
- Gesture recognition using landmark coordinates.
- Object-oriented programming through custom classes.
- Collision detection using coordinate boundaries.
- Dynamic object positioning.
- Real-time graphical interaction.

---

## 12. Conclusion

This project demonstrates how computer vision can replace traditional physical input devices with natural hand gestures.

By combining OpenCV, MediaPipe and Python, we created a virtual interface where users can select and drag objects using their fingers.

The project also introduces important concepts such as landmark tracking, distance measurement, collision detection and object-oriented programming.

It provides a foundation for more advanced applications such as gesture-controlled interfaces, virtual mice, touchless systems and human-computer interaction.

**Happy Coding! 🚀**
