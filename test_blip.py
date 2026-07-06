import cv2
from vision_modules.blip_module import BlipModule

blip = BlipModule()

frame = cv2.imread("blank.png")
caption = blip.run(frame)
print(caption)
