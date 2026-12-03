import cv2

img = cv2.imread("lena.png")


classNames = []

classFile = 'coco.names'
with open(classFile, 'rt') as f:
    classNames = f.read().rstrip('\n').split('\n')

# configPath = 'ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt'
# weightsPath = 'frozen_inference_graph.pb'

net = cv2.dnn.readNet(weightsPath, configPath)
net.setInput()
# while True:
#     cv2.imshow("lena", img)
#
#     if cv2.waitKey(0) & 0xff == ord('q'):
#         break
#
# cv2.destroyAllWindows()
