
import cv2
import mediapipe as mp
import time
import math
import numpy as np


class handDetector:

    # ==========================================================
    # STEP 1: DEFINE HAND SKELETON CONNECTIONS
    # ==========================================================
    # MediaPipe detects 21 landmarks on a hand.
    # These pairs define which landmarks should be connected
    # to visualize the hand skeleton.

    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

    # ==========================================================
    # STEP 2: INITIALIZE THE HAND DETECTOR
    # ==========================================================
    # This constructor initializes MediaPipe Hand Landmarker.
    # It also stores configuration settings and drawing styles.

    def __init__(
        self,
        mode=False,
        max_hands=2,
        detectionCon=0.5,
        trackCon=0.5,
        modelPath="hand_landmarker.task"
    ):

        # Store configuration parameters
        self.maxHands = max_hands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        # Initialize MediaPipe Tasks components
        BaseOptions = mp.tasks.BaseOptions
        HandLandmarker = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        # Configure the hand detection model
        options = HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path=modelPath
            ),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=self.maxHands,
            min_hand_detection_confidence=self.detectionCon,
            min_hand_presence_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        # Create the MediaPipe detector
        self.detector = HandLandmarker.create_from_options(options)

        # Store detection results
        self.results = None

        # VIDEO mode requires increasing timestamps
        self.timestamp = 0

        # Variables for FPS calculation
        self.pTime = 0
        self.cTime = 0

        # Visualization colors (BGR format)
        self.lineColor = (255, 255, 255)   # White
        self.dotColor = (255, 0, 255)      # Purple
        self.wristColor = (255, 0, 255)    # Purple

        # Drawing settings
        self.lineThickness = 1
        self.dotRadius = 2
        self.wristRadius = 4

    # ==========================================================
    # STEP 3: DETECT HANDS
    # ==========================================================
    # Input: Webcam frame
    # Output: Frame with hand visualization
    #
    # This function:
    # 1. Converts BGR image to RGB.
    # 2. Converts the image into MediaPipe format.
    # 3. Detects hands using MediaPipe.
    # 4. Draws landmarks and skeleton connections.

    def findHands(
        self,
        img,
        draw=True,
        drawBox=False,
        drawLabel=True
    ):

        # OpenCV uses BGR, MediaPipe expects RGB
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Convert image to MediaPipe format
        mpImage = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=imgRGB
        )

        # Generate an increasing timestamp in milliseconds
        self.timestamp = max(
            self.timestamp + 1,
            int(time.time() * 1000)
        )

        # Run hand detection
        self.results = self.detector.detect_for_video(
            mpImage,
            self.timestamp
        )

        # Check whether any hand was detected
        if self.results.hand_landmarks:

            for handNo, hand_landmarks in enumerate(
                self.results.hand_landmarks
            ):

                if draw:

                    # Draw hand skeleton
                    self.connectPoints(img, hand_landmarks)

                    # Draw landmark points
                    self.drawLandmarks(img, hand_landmarks)

                    # Highlight wrist
                    self.drawWrist(img, hand_landmarks)

                    # Optional bounding box
                    if drawBox:
                        self.drawBox(img, hand_landmarks)

                    # Optional handedness label
                    if drawLabel:
                        self.drawLabel(img, handNo)

        return img

    # ==========================================================
    # STEP 4: DRAW HAND SKELETON CONNECTIONS
    # ==========================================================
    # Connects important hand landmarks using OpenCV lines.

    def connectPoints(self, img, hand_landmarks):

        h, w, _ = img.shape

        for start_id, end_id in self.HAND_CONNECTIONS:

            start = hand_landmarks[start_id]
            end = hand_landmarks[end_id]

            # Convert normalized coordinates into pixels
            x1 = int(start.x * w)
            y1 = int(start.y * h)

            x2 = int(end.x * w)
            y2 = int(end.y * h)

            cv2.line(
                img,
                (x1, y1),
                (x2, y2),
                self.lineColor,
                self.lineThickness,
                cv2.LINE_AA
            )

    # ==========================================================
    # STEP 5: DRAW LANDMARK POINTS
    # ==========================================================
    # Draws a small circle at each of the 21 hand landmarks.

    def drawLandmarks(self, img, hand_landmarks):

        h, w, _ = img.shape

        for landmark in hand_landmarks:

            cx = int(landmark.x * w)
            cy = int(landmark.y * h)

            cv2.circle(
                img,
                (cx, cy),
                self.dotRadius,
                self.dotColor,
                cv2.FILLED,
                cv2.LINE_AA
            )

    # ==========================================================
    # STEP 6: HIGHLIGHT THE WRIST
    # ==========================================================
    # Landmark 0 represents the wrist.

    def drawWrist(self, img, hand_landmarks):

        h, w, _ = img.shape

        wrist = hand_landmarks[0]

        cx = int(wrist.x * w)
        cy = int(wrist.y * h)

        cv2.circle(
            img,
            (cx, cy),
            self.wristRadius,
            self.wristColor,
            cv2.FILLED,
            cv2.LINE_AA
        )

    # ==========================================================
    # STEP 7: DISPLAY HAND LABEL
    # ==========================================================
    # Uses MediaPipe handedness classification to identify
    # whether the detected hand is Left or Right.

    def drawLabel(self, img, handNo):

        if self.results and self.results.handedness:

            handedness = self.results.handedness[handNo][0]

            label = handedness.category_name

            h, w, _ = img.shape

            landmarks = self.results.hand_landmarks[handNo]

            # Find the top-left position of the hand
            x = int(min(lm.x for lm in landmarks) * w)
            y = int(min(lm.y for lm in landmarks) * h) - 15

            cv2.putText(
                img,
                label,
                (x, max(y, 25)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                self.dotColor,
                2,
                cv2.LINE_AA
            )

    # ==========================================================
    # STEP 8: DRAW HAND BOUNDING BOX
    # ==========================================================
    # Finds the minimum and maximum X/Y coordinates
    # and creates a rectangle around the detected hand.

    def drawBox(self, img, hand_landmarks):

        h, w, _ = img.shape

        xList = [int(lm.x * w) for lm in hand_landmarks]
        yList = [int(lm.y * h) for lm in hand_landmarks]

        xMin, xMax = min(xList), max(xList)
        yMin, yMax = min(yList), max(yList)

        cv2.rectangle(
            img,
            (xMin - 10, yMin - 10),
            (xMax + 10, yMax + 10),
            self.dotColor,
            1
        )

    # ==========================================================
    # STEP 9: EXTRACT HAND LANDMARK COORDINATES
    # ==========================================================
    # Returns a list containing:
    # [Landmark ID, X-coordinate, Y-coordinate, Z-coordinate]
    #
    # Example:
    # [8, 320, 150, -0.02]
    #
    # Landmark 8 = Index finger tip.

    def findPosition(self, img, handNo=0):

        lmList = []

        if self.results and self.results.hand_landmarks:

            if 0 <= handNo < len(self.results.hand_landmarks):

                hand = self.results.hand_landmarks[handNo]

                h, w, _ = img.shape

                for id, landmark in enumerate(hand):

                    # Convert normalized coordinates to pixels
                    cx = int(landmark.x * w)
                    cy = int(landmark.y * h)

                    lmList.append([
                        id,
                        cx,
                        cy,
                        landmark.z
                    ])

        return lmList

    # ==========================================================
    # STEP 10: DETECT WHICH FINGERS ARE UP
    # ==========================================================
    # Returns a list of 0s and 1s.
    #
    # 1 = Finger is UP
    # 0 = Finger is DOWN
    #
    # Output order:
    # [Thumb, Index, Middle, Ring, Pinky]

    def fingersUp(self, handNo=0):

        fingers = []

        if not self.results or not self.results.hand_landmarks:
            return fingers

        if not (0 <= handNo < len(self.results.hand_landmarks)):
            return fingers

        lmList = self.results.hand_landmarks[handNo]

        # Thumb detection using X coordinates
        # This basic comparison assumes a suitable palm orientation
        if lmList[4].x > lmList[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Finger detection using Y coordinates
        tipIds = [8, 12, 16, 20]

        for tipId in tipIds:

            # Compare fingertip with its PIP joint
            if lmList[tipId].y < lmList[tipId - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    # ==========================================================
    # STEP 11: CALCULATE DISTANCE BETWEEN TWO LANDMARKS
    # ==========================================================
    # Uses Euclidean distance to calculate the distance
    # between two selected landmarks.
    #
    # Also calculates their midpoint and optionally
    # visualizes both points and the connecting line.

    def findDistance(
        self,
        p1,
        p2,
        img=None,
        handNo=0,
        draw=True
    ):

        if img is None:
            return 0, None, img

        lmList = self.findPosition(img, handNo)

        if not lmList:
            return 0, None, img

        if not (0 <= p1 < len(lmList) and 0 <= p2 < len(lmList)):
            return 0, None, img

        # Extract X and Y coordinates
        x1, y1 = lmList[p1][1], lmList[p1][2]
        x2, y2 = lmList[p2][1], lmList[p2][2]

        # Calculate Euclidean distance
        length = math.hypot(x2 - x1, y2 - y1)

        # Calculate midpoint
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        if draw:

            # Connect both landmarks
            cv2.line(
                img,
                (x1, y1),
                (x2, y2),
                (255, 255, 255),
                2,
                cv2.LINE_AA
            )

            # Highlight first point
            cv2.circle(
                img,
                (x1, y1),
                5,
                (255, 0, 255),
                cv2.FILLED
            )

            # Highlight second point
            cv2.circle(
                img,
                (x2, y2),
                5,
                (255, 0, 255),
                cv2.FILLED
            )

            # Highlight midpoint
            cv2.circle(
                img,
                (cx, cy),
                6,
                (255, 0, 255),
                cv2.FILLED,
                cv2.LINE_AA
            )

        return length, (cx, cy), img

    # ==========================================================
    # STEP 12: CALCULATE AND DISPLAY FPS
    # ==========================================================
    # FPS = Frames Per Second
    # Measures how many frames are processed per second.

    def findFPS(self, img):

        self.cTime = time.time()

        fps = (
            1 / (self.cTime - self.pTime)
            if self.pTime else 0
        )

        self.pTime = self.cTime

        cv2.putText(
            img,
            f"FPS: {int(fps)}",
            (10, 40),
            cv2.FONT_HERSHEY_PLAIN,
            2,
            self.dotColor,
            2,
            cv2.LINE_AA
        )

        return fps

    # ==========================================================
    # STEP 13: RELEASE MEDIA PIPE RESOURCES
    # ==========================================================
    # Call this method when the application exits.

    def close(self):

        self.detector.close()
