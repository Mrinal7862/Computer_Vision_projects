
import cv2
import mediapipe as mp
import time
import math
import numpy as np


class handDetector:

    # Hand skeleton connections
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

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

        # MediaPipe Tasks initialization
        BaseOptions = mp.tasks.BaseOptions
        HandLandmarker = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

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

        self.pTime = 0
        self.cTime = 0

        # Visualization colors (BGR)
        self.lineColor = (255, 255, 255)  # White
        self.dotColor = (255, 0, 255)  # Purple
        self.wristColor = (255, 0, 255)  # Purple

        # Drawing settings
        self.lineThickness = 1
        self.dotRadius = 2
        self.wristRadius = 4

    # Detect hands
    def findHands(
        self,
        img,
        draw=True,
        drawBox=False,
        drawLabel=True
    ):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        mpImage = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=imgRGB
        )

        # VIDEO mode requires increasing timestamps in milliseconds
        self.timestamp = max(
            self.timestamp + 1,
            int(time.time() * 1000)
        )

        self.results = self.detector.detect_for_video(
            mpImage,
            self.timestamp
        )

        if self.results.hand_landmarks:

            for handNo, hand_landmarks in enumerate(
                self.results.hand_landmarks
            ):

                if draw:

                    # Draw white skeleton
                    self.connectPoints(img, hand_landmarks)

                    # Draw purple neon dots
                    self.drawLandmarks(img, hand_landmarks)

                    # Highlight wrist
                    self.drawWrist(img, hand_landmarks)


                    # Optional bounding box
                    if drawBox:
                        self.drawBox(img, hand_landmarks)

        return img

    # Draw skeleton connections
    def connectPoints(self, img, hand_landmarks):

        h, w, _ = img.shape

        for start_id, end_id in self.HAND_CONNECTIONS:

            start = hand_landmarks[start_id]
            end = hand_landmarks[end_id]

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

    # Draw purple neon landmarks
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

    # Highlight wrist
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
    # Display hand label
    def drawLabel(self, img, handNo):

        if self.results and self.results.handedness:

            handedness = self.results.handedness[handNo][0]

            label = handedness.category_name

            h, w, _ = img.shape

            landmarks = self.results.hand_landmarks[handNo]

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

    # Draw bounding box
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

    # Get landmark positions
    def findPosition(self, img, handNo=0):

        lmList = []

        if self.results and self.results.hand_landmarks:

            if 0 <= handNo < len(self.results.hand_landmarks):

                hand = self.results.hand_landmarks[handNo]

                h, w, _ = img.shape

                for id, landmark in enumerate(hand):

                    cx = int(landmark.x * w)
                    cy = int(landmark.y * h)

                    lmList.append([
                        id,
                        cx,
                        cy,
                        landmark.z
                    ])

        return lmList

    # Calculate distance between two landmarks

    # Calculate distance between two landmarks

    # Calculate distance between two landmarks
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

        # Get coordinates of both points
        x1, y1 = lmList[p1][1], lmList[p1][2]
        x2, y2 = lmList[p2][1], lmList[p2][2]

        # Calculate Euclidean distance
        length = math.hypot(x2 - x1, y2 - y1)

        # Calculate midpoint
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        if draw:
            # Connect both points
            cv2.line(
                img,
                (x1, y1),
                (x2, y2),
                (255, 255, 255),
                2,
                cv2.LINE_AA
            )

            # First point
            cv2.circle(
                img,
                (x1, y1),
                5,
                (255, 0, 255),
                cv2.FILLED
            )

            # Second point
            cv2.circle(
                img,
                (x2, y2),
                5,
                (255, 0, 255),
                cv2.FILLED
            )

            # Midpoint circle
            cv2.circle(
                img,
                (cx, cy),
                6,
                (255, 0, 255),
                cv2.FILLED,
                cv2.LINE_AA
            )

            # Display distance
            # cv2.putText(
            #     img,
            #     f"{int(length)} px",
            #     (cx + 10, cy - 10),
            #     cv2.FONT_HERSHEY_PLAIN,
            #     1.5,
            #     (255, 0, 255),
            #     2
            # )

        return length, (cx, cy), img

    # Calculate FPS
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

    # Close MediaPipe detector
    def close(self):

        self.detector.close()
