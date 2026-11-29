
import cv2
import mediapipe as mp
import time
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarksConnections


class handDetector():
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

    def __init__(self,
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

        # Configure model
        options = HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path="hand_landmarker.task"
            ),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=self.maxHands,
            min_hand_detection_confidence=self.detectionCon,
            min_hand_presence_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        # Create detector
        self.detector = HandLandmarker.create_from_options(options)

        self.results = None
        self.timestamp = 0

        self.pTime = 0
        self.cTime = 0

    def  findHands(self, img, draw=True):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        mpImage = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data = imgRGB
        )
        self.timestamp += 1

        self.results = self.detector.detect_for_video(
            mpImage,
            self.timestamp,
        )

        if self.results.hand_landmarks:
            for hand_landmarks in self.results.hand_landmarks:
                if draw:
                    self.connectPoints(img, hand_landmarks)

                    h, w, c = img.shape
                    for landmark in hand_landmarks:
                        cx = int(landmark.x * w)
                        cy = int(landmark.y * h)

                        cv2.circle(
                            img,
                            (cx, cy),
                            5,
                            (255, 0, 255),
                            cv2.FILLED
                        )

                        #Highlight Wrist
                        wrist = hand_landmarks[0]
                        cx = int(wrist.x * w)
                        cy = int(wrist.y * h)

                        cv2.circle(
                            img,
                            (cx, cy),
                            5,
                            (255, 255, 0),
                            cv2.FILLED
                        )
        return img

    def connectPoints(self, img, hand_landmarks):
        h, w, c = img.shape

        for start_id, end_id, in self.HAND_CONNECTIONS:
            start = hand_landmarks[start_id]
            end = hand_landmarks[end_id]

            x1, y1 = int(start.x * w), int(start.y * h)
            x2, y2 = int(end.x * w), int(end.y * h)

            cv2.line(img,
                     (x1, y1),
                     (x2, y2),
                     (0, 0, 255),
                     2
                     )

    def findPosition(self, img, handNo=0):

        lmList = []

        if self.results and self.results.hand_landmarks:

            if handNo < len(self.results.hand_landmarks):

                hand = self.results.hand_landmarks[handNo]

                h, w, c = img.shape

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

    def findFPS(self, img):

        self.cTime = time.time()

        fps = 1 / (self.cTime - self.pTime) if self.pTime else 0

        self.pTime = self.cTime

        cv2.putText(
            img,
            str(int(fps)),
            (10, 70),
            cv2.FONT_HERSHEY_PLAIN,
            3,
            (255, 0, 255),
            3
        )

        return fps

    def close(self):
        self.detector.close()






# Connect LandMarks
def connectPoints(img, hand_landmarks):
    h, w, c = img.shape

    for connection in HandLandmarksConnections.HAND_CONNECTIONS:

        start = hand_landmark[connection.start]
        end = hand_landmark[connection.end]

        x1, y1 = int(start.x*w), int(start.y*h)
        x2, y2 = int(end.x*w), int(end.y*h)

        cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
#
