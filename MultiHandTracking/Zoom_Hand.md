# Two-Hand Gesture Controlled Image Manipulation using OpenCV

A real-time computer vision project that allows users to control an image using two hands through hand tracking and gesture recognition.

The image behaves as if it is being held between the user's two index fingers. Moving the hands changes its position, increasing or decreasing the distance between the hands zooms the image in or out, and changing the angle between the hands rotates it.

## 1. Project Overview

This project uses **Python, OpenCV and MediaPipe-based hand tracking** to create a simple AR-style interaction.

The user raises both hands and extends their thumb and index finger. When the required gesture is detected on both hands, the program:

- Detects the index fingertips of both hands.
- Calculates the distance between the fingertips.
- Finds the midpoint between the two hands.
- Calculates the angle formed by the line joining the fingertips.
- Resizes and rotates the image according to hand movement.
- Places the transformed image at the midpoint between the hands.

## 2. Features

- Real-time two-hand tracking.
- Gesture-based activation.
- Dynamic image positioning.
- Distance-based image scaling.
- Angle-based image rotation.
- Midpoint-based image placement.
- Image overlay using masking and bitwise operations.
- Real-time webcam interaction.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Image processing and webcam handling |
| MediaPipe | Hand landmark detection |
| NumPy | Image and matrix operations |
| Math | Geometrical calculations |

## 4. Project Structure

```text
Two-Hand-Image-Manipulation/
│
├── HandTracking/
│   ├── HandTrackingModule.py
│
├── TwoHandTracking.py
├── zoomHand.py
├── ded_meme.jpg
├── README.md
└── requirements.txt
```

**File descriptions:**

- `HandTrackingModule.py`: Detects hands and extracts hand landmarks.
- `TwoHandTracking.py`: Handles two-hand gesture recognition and calculates distance, midpoint and angle.
- `zoomHand.py`: Runs the webcam, transforms the image and displays the output.
- `ded_meme.jpg`: Image used for the manipulation.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/Two-Hand-Image-Manipulation.git

cd Two-Hand-Image-Manipulation
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install opencv-python mediapipe numpy
```

If your hand tracking module uses additional packages, install those as well.

### Step 4: Run the project

```bash
python zoomHand.py
```

Press `q` to exit the webcam window.

---

# 6. How the Project Works

The project can be divided into five major stages.

### Stage 1: Hand Detection

The webcam captures frames continuously.

Each frame is passed to the hand detection module, which detects up to two hands and extracts their landmarks.

MediaPipe provides 21 landmarks for each detected hand.

We use landmark number **8**, which represents the index fingertip.

<image src="https://developers.google.com/static/mediapipe/images/solutions/hand-landmarks.png" alt="MediaPipe hand landmarks" />

### Stage 2: Gesture Recognition

The program checks whether both hands have the required finger configuration.

```python
fingers1 = detector.fingersUp(hand1)
fingers2 = detector.fingersUp(hand2)

if fingers1 == [1, 1, 0, 0, 0] and fingers2 == [1, 1, 0, 0, 0]:
    active = True
