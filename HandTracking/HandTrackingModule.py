import cv2
import mediapipe as mp
import time
import math
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "hand_landmarker.task")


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
        modelPath=MODEL_PATH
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

    def findHands(self, img, draw=True, drawBox=False, flipType=True):

        # Flip image if required
        if flipType:
            img = cv2.flip(img, 1)

        # Convert BGR to RGB
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Convert image to MediaPipe format
        mpImage = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=imgRGB
        )

        # Generate timestamp
        self.timestamp = max(
            self.timestamp + 1,
            int(time.time() * 1000)
        )

        # Detect hands
        self.results = self.detector.detect_for_video(
            mpImage,
            self.timestamp
        )

        hands = []

        if self.results.hand_landmarks:

            for handNo, hand_landmarks in enumerate(self.results.hand_landmarks):

                h, w, _ = img.shape

                # Extract landmark coordinates
                lmList = []

                for id, lm in enumerate(hand_landmarks):
                    cx = int(lm.x * w)
                    cy = int(lm.y * h)

                    lmList.append([id, cx, cy, lm.z])

                # Calculate bounding box
                xList = [lm[1] for lm in lmList]
                yList = [lm[2] for lm in lmList]

                xMin, xMax = min(xList), max(xList)
                yMin, yMax = min(yList), max(yList)

                bbox = (
                    xMin,
                    yMin,
                    xMax - xMin,
                    yMax - yMin
                )

                # Calculate hand center
                cx = (xMin + xMax) // 2
                cy = (yMin + yMax) // 2

                # Get handedness classification
                handType = self.results.handedness[handNo][0].category_name

                # Create hand dictionary
                handInfo = {
                    "lmList": lmList,
                    "bbox": bbox,
                    "center": (cx, cy),
                    "type": handType
                }

                hands.append(handInfo)

                # Draw hand visualization
                if draw:
                    self.connectPoints(img, hand_landmarks)
                    self.drawLandmarks(img, hand_landmarks)
                    self.drawWrist(img, hand_landmarks)

                    if drawBox:
                        self.drawBox(img, hand_landmarks)

                    cv2.rectangle(
                        img,
                        (xMin - 10, yMin - 10),
                        (xMax + 10, yMax + 10),
                        self.dotColor,
                        1
                    )

        return hands, img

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

    def fingersUp(self, hand):

        # Accept either hand dictionary or hand index
        if isinstance(hand, dict):
            lmList = hand["lmList"]
            handType = hand["type"]

        else:
            lmList = self.findPosition(handNo=hand)
            if not lmList:
                return [0, 0, 0, 0, 0]

            handType = self.results.handedness[hand][0].category_name

        fingers = []

        # Thumb

        # Thumb detection (orientation independent)
        thumb_tip = lmList[4][1:3]
        thumb_ip = lmList[3][1:3]
        index_mcp = lmList[5][1:3]

        tip_dist = math.hypot(
            thumb_tip[0] - index_mcp[0],
            thumb_tip[1] - index_mcp[1]
        )

        ip_dist = math.hypot(
            thumb_ip[0] - index_mcp[0],
            thumb_ip[1] - index_mcp[1]
        )

        fingers.append(1 if tip_dist > ip_dist * 1.15 else 0)


        # Other four fingers
        tips = [8, 12, 16, 20]

        for tip in tips:
            if lmList[tip][2] < lmList[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    # Step 10: Calculate distance between two landmarks
    def findDistance(self, p1, p2, img, handNo=0, draw=True, hand2=None):

        # Get first hand landmarks
        if isinstance(p1, int) and isinstance(p2, int):
            lmList1 = self.findPosition(img, handNo=handNo)
            lmList2 = hand2["lmList"] if hand2 else lmList1

            if hand2 is None:
                id1, id2 = p1, p2
            else:
                id1, id2 = p1, p2

            if id1 >= len(lmList1) or id2 >= len(lmList2):
                return 0, img, []

            x1, y1 = lmList1[id1][1:3]
            x2, y2 = lmList2[id2][1:3]

        # Calculate distance
        length = math.hypot(x2 - x1, y2 - y1)

        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

        if draw:
            cv2.line(img, (x1, y1), (x2, y2), self.lineColor, 2)
            cv2.circle(img, (cx, cy), 5, self.dotColor, cv2.FILLED)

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
