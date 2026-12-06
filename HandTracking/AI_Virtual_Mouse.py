import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy

# vars
wCam, hCam = 640, 480
frameR = 100 # Frame Reduction
smoothening  = 7

pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
detector = htm.handDetector(max_hands=1)
wScr, hScr = autopy.screen.size()
# print(wScr, hScr)
while True:
    #1. Find Hand landmarks
    success, img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img)


    # 2. Get the tip of the index and middle fingers
    if len(lmList) != 0:
        x1, y1 = lmList[8][1:3]
        x2, y2 = lmList[12][1:3]

        # print(x1, y1, x2, y2)

        # 3. check which fingers are up
        fingers = detector.fingersUp()
        # print(fingers)
        # set region >> teach after telling the cv2.circle
        cv2.rectangle(
            img,
            (frameR, frameR),
            (wCam - frameR, hCam - frameR),
            (255, 0, 255),
            1
        )
        # 4. Only Index Finger: Moving mode
        if fingers[1] == 1 and fingers[2] == 0:

        # 5. if moving > Convert Coordinates
        #before region set
            # x3 = np.interp(x1, (0, wCam), (0, wScr))
            # y3 = np.interp(y1, (0, hCam), (0, hScr))

        # after region set
            x3 = np.interp(x1, (frameR, wCam-frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam-frameR), (0, hScr))

            # 6. Smoothen Values
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            # 7. Move Mouse
            # prev> autopy.mouse.move(wScr-x3, y3) # wScr-x3 flipping
            autopy.mouse.move(wScr-clocX, clocY) #new> wScr-x3 flipping
            cv2.circle(
                img,
                (x1, y1),
                10,
                (255, 0, 255),
                cv2.FILLED
            )

            plocX, plocY = clocX, clocY

        # 8. Both Index and Middle are up :  clicking mode
        if fingers[1] == 1 and fingers[2] == 1:
            # 9. Find Distance between Fingers
            length,  img, lineInfo = detector.findDistance(8, 12, img)
            # print(length)

        # 10. Click mouse if distance is short
            if length < 40:
                cv2.circle(
                    img,
                    (lineInfo[4], lineInfo[5]),
                    8,
                    (0, 255, 0),
                    cv2.FILLED
                )

            autopy.mouse.click()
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







