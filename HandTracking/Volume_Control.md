# 🎚️ Hand Gesture Volume Control Using Python

A real-time computer vision project that allows users to control their Windows system volume using hand gestures. By measuring the distance between the thumb and index finger, we can dynamically adjust the system's audio volume.

## 📌 Project Overview

This project combines **OpenCV, MediaPipe, NumPy and Pycaw** to create a touch-free volume controller.

The basic idea is simple:

- Bring your thumb and index finger closer → Decrease volume.
- Move your thumb and index finger apart → Increase volume.

The webcam continuously tracks your hand, calculates the distance between two fingertips and maps that distance to the system volume.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| NumPy | Mathematical operations and interpolation |
| Math | Distance calculation |
| Pycaw | Windows system volume control |
| Time | FPS calculation |

## 📦 Installation

Install the required libraries:

```bash
pip install opencv-python numpy mediapipe pycaw comtypes
```

**Note:** Pycaw works with Windows Core Audio APIs, so this project is designed for Windows.

## 📚 Understanding the Libraries

### 1. OpenCV

OpenCV (Open Source Computer Vision Library) is used to capture webcam frames and process images in real time.

In this project, OpenCV is responsible for:

- Accessing the webcam.
- Displaying the camera feed.
- Drawing circles on fingertips.
- Drawing the line between fingers.
- Displaying the volume bar.
- Showing FPS and volume percentage.

Example:

```python
cap = cv2.VideoCapture(0)
```

### 2. MediaPipe

MediaPipe is a framework developed by Google for building machine learning-based perception applications.

Its Hand Landmarker solution detects 21 landmarks on a human hand.

We use two important landmarks:

| Landmark | Index | Description |
|---|---:|---|
| Thumb tip | 4 | Tip of the thumb |
| Index finger tip | 8 | Tip of the index finger |

These two landmarks help us calculate the distance between the fingers.

### 3. NumPy

NumPy is used for numerical calculations.

The most important function used in this project is:

```python
np.interp()
```

It maps a value from one range to another.

For example:

```python
vol = np.interp(length, [8, 140], [minVol, maxVol])
```

Here:
- 8 represents the minimum finger distance.
- 140 represents the maximum finger distance.
- `minVol` represents minimum system volume.
- `maxVol` represents maximum system volume.

### 4. Pycaw

Pycaw stands for Python Core Audio Windows.

It provides access to Windows audio devices and allows Python programs to control system volume.

Official repository: https://github.com/AndreMiras/pycaw

Documentation: https://andremiras.github.io/pycaw/

Import:

```python
from pycaw.pycaw import AudioUtilities
```

Get the default speaker:

```python
device = AudioUtilities.GetSpeakers()
```

Access its volume interface:

```python
volume = device.EndpointVolume
```

Get the volume range:

```python
volRange = volume.GetVolumeRange()

minVol = volRange[0]
maxVol = volRange[1]
```

Change the system volume:

```python
volume.SetMasterVolumeLevel(vol, None)
```

You can also read the current volume percentage:

```python
print(device.volume_percent)
```

## 🧠 How Does It Work?

The complete working process:

```text
          Webcam
             |
             v
      Capture Video Frame
             |
             v
       Hand Detection
             |
             v
    Detect Hand Landmarks
             |
             v
  Extract Thumb and Index Tips
             |
             v
    Calculate Finger Distance
             |
             v
      NumPy Interpolation
             |
             v
      Map Distance to Volume
             |
        +----+----+
        |         |
        v         v
    Pycaw API   OpenCV
        |         |
        v         v
  System Audio  Volume Bar
    Control     Visualization
```

## 📐 Mathematical Concept

We calculate the Euclidean distance between the thumb tip and index finger tip.

The mathematical formula is:

\[
d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

Python implementation:

```python
length = math.hypot(x2-x1, y2-y1)
```

Where:
- `(x1, y1)` represents the thumb tip.
- `(x2, y2)` represents the index finger tip.
- `length` represents the distance between both fingertips in pixels.

## 🎚️ Volume Mapping

For my current camera setup, the observed hand distance ranges approximately from 8 to 140 pixels.

We use interpolation to convert this distance into a volume level.

```python
vol = np.interp(length, [8, 140], [minVol, maxVol])
```

The visual volume bar uses a separate mapping:

```python
volBar = np.interp(length, [8, 140], [380, 180])
```

The normalized percentage display:

```python
volPer = np.interp(length, [8, 140], [0, 100])
```

| Finger Distance | Volume | Bar Position |
|---:|---:|---:|
| 8 px | 0% | 380 |
| 50 px | ~32% | ~316 |
| 80 px | ~55% | ~274 |
| 110 px | ~77% | ~225 |
| 140 px | 100% | 180 |

**Important:** The displayed percentage is normalized according to finger distance. It is not necessarily the exact Windows volume percentage because Pycaw's endpoint volume uses a decibel scale.

## 💻 Project Structure

```text
HandGestureVolume/
│
├── HandTrackingModule.py
├── VolumeHandControl.py
└── README.md
```

## 🚀 Applications

This project demonstrates how computer vision can interact with real-world computer systems.

Possible applications include:

- Gesture-based volume control.
- Touch-free media control.
- Presentation slide navigation.
- Virtual mouse control.
- Gesture-based accessibility tools.
- Smart home automation.
- Touchless human-computer interaction.

## 🔮 Future Improvements

Some features that can be added:

- Add gesture-based mute and unmute.
- Control brightness using hand gestures.
- Add volume smoothing to reduce sudden changes.
- Add multiple hand gesture recognition.
- Build a virtual mouse using hand tracking.
- Integrate voice commands with gesture control.

## 📖 Learning Outcomes

After completing this project, students can understand:

1. Real-time video processing using OpenCV.
2. Hand landmark detection using MediaPipe.
3. Euclidean distance calculation.
4. Numerical interpolation using NumPy.
5. Windows audio automation using Pycaw.
6. Real-time interaction between computer vision and operating system APIs.

## 📚 References

- OpenCV: https://opencv.org/
- MediaPipe: https://ai.google.dev/edge/mediapipe
- NumPy: https://numpy.org/doc/
- Pycaw: https://github.com/AndreMiras/pycaw
- Python: https://www.python.org/

---

**Developed using Python, OpenCV, MediaPipe, NumPy and Pycaw.**

*Exploring the possibilities of Computer Vision and Human-Computer Interaction.*