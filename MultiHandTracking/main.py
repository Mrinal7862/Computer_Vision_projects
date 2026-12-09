
import cv2

from HandTracking.HandTrackingModule import handDetector

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

detector = handDetector(detectionCon=0.8, max_hands=2)

while True:
    success, img = cap.read()

    if not success:
        break

    hands, img = detector.findHands(img, flipType=False)

    if hands:

        # Hand 1
        hand1 = hands[0]
        lmList1 = hand1["lmList"]

        fingers1 = detector.fingersUp(hand1)

        if len(hands) == 2:

            # Hand 2
            hand2 = hands[1]
            lmList2 = hand2["lmList"]

            fingers2 = detector.fingersUp(hand2)

            # Distance between index fingertips of both hands
            length, img, info = detectorq.findDistance(
                8, 8, img, handNo=0, hand2=hand2
            )

            print("Distance:", int(length))

    cv2.imshow("img", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
detector.close()
cv2.destroyAllWindows()
