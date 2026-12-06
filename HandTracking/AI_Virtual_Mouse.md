# 🖱️ AI Virtual Mouse Using Computer Vision

A touchless mouse control system built using **Python, OpenCV, MediaPipe, and AutoPy**. This project uses real-time hand tracking and finger gestures to control the computer mouse through a webcam.

The goal is to explore how computer vision can make human-computer interaction more natural, accessible, and interactive.

## 🚀 Features

- **Real-Time Hand Tracking:** Detects and tracks hand landmarks using MediaPipe.
- **21 Hand Landmarks:** Identifies key points across the hand and fingers.
- **Gesture Recognition:** Detects which fingers are raised.
- **Cursor Movement:** Moves the mouse cursor using the index fingertip.
- **Frame Reduction:** Defines an active region to improve cursor control.
- **Coordinate Mapping:** Maps webcam coordinates to screen coordinates.
- **Cursor Smoothening:** Reduces unwanted cursor movement and jitter.
- **Mouse Clicking:** Uses the distance between the index and middle fingertips to detect a click gesture.
- **FPS Counter:** Displays real-time processing performance.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| NumPy | Coordinate interpolation |
| AutoPy | Mouse movement and clicking |

## 📁 Project Structure

```text
Virtual-Mouse/
│
├── HandTrackingModule.py
├── VirtualMouse.py
├── hand_landmarker.task
├── requirements.txt
└── README.md
```

### File Description

- **HandTrackingModule.py:** Handles hand detection, landmark extraction, finger recognition, distance calculation, and visualization.
- **VirtualMouse.py:** Implements gesture-based mouse movement and clicking.
- **hand_landmarker.task:** Pre-trained MediaPipe Hand Landmarker model.
- **requirements.txt:** Contains the required Python dependencies.

## ⚙️ How It Works

The project follows a computer vision pipeline to convert hand gestures into mouse actions.

### 1. Webcam Initialization

OpenCV captures live video from the webcam. Each frame is processed to identify hand movements.

### 2. Hand Detection

MediaPipe Hand Landmarker detects the hand and identifies 21 landmarks.

Each landmark provides normalized X, Y, and Z coordinates.

### 3. Finger Recognition

The system checks which fingers are raised using landmark positions.

The finger detection output follows this order:

- Thumb
- Index
- Middle
- Ring
- Pinky

A value of `1` represents an extended finger, while `0` represents a folded finger.

### 4. Gesture-Based Cursor Movement

The index fingertip is used as the cursor control point.

When only the index finger is raised, the system enters mouse movement mode.

### 5. Frame Reduction

An active region is created inside the webcam frame.

This reduces the effective movement area and helps users control the cursor more comfortably.

### 6. Coordinate Mapping

The webcam coordinates are mapped to the computer screen coordinates using NumPy interpolation.

This allows hand movements inside the active region to correspond to cursor movements across the screen.

### 7. Cursor Smoothening

A smoothening factor is applied to reduce sudden cursor movements.

Instead of directly using the latest detected position, the system gradually updates the cursor position using previous and current coordinates.

### 8. Gesture-Based Clicking

When both the index and middle fingers are raised, the system enters clicking mode.

It calculates the Euclidean distance between their fingertips.

When the distance falls below a defined threshold, the gesture is interpreted as a mouse click.

### 9. Performance Monitoring

The project calculates and displays Frames Per Second (FPS) to monitor real-time processing performance.

## 📦 Installation

### Prerequisites

- Python installed on your computer
- Working webcam
- Mouse and screen access permissions
- Compatible versions of MediaPipe and AutoPy

### Install Dependencies

Install the required packages listed in `requirements.txt`.

The main dependencies are:

- opencv-python
- mediapipe
- numpy
- autopy

### Download the MediaPipe Model

Download the official Hand Landmarker model file:

[MediaPipe Hand Landmarker Documentation](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)

Place `hand_landmarker.task` in the project directory.

### Run the Project

Launch the Virtual Mouse application using your Python environment.

Make sure the webcam is connected and accessible.

Press **Q** to exit the webcam window.

## 🎮 Gesture Controls

| Hand Gesture | Action |
|---|---|
| Only Index Finger Up | Move Mouse Cursor |
| Index + Middle Finger Up | Enter Clicking Mode |
| Bring Index and Middle Fingers Close | Trigger Mouse Click |

*Note: The clicking gesture should be implemented with a click threshold and debounce logic to prevent repeated clicks while fingers remain close.*

## 📚 Key Concepts Learned

This project explores several important concepts in Computer Vision and Python programming:

- Image acquisition using OpenCV
- Hand tracking using MediaPipe
- Landmark detection and coordinate systems
- Gesture recognition
- Image coordinate to screen coordinate mapping
- NumPy interpolation
- Euclidean distance calculation
- Cursor smoothening
- Real-time video processing
- FPS calculation
- Python classes and modular programming

## 🔮 Future Improvements

- Add double-click functionality.
- Add drag-and-drop support.
- Implement scroll gestures.
- Improve thumb detection for different hand orientations.
- Add gesture customization.
- Improve cursor calibration.
- Add more robust click detection and debounce logic.
- Explore voice commands alongside hand gestures.

## 🎯 Learning Objective

The main objective of this project is to understand how computer vision can be used to build real-world human-computer interaction applications.

It also demonstrates how individual concepts such as hand tracking, coordinate mapping, gesture recognition, and mouse automation can be combined into a single application.

## 👨‍💻 Author

**Mrinal Devnath**

B.Tech CSE (AI & ML) Student | Computer Vision & AI/ML Enthusiast

- GitHub: [Mrinal7862](https://github.com/Mrinal7862)

---

⭐ If you find this project useful for learning Computer Vision, consider giving the repository a star!

**Built with Python and Computer Vision.**