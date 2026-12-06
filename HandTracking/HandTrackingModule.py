import cv2
import mediapipe as mp
import time
import math
import numpy as np


class handDetector:

    # Step 1: Define hand skeleton connections
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

    # Step 2: Initialize the hand detector
    def __init__(
        self,
        mode=False,
        max_hands=2,
        detectionCon=0.5,
        trackCon=0.5,
        modelPath="hand_landmarker.task"
    ):

        self.maxHands = max_hands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        # Initialize MediaPipe Tasks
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

        self.detector = HandLandmarker.create_from_options(options)

        self.results = None
        self.timestamp = 0

        # FPS variables
        self.pTime = 0
        self.cTime = 0

        # Drawing colors (BGR format)
        self.lineColor = (255, 255, 255)
        self.dotColor = (255, 0, 255)
        self.wristColor = (255, 0, 255)

        # Drawing settings
        self.lineThickness = 1
        self.dotRadius = 2
        self.wristRadius = 4

    # Step 3: Detect hands from the input image
    def findHands(self, img, draw=True, drawBox=False):

        # Convert BGR image to RGB
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Convert image into MediaPipe format
        mpImage = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=imgRGB
        )

        # Generate increasing timestamp in milliseconds
        self.timestamp = max(
            self.timestamp + 1,
            int(time.time() * 1000)
        )

        # Perform hand detection
        self.results = self.detector.detect_for_video(
            mpImage,
            self.timestamp
        )

        # Check if hands are detected
        if self.results.hand_landmarks:

            for hand_landmarks in self.results.hand_landmarks:

                if draw:

                    # Draw hand skeleton
                    self.connectPoints(img, hand_landmarks)

                    # Draw landmark points
                    self.drawLandmarks(img, hand_landmarks)

                    # Highlight wrist
                    self.drawWrist(img, hand_landmarks)

                    # Draw bounding box if enabled
                    if drawBox:
                        self.drawBox(img, hand_landmarks)

        return img

    # Step 4: Draw hand skeleton connections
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

    # Step 5: Draw all 21 hand landmarks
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

    # Step 6: Highlight the wrist (landmark 0)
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

    # Step 7: Draw a bounding box around the hand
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

    # Step 8: Extract hand landmark coordinates
    def findPosition(self, img, handNo=0):

        lmList = []

        if self.results and self.results.hand_landmarks:

            if 0 <= handNo < len(self.results.hand_landmarks):

                hand = self.results.hand_landmarks[handNo]
                h, w, _ = img.shape

                for id, landmark in enumerate(hand):

                    # Convert normalized coordinates into pixels
                    cx = int(landmark.x * w)
                    cy = int(landmark.y * h)

                    lmList.append([
                        id,
                        cx,
                        cy,
                        landmark.z
                    ])

        return lmList

    # Step 9: Detect which fingers are up
    def fingersUp(self, handNo=0):

        fingers = []

        if not self.results or not self.results.hand_landmarks:
            return fingers

        if not (0 <= handNo < len(self.results.hand_landmarks)):
            return fingers

        lmList = self.results.hand_landmarks[handNo]

        # Detect thumb using X coordinates
        if lmList[4].x > lmList[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Detect other fingers using Y coordinates
        tipIds = [8, 12, 16, 20]

        for tipId in tipIds:

            # Compare fingertip with its PIP joint
            if lmList[tipId].y < lmList[tipId - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    # Step 10: Calculate distance between two landmarks
    def findDistance(self, p1, p2, img=None, handNo=0, draw=True):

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

            cv2.line(
                img,
                (x1, y1),
                (x2, y2),
                (255, 255, 255),
                2,
                cv2.LINE_AA
            )

            cv2.circle(img, (x1, y1), 5, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 5, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (cx, cy), 6, (255, 0, 255), cv2.FILLED, cv2.LINE_AA)

        return length, img, [x1, y1, x2, y2, cx, cy]

    # Step 11: Calculate and display FPS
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

    # Step 12: Release MediaPipe resources
    def close(self):
        self.detector.close()
