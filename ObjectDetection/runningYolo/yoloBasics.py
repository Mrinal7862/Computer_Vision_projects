from ultralytics import YOLO
import cv2

# yolo model depends on the system nano is preferred to be lightest model
model = YOLO('../Yolo_Weights/yolo26n.pt')

results = model("images/3.png", conf=0.5, verbose=True)

annotatedImage = results[0].plot()
cv2.namedWindow('Yolo Detection', cv2.WINDOW_NORMAL)
cv2.imshow('Yolo Detection', annotatedImage)

cv2.waitKey(0)
cv2.destroyAllWindows()
# while True:
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break