import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy

# vars
wCam, hCam = 640, 480

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
pTime = 0
detector = htm.handDetector(max_hands=1)
while True:
    #1. Find Hand landmarks
    success, img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img)


    # 2. Get the tip of the index and middle fingers
    if len(lmList) != 0:
        x1, y1 = lmList[0][1:3]
        x2, y2 = lmList[12][1:3]

        # print(x1, y1, x2, y2)

        # 3. check which fingers are up
        fingers = detector.fingersUp()
        print(fingers)
    # 4. Only Index Finger: Moving mode
    # 5. if moving > Convert Coordinates
    # 6. Smoothen Values
    # 7. Move Mouse
    # 8. Both Index and Middle are up :  clicking mode
    # 9. Find Distance between Fingers
    # 10. Click mouse if distance is short
    # 11. Frame rate
    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime = cTime
    cv2.putText(
        img,
        str(int(fps)),
        (20, 40),
        cv2.FONT_HERSHEY_PLAIN,
        3,
        (255, 0, 0),
        3
    )
    # 12. Display
    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()







