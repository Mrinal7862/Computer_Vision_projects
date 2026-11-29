
import cv2
import HandTrackingModule as htm


def main():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera could not be opened!")
        return

    detector = htm.handDetector(
        max_hands=2,
        detectionCon=0.5,
        trackCon=0.5
    )

    while cap.isOpened():

        success, img = cap.read()

        if not success or img is None:
            print("Failed to capture frame!")
            break

        img = detector.findHands(img)

        lmList = detector.findPosition(img)

        if lmList:
            print("Index Finger:", lmList[8])

        detector.findFPS(img)

        cv2.imshow("Hand Tracking", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    detector.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
