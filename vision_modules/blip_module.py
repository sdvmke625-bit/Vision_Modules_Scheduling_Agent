import time
import cv2 as cv    
from datetime import datetime

from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
class BlipModule:
    def __init__(self, model_name="Salesforce/blip-image-captioning-base"):
        self.model_name = model_name
        self.processor = BlipProcessor.from_pretrained(model_name)
        self.model = BlipForConditionalGeneration.from_pretrained(model_name)


    def run(self,frame):
        start_time = time.perf_counter()
        try:
            if frame is None:
                raise ValueError("Input frame is None.")
            rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)#conversion from bgr(opencv frame) to rgb(expected output format for blip)
            inputs = self.processor(pil_image,return_tensors="pt")
            generated_token_ids = self.model.generate(**inputs,max_new_tokens=20)
            caption = self.processor.decode(generated_token_ids[0],skip_special_tokens=True)
            end_time = time.perf_counter()
            latency = (end_time - start_time) * 1000
            return {
                "result": {
                    "caption": caption
                },
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "SUCCESS",
                "error": None
            }
        except Exception as e:
            end_time = time.perf_counter()
            latency = (end_time - start_time)* 1000   
            return {
                "result": {
                    "caption": None
                },
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "FAILED",
                "error": str(e)
            } 
        
        


