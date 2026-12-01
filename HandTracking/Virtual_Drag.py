
import cv2
import HandTrackingModule as htm

# Camera setup
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

detector = htm.handDetector(detectionCon=0.8)


# Rectangle class
class DragRect:

    def __init__(self, posCenter, size=(100, 100)):
        self.posCenter = posCenter
        self.size = size
        self.active = False

    def update(self, cursor):

        cx, cy = self.posCenter
        w, h = self.size

        # Check whether cursor is inside rectangle
        if (cx - w//2 < cursor[0] < cx + w//2 and
                cy - h//2 < cursor[1] < cy + h//2):

            self.posCenter = cursor
            self.active = True
            return True

        self.active = False
        return False


# Draw only four green corners
def drawCornerRect(img, rect, color=(0, 255, 0),
                   thickness=3, length=20):

    cx, cy = rect.posCenter
    w, h = rect.size

    x1, y1 = cx - w//2, cy - h//2
    x2, y2 = cx + w//2, cy + h//2

    # Top-left
    cv2.line(img, (x1, y1), (x1 + length, y1), color, thickness)
    cv2.line(img, (x1, y1), (x1, y1 + length), color, thickness)

    # Top-right
    cv2.line(img, (x2, y1), (x2 - length, y1), color, thickness)
    cv2.line(img, (x2, y1), (x2, y1 + length), color, thickness)

    # Bottom-left
    cv2.line(img, (x1, y2), (x1 + length, y2), color, thickness)
    cv2.line(img, (x1, y2), (x1, y2 - length), color, thickness)

    # Bottom-right
    cv2.line(img, (x2, y2), (x2 - length, y2), color, thickness)
    cv2.line(img, (x2, y2), (x2, y2 - length), color, thickness)


# Create rectangles with spacing
rectList = []

for x in range(5):
    rectList.append(DragRect([x * 125 + 80, 120]))


# Main loop
while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    # Detect hands
    img = detector.findHands(img)
    lmList = detector.findPosition(img)

    cursor = None

    if lmList:

        # Distance between thumb tip and index finger tip
        length, _, img = detector.findDistance(
            8, 12, img, draw=False
        )

        # Pinch gesture
        if length < 30:
            cursor = lmList[8][1:3]

    # Draw and update rectangles
    for rect in rectList:

        # Update rectangle position while pinching
        if cursor is not None:
            rect.update(cursor)
        else:
            rect.active = False

        cx, cy = rect.posCenter
        w, h = rect.size

        x1, y1 = cx - w//2, cy - h//2
        x2, y2 = cx + w//2, cy + h//2

        # Normal rectangle outline
        cv2.rectangle(
            img,
            (x1, y1),
            (x2, y2),
            (255, 0, 255),
            2
        )

        # Green corners when active
        if rect.active:
            drawCornerRect(img, rect)

    cv2.imshow("Virtual Dragging", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# Cleanup
detector.close()
cap.release()
cv2.destroyAllWindows()
