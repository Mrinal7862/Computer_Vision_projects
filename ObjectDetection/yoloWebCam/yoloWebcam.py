from ultralytics import YOLO
import cv2
import math
import cvzone


cap = cv2.VideoCapture(0) # for webcam
cap.set(3, 640)
cap.set(4, 480)

model = YOLO('../Yolo_Weights/yolo26n.pt')

classFile = '../coco.names'
with open(classFile, 'rt') as f:
    classNames = f.read().rstrip('\n').split('\n')

while True:
    success, img  = cap.read()
    results = model(img, stream=True)
    for r in results:
        boxes = r.boxes
        for box in boxes:

            #Bounding Box
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            print(x1, y1, x2, y2)
            w, h = x2 - x1, y2 - y1

            # cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cvzone.cornerRect(img, (x1, y1, w, h))

            #Confidence
            conf= math.ceil(box.conf[0]*100)/100
            print(conf)

            #class Name
            cls = int(box.cls[0])
            print()

            cvzone.putTextRect(img, f"{classNames[cls]}  {conf}",(max(0, x1),max(35, y1)) , scale=1, thickness=1)

    cv2.imshow("video", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
