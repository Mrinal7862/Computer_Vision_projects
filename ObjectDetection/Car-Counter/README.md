# 🚗 Vehicle Detection, Tracking & Counting using YOLO and SORT

An educational Computer Vision project that demonstrates how object detection, multi-object tracking, and virtual line counting work together.

This project uses **YOLO26 for vehicle detection** and **SORT (Simple Online and Realtime Tracking) for multi-object tracking**.

The goal is not just to build a vehicle-counting system, but also to help students understand the underlying Computer Vision concepts and learn how tracking algorithms work.

---

## 📚 What Will You Learn?

By exploring this project, you will learn:

- Difference between Object Detection and Object Tracking
- How YOLO detects objects in video frames
- What is Multi-Object Tracking (MOT)?
- How SORT assigns unique IDs to objects
- How Kalman Filters predict object positions
- What is Intersection over Union (IoU)?
- How the Hungarian Algorithm matches detections with existing tracks
- How virtual line crossing is used for vehicle counting
- How to combine multiple Computer Vision components into one application

## 🖥️ Project Demo

<!-- Add your project demo GIF or video link here -->

![Project Demo](docs/assets/demo.gif)

*Replace this placeholder with your actual project demonstration.*

## 🧠 Understanding the Project

Before looking at the code, understand the two main components.

### 1. Object Detection — YOLO

Object detection identifies objects in an image and returns:

- Bounding box coordinates
- Object class
- Confidence score

For example, YOLO may detect a car and return:

```python
[x1, y1, x2, y2, confidence]
```

YOLO answers:

**"What objects are present in this frame, and where are they?"**

### 2. Object Tracking — SORT

Object tracking maintains the identity of detected objects across multiple video frames.

For example:

| Frame | Detection | Tracking ID |
|---|---|---|
| 1 | Car | 1 |
| 2 | Car | 1 |
| 3 | Car | 1 |
| 4 | Car | 1 |

Even though the same car appears in different frames, SORT attempts to maintain the same tracking ID.

SORT answers:

**"Is this the same object that I detected in the previous frame?"**

## ⚙️ How Does SORT Work?

SORT stands for **Simple Online and Realtime Tracking**.

It is a tracking-by-detection algorithm that combines motion prediction and data association.

Its main components are:

1. Kalman Filter
2. Bounding Box Prediction
3. Intersection over Union (IoU)
4. Hungarian Algorithm
5. Track Management

### SORT Algorithm Pipeline

```text
Current Video Frame
        |
        v
   Object Detector
       (YOLO)
        |
        v
  Bounding Box Detections
        |
        v
   Kalman Prediction
        |
        v
   Calculate IoU
        |
        v
 Hungarian Assignment
        |
        v
 Update Existing Tracks
        |
        v
 Create New Tracks
        |
        v
 Remove Expired Tracks
        |
        v
 Return Tracking IDs
```

### 1. Kalman Filter

The Kalman Filter predicts the future position of an object based on its previous state.

For example:

If a car is moving towards the right, the Kalman Filter estimates where the car is likely to appear in the next frame.

SORT represents the object state using:

```text
[x, y, s, r, vx, vy, vs]
```

Where:

- x = Centre X coordinate
- y = Centre Y coordinate
- s = Bounding box area
- r = Aspect ratio
- vx = Horizontal velocity
- vy = Vertical velocity
- vs = Change in bounding box area

### 2. Intersection over Union (IoU)

IoU measures the overlap between two bounding boxes.

It is used to estimate how closely a new detection matches an existing predicted track.

Formula:

```text
IoU = Area of Intersection / Area of Union
```

A higher IoU indicates greater overlap.

### 3. Hungarian Algorithm

When multiple objects are present, the tracker needs to associate detections with existing tracks.

The Hungarian Algorithm solves this assignment problem.

SORT uses an IoU-based cost matrix to determine the best matching between predicted bounding boxes and new detections.

### 4. Track Management

SORT maintains trackers across video frames.

Important parameters:

| Parameter | Meaning |
|---|---|
| max_age | Maximum number of frames a tracker can remain without an update |
| min_hits | Number of successful detections required before a track is reported |
| iou_threshold | Minimum IoU required for a valid association |

---

## 🔍 Project Workflow

1. Read video frames using OpenCV.
2. Pass each frame to YOLO.
3. Filter the required vehicle classes.
4. Convert detections into the format expected by SORT.
5. Pass detections to the tracker.
6. Retrieve bounding boxes and tracking IDs.
7. Check whether tracked vehicles cross the virtual counting line.
8. Update and display the total vehicle count.

## 📂 Project Structure

```text
Vehicle-Detection-Tracking/
│
├── Main.py
├── sort.py
├── coco.names
│
├── Yolo_Weights/
│   └── yolo26n.pt
│
├── Videos/
│   └── cars.mp4
│
├── docs/
│   ├── SORT_EXPLAINED.md
│   ├── KALMAN_FILTER.md
│   ├── IOU_AND_HUNGARIAN.md
│   └── assets/
│       └── demo.gif
│
├── mask.png
├── graphics.png
├── requirements.txt
└── README.md
```

## 🛠️ Technologies Used

- Python
- Ultralytics YOLO26
- OpenCV
- NumPy
- SORT
- FilterPy
- SciPy
- CVZone

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Vehicle-Detection-Tracking
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Model

Place `yolo26n.pt` inside the `Yolo_Weights` folder.

### 5. Run the Project

```bash
python Main.py
```

## 🎯 Applications

- Smart Parking
- Traffic Monitoring
- Vehicle Flow Analysis
- Road Traffic Surveys
- Entrance and Exit Monitoring
- Intelligent Transportation Systems

## 🧪 Learning Exercises

Try these exercises to understand the algorithm better:

- [ ] Change the IoU threshold and observe the tracking results.
- [ ] Change `max_age` and observe how long missing tracks remain alive.
- [ ] Change `min_hits` and observe when IDs become visible.
- [ ] Try tracking pedestrians instead of vehicles.
- [ ] Compare SORT with ByteTrack.
- [ ] Implement direction-wise vehicle counting.
- [ ] Export vehicle counts to a CSV file.
- [ ] Test the system with videos containing occlusion.

## ⚠️ Limitations of SORT

- SORT does not use visual appearance features to identify objects.
- Heavy occlusion can cause ID switches.
- A tracker may lose an object's identity when it disappears for too long.
- Performance depends significantly on detector quality.
- Tracking accuracy can be affected by camera movement and poor detections.

## 📖 References & Credits

### Original SORT Implementation

This project uses the SORT implementation by Alex Bewley.

- Source Code: https://github.com/abewley/sort/blob/master/sort.py
- Original Repository: https://github.com/abewley/sort
- Research Paper: https://arxiv.org/abs/1602.00763

**Important:** The original SORT implementation is released under the GNU General Public License v3.0 (GPL-3.0). Retain the original copyright and license notices when redistributing it, and review the license obligations before distributing a derivative project.

### Author

**Mrinal Devnath**

B.Tech CSE (AI & ML)

GitHub: https://github.com/Mrinal7862

LinkedIn: https://www.linkedin.com/in/mrinal-devnath/

---

⭐ If this project helps you understand Computer Vision, consider giving the repository a star!

**Built for learning, experimentation, and teaching Computer Vision.**