```

The finger array represents:

```text
[Thumb, Index, Middle, Ring, Pinky]
```

Here:

- `1` means the finger is detected as extended.
- `0` means the finger is detected as folded.

The gesture activates image manipulation only when both hands satisfy the condition.

### Stage 3: Distance Calculation

The distance between the two index fingertips determines the image scale.

Let the two fingertip coordinates be:

\[
P_1=(x_1,y_1)
\]

\[
P_2=(x_2,y_2)
\]

Using the Euclidean distance formula:

\[
D=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

The calculated distance is used to control zoom.

In the implementation, the hand tracking module's `findDistance()` method returns this distance.

### Stage 4: Midpoint Calculation

The image should remain between the two hands.

Therefore, we calculate the midpoint of both index fingertips.

The midpoint formula is:

\[
C_x=\frac{x_1+x_2}{2}
\]

\[
C_y=\frac{y_1+y_2}{2}
\]

Hence:

\[
C=(C_x,C_y)
\]

This midpoint becomes the center position of the image.

Whenever the user moves their hands, the midpoint changes and the image follows them.

### Stage 5: Angle Calculation

The angle between the two fingertips determines the image's rotation.

Using the coordinates of both fingertips:

\[
\Delta x=x_2-x_1
\]

\[
\Delta y=y_2-y_1
\]

The angle is calculated using the inverse tangent function:

\[
\theta=\tan^{-1}\left(\frac{\Delta y}{\Delta x}\right)
\]

In Python, we use `atan2()` because it handles different coordinate directions and avoids division-by-zero problems.

```python
angle = math.degrees(
    math.atan2(y2 - y1, x2 - x1)
)
```

The result is converted from radians to degrees.

The two points are ordered from left to right before calculating the angle. This helps avoid sudden 180-degree changes caused by swapping the hand order.

---

# 7. Mathematical Concepts Used

This project combines several mathematical concepts from geometry and linear algebra.

## A. Euclidean Distance

Used to calculate the distance between two fingertips.

\[
D=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

**Application:** Controls the zoom level of the image.

## B. Midpoint Formula

Used to find the center between the two fingertips.

\[
C=\left(
\frac{x_1+x_2}{2},
\frac{y_1+y_2}{2}
\right)
\]

**Application:** Determines where the image should be placed.

## C. Trigonometry

Used to calculate the angle formed by the line joining both fingertips.

\[
\theta=\operatorname{atan2}(\Delta y,\Delta x)
\]

**Application:** Controls the rotation of the image.

## D. Scaling Transformation

Scaling changes the dimensions of an image.

For an original image with width \(W\) and height \(H\):

\[
W'=W\times S
\]

\[
H'=H\times S
\]

Where \(S\) represents the scaling factor.

In the implementation:

```python
scale = max(0.5, min(2.0, length / 200))
```

This means:

- Minimum scale = `0.5`
- Maximum scale = `2.0`
- Reference distance = `200` pixels

The scale is restricted to prevent the image from becoming excessively small or large.

## E. Rotation Transformation

An image can be rotated using a 2D rotation matrix.

The mathematical rotation matrix is:

\[
R(\theta)=
\begin{bmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{bmatrix}
\]

For a point \((x,y)\), its rotated coordinates are:

\[
\begin{bmatrix}
x'\\
y'
\end{bmatrix}
=
R(\theta)
\begin{bmatrix}
x\\
y
\end{bmatrix}
\]

OpenCV provides the `getRotationMatrix2D()` function to create the affine transformation matrix.

```python
matrix = cv2.getRotationMatrix2D(
    (new_w / 2, new_h / 2),
    angle,
    1
)
```

The image is then transformed using:

```python
rotated = cv2.warpAffine(
    resized,
    matrix,
    (bound_w, bound_h)
)
```

The expanded dimensions help prevent the rotated image from being clipped.

## F. Affine Transformation

An affine transformation combines rotation, translation and scaling.

Its general mathematical form is:

\[
\begin{bmatrix}
x'\\
y'\\
1
\end{bmatrix}
=
\begin{bmatrix}
a&b&t_x\\
c&d&t_y\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
x\\
y\\
1
\end{bmatrix}
\]

In this project:

- Scaling changes the image dimensions.
- Rotation changes its orientation.
- Translation positions the image around the midpoint.

This allows the image to follow the user's hand movements.

---

# 8. Image Masking and Overlay Logic

Simply placing a rotated image over the webcam frame would create unwanted black or empty corners.

To solve this, the project uses a mask and bitwise operations.

### Step 1: Create a mask

```python
mask = 255 * (
    cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY) >= 0
).astype("uint8")
```

The mask represents the original rectangular image area.

### Step 2: Rotate the mask

```python
rotated_mask = cv2.warpAffine(
    mask,
    matrix,
    (bound_w, bound_h),
    flags=cv2.INTER_NEAREST,
    borderMode=cv2.BORDER_CONSTANT,
    borderValue=0
)
```

The newly created empty corners receive a mask value of zero.

### Step 3: Extract the foreground

```python
foreground = cv2.bitwise_and(
    image_roi,
    image_roi,
    mask=mask_roi
)
```

This extracts the valid image region.

### Step 4: Extract the background

```python
background_mask = cv2.bitwise_not(mask_roi)

background_part = cv2.bitwise_and(
    background,
    background,
    mask=background_mask
)
```

This preserves the webcam frame outside the image.

### Step 5: Combine foreground and background

```python
img[y1:y2, x1:x2] = cv2.add(
    foreground,
    background_part
)
```

The final output contains the transformed image without covering the surrounding webcam frame.

**Important:** This masking technique removes the empty corners created during rotation. It does not remove a black background that already exists inside the original image.

---

# 9. Complete Working Pipeline

The complete processing pipeline is:

```text
             Webcam Input
                  |
                  v
            Capture Frame
                  |
                  v
          Detect Both Hands
                  |
                  v
          Extract 21 Landmarks
                  |
                  v
        Check Required Gesture
                  |
          +-------+-------+
          |               |
        False            True
          |               |
          v               v
       No Overlay    Extract Index Tips
                          |
             +------------+------------+
             |            |            |
             v            v            v
          Distance      Midpoint      Angle
             |            |            |
             v            v            v
           Zoom        Position      Rotation
             |            |            |
             +------------+------------+
                          |
                          v
                Resize and Rotate Image
                          |
                          v
                  Create Image Mask
                          |
                          v
                 Overlay on Webcam
                          |
                          v
                    Display Frame
                          |
                          v
                   Next Frame
```

# 10. Possible Future Improvements

- Smooth zoom transitions to reduce sudden size changes.
- Smooth rotation to avoid jitter.
- Support multiple images.
- Allow users to change images using hand gestures.
- Add transparent PNG support.
- Add object detection and background removal.
- Implement pinch-to-grab and release gestures.
- Build a complete augmented reality interaction system.

# 11. Learning Outcomes

Through this project, the following concepts are explored:

- Real-time computer vision.
- Hand landmark detection.
- Gesture recognition.
- Coordinate geometry.
- Euclidean distance.
- Midpoint calculation.
- Trigonometry and angle calculation.
- Image scaling and rotation.
- Affine transformations.
- Image masking and bitwise operations.
- Real-time webcam processing.

---

## Author

**Mrinal Devnath**

B.Tech CSE (AI & ML)

GitHub: [Mrinal7862](https://github.com/Mrinal7862)

---

*This project is an exploration of gesture-based image manipulation using computer vision and mathematical transformations.*