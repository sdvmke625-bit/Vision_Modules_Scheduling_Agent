import cv2
from vision_modules.smolvlm_module import SmolVLMModule

smolvlm = SmolVLMModule()

frame = cv2.imread("dog.jpg")
caption = smolvlm.run(frame)

print(type(caption))
print(caption)