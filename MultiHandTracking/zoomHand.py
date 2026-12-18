
import cv2
import math

from HandTracking.HandTrackingModule import handDetector
from TwoHandTracking import TwoHandTracking

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

detector = handDetector(detectionCon=0.8, max_hands=2)
twoHand = TwoHandTracking(detector)

img1 = cv2.imread("ded_meme.jpg")

if img1 is None:
    raise FileNotFoundError("ded_meme.jpg not found")

img1 = cv2.resize(img1, (300, 200))


def zoom(img, img1, length, center, angle):

    # Zoom calculation
    scale = max(0.5, min(2.0, length / 200))

    h, w = img1.shape[:2]

    new_w = max(1, int(w * scale))
    new_h = max(1, int(h * scale))

    # Resize image
    resized = cv2.resize(img1, (new_w, new_h))

    # Create mask for image boundaries
    mask = 255 * (cv2.cvtColor(
        resized, cv2.COLOR_BGR2GRAY
    ) >= 0).astype("uint8")

    # Calculate rotated dimensions
    rad = math.radians(angle)

    bound_w = int(
        new_h * abs(math.sin(rad)) +
        new_w * abs(math.cos(rad))
    )

    bound_h = int(
        new_h * abs(math.cos(rad)) +
        new_w * abs(math.sin(rad))
    )

    # Rotation matrix
    matrix = cv2.getRotationMatrix2D(
        (new_w / 2, new_h / 2), angle, 1
    )

    matrix[0, 2] += bound_w / 2 - new_w / 2
    matrix[1, 2] += bound_h / 2 - new_h / 2

    # Rotate image
    rotated = cv2.warpAffine(
        resized, matrix, (bound_w, bound_h),
        flags=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=(0, 0, 0)
    )

    # Rotate mask
    rotated_mask = cv2.warpAffine(
        mask, matrix, (bound_w, bound_h),
        flags=cv2.INTER_NEAREST,
        borderMode=cv2.BORDER_CONSTANT,
        borderValue=0
    )

    # Position at midpoint
    cx, cy = center

    x = cx - bound_w // 2
    y = cy - bound_h // 2

    # Frame clipping
    x1 = max(0, x)
    y1 = max(0, y)

    x2 = min(img.shape[1], x + bound_w)
    y2 = min(img.shape[0], y + bound_h)

    if x1 < x2 and y1 < y2:

        sx1 = x1 - x
        sy1 = y1 - y

        sx2 = sx1 + (x2 - x1)
        sy2 = sy1 + (y2 - y1)

        # Image ROI and mask ROI
        image_roi = rotated[sy1:sy2, sx1:sx2]
        mask_roi = rotated_mask[sy1:sy2, sx1:sx2]

        # Background ROI
        background = img[y1:y2, x1:x2]

        # Blend foreground and background
        foreground = cv2.bitwise_and(
            image_roi, image_roi, mask=mask_roi
        )

        background_mask = cv2.bitwise_not(mask_roi)

        background_part = cv2.bitwise_and(
            background, background, mask=background_mask
        )

        img[y1:y2, x1:x2] = cv2.add(
            foreground, background_part
        )

    return img


while True:

    success, img = cap.read()

    if not success:
        break
    img = cv2.flip(img, 1)
    length, center, angle, img, active = twoHand.findDistance(img)

    if active:
        img = zoom(img, img1, length, center, angle)

    cv2.imshow("Zoom hand", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
detector.close()
cv2.destroyAllWindows()
