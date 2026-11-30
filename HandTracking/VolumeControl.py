import cv2
import time
import numpy as np
import math
import HandTrackingModule as htm
from pycaw.pycaw import AudioUtilities

wCam, hCam = 640, 480

cap = cv2.VideoCapture(0)

cap.set(3, wCam)
cap.set(4, hCam)
pTime = 0

detector = htm.handDetector(detectionCon=0.7)

device = AudioUtilities.GetSpeakers()
volume = device.EndpointVolume
print(f"Audio output: {device.FriendlyName}")

print(f"- Volume level: {volume.GetMasterVolumeLevel()} dB")

# print(f"- Volume range: {volume.GetVolumeRange()[0]} dB - {volume.GetVolumeRange()[1]} dB")

volRange = volume.GetVolumeRange()
minVol = volRange[0]
maxVol = volRange[1]
vol = 0
volBar = 380
volPer = device.volume_percent

# or work with the 0-100 scale the Windows volume mixer uses:
print(f"- Volume: {device.volume_percent:.0f}%")




while True:
    success, img = cap.read()

    img = detector.findHands(img)
    lml = detector.findPosition(img)
    if len(lml) != 0:
        print(lml[4], lml[8]) #Detector Landmark

        x1, y1 = lml[4][1], lml[4][2]
        x2, y2 = lml[8][1], lml[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2)// 2

        cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
        cv2.line(img, (x1, y1), (x2, y2), (252, 123, 245), 3)
        cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)

    #     mathematics
        length = math.hypot(x2-x1, y2-y1)
        length = np.clip(length, 8, 140)
        print(length)

        # Hand range 8 - 140 varied according to hand
        # Volume Range = -65 to 0
        vol = np.interp(length, [8, 140], [minVol, maxVol])
        volBar = np.interp(length, [8, 140], [380, 180])
        volPer = np.interp(length, [8, 140], [0, 100])
        print(int(length), vol)
        volume.SetMasterVolumeLevel(vol, None)

        if length < 50:
            cv2.circle(img, (cx, cy), 10, (255, 0, 0), cv2.FILLED)

    cv2.rectangle(img,
                  (10, 180),
                  (65, 380),
                  (0, 255, 0),
                  3
                  )

    cv2.rectangle(img,
                  (10, int(volBar)),
                  (65, 380),
                  (0, 255, 0),
                  cv2.FILLED
                  )

    cv2.putText(
        img,
        f"Sound: {int(volPer)} %",
        (10, 430),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 0),
        3
    )

    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime

    cv2.putText(
        img,
        f"FPS: {int(fps)} ",
        (40, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 255),
        3
    )
    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()