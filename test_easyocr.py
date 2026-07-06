import cv2
from vision_modules.easyocr_module import EasyOCRModule
ocr = EasyOCRModule()

frame = cv2.imread("multi_text.png")   # Use any image containing text

results = ocr.run(frame)

print(results)