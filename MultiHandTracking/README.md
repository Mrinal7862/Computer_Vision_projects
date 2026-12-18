# Multi-Hand Tracking using Python, OpenCV & MediaPipe

A real-time computer vision project that detects and tracks multiple hands using Python, OpenCV, and MediaPipe Tasks.

The project extracts 21 landmarks for each detected hand and provides useful information such as hand type, bounding box, center coordinates, finger detection, and distance between fingertips.

This project is designed as a learning resource for students interested in Computer Vision, Hand Tracking, and Human-Computer Interaction (HCI).

## Project Overview

Hand tracking is a computer vision technique used to detect and track human hand movements through a camera.

This project uses MediaPipe Hand Landmarker to detect up to two hands simultaneously and OpenCV to visualize the detected landmarks.

### Key Features

- Real-time webcam-based hand detection.
- Simultaneous tracking of up to two hands.
- Detection of 21 hand landmarks.
- Left and Right hand classification.
- Hand bounding box and center coordinates.
- Finger counting and finger-state detection.
- Distance calculation between hand landmarks.
- Visual representation of hand skeleton connections.
- FPS calculation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and webcam handling |
| MediaPipe Tasks | Hand landmark detection |
| NumPy | Numerical operations |
| Math | Distance calculations |

## Project Structure

```text
MultiHandTracking/
│
├── main.py
│
├── HandTracking/
│   ├── HandTrackingModule.py
│   └── hand_landmarker.task
│
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd MultiHandTracking
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install opencv-python mediapipe numpy
```

If you use a compatible Python environment, install the required MediaPipe version supported by your setup.

### 4. Download the Hand Landmarker Model

Download the official MediaPipe Hand Landmarker model:

[Hand Landmarker Model – Google AI Edge](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)

Place `hand_landmarker.task` inside the `HandTracking` directory.

## Understanding Hand Landmarks

MediaPipe identifies 21 landmarks on each hand.

Every landmark contains:

- X: Horizontal normalized coordinate.
- Y: Vertical normalized coordinate.
- Z: Depth coordinate relative to the wrist.

The project converts normalized X and Y coordinates into pixel coordinates using the webcam frame dimensions.

Pixel coordinate conversion:

```python
cx = int(lm.x * width)
cy = int(lm.y * height)
```

### Hand Landmark Reference

The following landmark IDs are particularly useful:

| Landmark ID | Description |
|---|---|
| 0 | Wrist |
| 4 | Thumb Tip |
| 8 | Index Finger Tip |
| 12 | Middle Finger Tip |
| 16 | Ring Finger Tip |
| 20 | Pinky Tip |

These landmark IDs can be used to build gesture recognition systems.

## Understanding the Hand Dictionary

The `findHands()` method returns two values:

```python
hands, img = detector.findHands(img)
```

The `hands` variable contains a list of dictionaries, one for each detected hand.

Each dictionary contains:

| Key | Description |
|---|---|
| lmList | List of 21 hand landmarks |
| bbox | Bounding box (x, y, width, height) |
| center | Center coordinates of the hand |
| type | Left or Right hand classification |

Example:

```python
hand1 = hands[0]

lmList = hand1["lmList"]
bbox = hand1["bbox"]
center = hand1["center"]
handType = hand1["type"]
```

Each landmark is represented as:

```python
[id, x, y, z]
```

## Finger Detection

The `fingersUp()` method determines whether each finger is raised or folded.

It returns a list containing five binary values:

```python
fingers = detector.fingersUp(hand1)

print(fingers)
```

Example:

```text
[1, 1, 1, 0, 0]
```

Here:

- 1 represents an extended finger.
- 0 represents a folded finger.

The order is:

```text
[Thumb, Index, Middle, Ring, Pinky]
```

This feature can be used to develop gesture-based applications.

## Distance Calculation

The `findDistance()` method calculates the Euclidean distance between two landmarks.

Mathematical formula:

\[
d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

Example: Calculate the distance between the index and middle fingertips of the first hand.

```python
length, img, info = detector.findDistance(
    8, 12, img, handNo=0
)
```

### Distance Between Two Different Hands

The project also supports calculating the distance between landmarks belonging to two different hands.

Example: Distance between the index fingertips of both hands.

```python
length, img, info = detector.findDistance(
    8, 8, img,
    handNo=0,
    hand2=hand2
)
```

Here:

- First 8: Index fingertip of Hand 1.
- Second 8: Index fingertip of Hand 2.
- `hand2`: Dictionary containing the second hand's landmarks.

The method returns:

```python
length, img, info
```

Where `info` contains:

```text
[x1, y1, x2, y2, centerX, centerY]
```

**Note:** Distance is measured in pixels, not centimeters or physical units.

## How to Run the Project

Execute the main Python file:

```bash
python TwoHandTracking.py
```

The webcam will start detecting hands and displaying their landmarks.

Press `Q` to exit the application.

## Applications of Hand Tracking

Hand tracking can be used in many real-world applications:

1. Virtual Mouse – Control the mouse using hand gestures.
2. Gesture Recognition – Recognize hand signs and gestures.
3. Virtual Zoom – Zoom in and out using two-hand movements.
4. Human-Computer Interaction – Interact with computers without physical input devices.
5. Presentation Control – Navigate slides using gestures.
6. Robotics – Control robotic systems through hand movements.
7. AR/VR – Develop natural gesture-based interfaces.

## Future Improvements

Possible extensions of this project:

- Two-hand pinch-to-zoom system.
- Virtual mouse and gesture-based controls.
- Real-time gesture recognition.
- Hand gesture-based volume control.
- Object manipulation using hand movements.
- Integration with machine learning models.
- Improved tracking stability using smoothing algorithms.

## Learning Outcomes

After completing this project, students should understand:

- How webcam frames are captured using OpenCV.
- How MediaPipe detects hand landmarks.
- How normalized coordinates are converted into pixel coordinates.
- How bounding boxes and center points are calculated.
- How to identify individual fingers.
- How Euclidean distance is calculated.
- How multiple hands can be tracked simultaneously.
- How computer vision can be used for Human-Computer Interaction.

## References

- [MediaPipe Hand Landmarker Documentation](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)
- [OpenCV Documentation](https://docs.opencv.org/)
- [MediaPipe GitHub Repository](https://github.com/google-ai-edge/mediapipe)

## Author

**Mrinal Devnath**

B.Tech Computer Science & Engineering (AI/ML)

GitHub: [Mrinal7862](https://github.com/Mrinal7862)

---

*Built for learning, experimentation, and exploring the possibilities of Computer Vision.*