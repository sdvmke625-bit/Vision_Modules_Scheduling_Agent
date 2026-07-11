import time
import cv2 as cv    
from datetime import datetime

import torch
from transformers import AutoProcessor, AutoModelForImageTextToText
from PIL import Image
class SmolVLMModule:
    def __init__(self,model_name = "HuggingFaceTB/SmolVLM-256M-Instruct"):
        self.model_name = model_name
        if torch.backends.mps.is_available():
            self.device = "mps"
        else:
            self.device = "cpu"
        self.processor = AutoProcessor.from_pretrained(self.model_name)
        self.model = AutoModelForImageTextToText.from_pretrained(self.model_name)
        self.model.to(self.device)
        self.model.eval()


    def run(self,frame):
        start_time = time.perf_counter()
        try:
            if frame is None:
                raise ValueError("Input frame is None.") 
            image = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
            image = Image.fromarray(image)
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "image"},
                        {"type": "text", "text": "Provide a concise one-sentence description of the scene."}
                    ]
                }
            ]
            prompt = self.processor.apply_chat_template(messages,add_generation_prompt=True)
            inputs = self.processor(text=prompt,images=[image],return_tensors="pt")
            inputs = {
                key: value.to(self.device)
                for key, value in inputs.items()
            }
            with torch.inference_mode():
                generated_ids = self.model.generate(**inputs,max_new_tokens=50,do_sample=False,use_cache=True)
            generated_text = self.processor.batch_decode(generated_ids,skip_special_tokens=True)[0]
            if "Assistant:" in generated_text:
                caption = generated_text.split("Assistant:", 1)[1].strip()
            else:
                caption = generated_text.strip()
            end_time = time.perf_counter()
            latency = (end_time - start_time) * 1000
            return {
                "result": {
                    "caption": caption
                },
                "last_scheduler_decision": None,
                "last_refresh_frame": None,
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
                "last_scheduler_decision": None,
                "last_refresh_frame": None,
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "FAILED",
                "error": str(e)
            } 
