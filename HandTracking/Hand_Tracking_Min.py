
import cv2
import mediapipe as mp
import time
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarksConnections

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
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)

# Create detector
detector = HandLandmarker.create_from_options(options)

# Webcam
cap = cv2.VideoCapture(0)

# Frame Rate
pTime = 0
cTime = 0


# Connect Landmarks
def connectPoints(img, hand_landmarks):

    h, w, c = img.shape

    for connection in HandLandmarksConnections.HAND_CONNECTIONS:

        start = hand_landmarks[connection.start]
        end = hand_landmarks[connection.end]

        x1, y1 = int(start.x * w), int(start.y * h)
        x2, y2 = int(end.x * w), int(end.y * h)

        cv2.line(
            img,
            (x1, y1),
            (x2, y2),
            (0, 0, 255),
            2
        )


while cap.isOpened():

    success, img = cap.read()

    if not success:
        break

    # Convert BGR to RGB
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Create MediaPipe image
    mpImage = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=imgRGB
    )

    timestamp = int(time.time() * 1000)

    # Detect hands
    results = detector.detect_for_video(
        mpImage,
        timestamp
    )

    # Mark landmarks
    if results.hand_landmarks:

        h, w, c = img.shape

        for hand_landmark in results.hand_landmarks:

            connectPoints(img, hand_landmark)

            # Draw landmark IDs and coordinates
            for id, landmark in enumerate(hand_landmark):

                cx = int(landmark.x * w)
                cy = int(landmark.y * h)

                print(id, cx, cy, landmark.z)

                # Highlight wrist
                if id == 0:
                    cv2.circle(
                        img,
                        (cx, cy),
                        25,
                        (255, 255, 0),
                        cv2.FILLED
                    )

                # Display landmark ID
                cv2.putText(
                    img,
                    str(id),
                    (cx, cy),
                    cv2.FONT_HERSHEY_PLAIN,
                    1,
                    (0, 255, 0),
                    2
                )

                # Draw landmark point
                cv2.circle(
                    img,
                    (cx, cy),
                    5,
                    (255, 0, 255),
                    cv2.FILLED
                )

    # Calculate FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime) if pTime else 0
    pTime = cTime

    cv2.putText(
        img,
        str(int(fps)),
        (10, 70),
        cv2.FONT_HERSHEY_PLAIN,
        3,
        (255, 0, 255),
        3
    )

    cv2.imshow("Hand Tracking", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
detector.close()
cv2.destroyAllWindows()
