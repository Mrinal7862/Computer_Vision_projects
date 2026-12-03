from ultralytics import YOLO
import cv2

model = YOLO('yolov8n.pt')
results = model("images/1.png", conf=0.5, verbose=True)

annotatedImage = results[0].plot()
cv2.namedWindow('Yolo Detection', cv2.WINDOW_NORMAL)
cv2.imshow('Yolo Detection', annotatedImage)

cv2.waitKey(0)
cv2.destroyAllWindows()
# while True:
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break