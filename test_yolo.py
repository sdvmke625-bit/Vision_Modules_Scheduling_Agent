import cv2

from vision_modules.yolo_module import YOLOModule

model = YOLOModule()

frame = cv2.imread("jpg")

results = model.run(frame)
print(results)


