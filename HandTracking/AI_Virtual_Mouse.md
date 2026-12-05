# 🖱️ Virtual Mouse Using Hand Tracking

A computer vision project that aims to control the computer mouse using real-time hand gestures through a webcam.

The project uses **Python, OpenCV, NumPy, MediaPipe Hand Tracking, and AutoPy** to detect hand landmarks and translate finger movements into mouse actions.

> **Project Status:** Initial Setup / Development  
> Mouse movement and clicking logic are yet to be implemented.

---

## 📌 1. Project Overview

The objective of this project is to develop a virtual mouse that allows users to interact with their computer without physically touching a mouse.

The webcam captures hand movements, and the hand-tracking module identifies important landmarks on the hand. These landmarks will later be used to control the mouse pointer and perform clicking operations.

### Planned Features

- Real-time hand detection.
- Hand landmark identification.
- Index finger-based mouse movement.
- Smooth mouse pointer movement.
- Index and middle finger-based clicking mode.
- Distance-based click detection.
- Real-time FPS monitoring.

---

## 🛠️ 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| NumPy | Numerical operations |
| MediaPipe | Hand landmark detection through HandTrackingModule |
| AutoPy | Mouse automation |
| Time | FPS calculation |

---

# 🎓 3. Learning Roadmap (Before Starting the Project)

If you are teaching this project to students, follow these steps in order.

### Step 1: Understand the Fundamentals

Before writing the main code, students should understand:

1. Python basics and importing modules.
2. OpenCV fundamentals.
3. Accessing a webcam using `cv2.VideoCapture()`.
4. Image dimensions and coordinate systems.
5. Hand detection and landmark identification.
6. Basic mouse automation.

### Step 2: Install Python Libraries

Install the required dependencies:

```bash
pip install opencv-python numpy autopy
```

Install MediaPipe if your hand-tracking module uses it:

```bash
pip install mediapipe
```

**Note:** MediaPipe and Python version compatibility can vary. Use a supported Python version for your chosen MediaPipe implementation.

### Step 3: Create the Project Structure

Create a project directory:

```text
VirtualMouse/
│
├── HandTrackingModule.py
├── VirtualMouse.py
├── README.md
│
└── requirements.txt
```

- `HandTrackingModule.py`: Handles hand detection and landmark extraction.
- `VirtualMouse.py`: Contains the main virtual mouse logic.
- `requirements.txt`: Stores project dependencies.
- `README.md`: Project documentation.

### Step 4: Test Webcam Access

Before implementing hand tracking, make sure the webcam works.

```python
import cv2

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    if not success:
        print("Failed to access webcam")
        break

    cv2.imshow("Webcam Test", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Step 5: Understand Hand Landmarks

Learn how hand tracking identifies 21 landmarks.

Important landmarks:

| Landmark ID | Finger |
|---|---|
| 4 | Thumb tip |
| 8 | Index finger tip |
| 12 | Middle finger tip |
| 16 | Ring finger tip |
| 20 | Pinky tip |

For this project, the index and middle finger tips are particularly important.

### Step 6: Test HandTrackingModule

Before integrating mouse controls, test whether the hand-tracking module can:

- Detect a hand.
- Identify all 21 landmarks.
- Return the index finger tip coordinates.
- Return the middle finger tip coordinates.
- Identify which fingers are raised.

### Step 7: Integrate Mouse Automation

Once hand tracking works, integrate AutoPy to move the cursor and perform clicks.

---

# ⚙️ 4. Project Configuration

The webcam resolution is configured using:

```python
wCam, hCam = 640, 480

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
```

| Variable | Description |
|---|---|
| `wCam` | Webcam width |
| `hCam` | Webcam height |
| `cap` | Webcam capture object |
| `pTime` | Previous frame timestamp |

---

# 🧠 5. Working Principle

The project follows these planned steps:

1. Capture a frame from the webcam.
2. Detect the hand using the hand-tracking module.
3. Extract the index and middle finger landmarks.
4. Identify which fingers are raised.
5. Activate mouse movement when only the index finger is raised.
6. Convert camera coordinates into screen coordinates.
7. Apply smoothing to reduce cursor jitter.
8. Move the mouse pointer using AutoPy.
9. Activate clicking mode when both index and middle fingers are raised.
10. Calculate the distance between the two fingertips.
11. Perform a click when the distance falls below a defined threshold.
12. Display the processed webcam feed with FPS.



# 📐 6. Important Concepts to Teach

### A. Coordinate Mapping

The webcam frame and computer screen have different resolutions.

Students need to understand how to map finger coordinates from the camera frame to screen coordinates.

### B. Smoothing

Directly mapping finger movement to mouse movement can produce jitter.

A smoothing algorithm can reduce unwanted cursor movement.

### C. Euclidean Distance

To detect clicking gestures, calculate the distance between the index and middle fingertips.

Formula:

\[
d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

### D. FPS Calculation

FPS measures how many frames are processed per second.

\[
FPS = \frac{1}{CurrentTime-PreviousTime}
\]

---

# 🚀 8. Future Improvements

- [ ] Implement real-time hand detection.
- [ ] Implement index finger mouse movement.
- [ ] Add coordinate mapping.
- [ ] Implement cursor smoothing.
- [ ] Add left-click functionality.
- [ ] Add right-click functionality.
- [ ] Add drag-and-drop support.
- [ ] Add scrolling gestures.
- [ ] Add gesture-based keyboard shortcuts.
- [ ] Improve performance and responsiveness.

---

# 📚 9. Learning Outcomes

After completing this project, students should understand:

- Real-time computer vision.
- Hand landmark detection.
- Image coordinate systems.
- Gesture recognition.
- Mouse automation using Python.
- Distance calculation.
- FPS measurement.
- Integration of multiple Python libraries.

---

## 👨‍💻 Author

**Mrinal Devnath**

Computer Vision | AI/ML | Python Developer

---

⭐ If you find this project useful for learning computer vision, consider giving the repository a star!