
import cv2
import math

from HandTracking.HandTrackingModule import handDetector


class TwoHandTracking:

    def __init__(self, detector):
        self.detector = detector

    def findDistance(self, img):

        hands, img = self.detector.findHands(
            img, flipType=False
        )

        length = 0
        center = None
        angle = 0
        active = False

        if len(hands) == 2:

            hand1 = hands[0]
            hand2 = hands[1]

            fingers1 = self.detector.fingersUp(hand1)
            fingers2 = self.detector.fingersUp(hand2)

            if (fingers1 == [1, 1, 0, 0, 0] and
                fingers2 == [1, 1, 0, 0, 0]):

                lmList1 = hand1["lmList"]
                lmList2 = hand2["lmList"]

                # Get index fingertips
                x1, y1 = lmList1[8][1:3]
                x2, y2 = lmList2[8][1:3]

                # Ensure consistent left-to-right order
                if x1 > x2:
                    x1, x2 = x2, x1
                    y1, y2 = y2, y1

                # Calculate distance
                length, img, info = self.detector.findDistance(
                    8, 8, img,
                    handNo=0,
                    hand2=hand2
                )

                # Midpoint
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2

                center = (cx, cy)

                # Rotation angle
                angle = math.degrees(
                    math.atan2(y2 - y1, x2 - x1)
                )

                active = True

        return length, center, angle, img, active
