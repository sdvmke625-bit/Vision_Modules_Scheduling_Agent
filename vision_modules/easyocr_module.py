import easyocr
import time
from datetime import datetime
class EasyOCRModule:
    def __init__(self,language = None):
        if language is None:
            language = ["en"]
        self.languages = language
        self.reader = easyocr.Reader(self.languages)

        
    def run(self,frame):
        start_time = time.perf_counter()
        try:
            if frame is None:
                raise ValueError("Input frame is None.")
            results = self.reader.readtext(frame)
            end_time = time.perf_counter()
            latency = (end_time - start_time) * 1000
            texts = []
            for result in results:#each result correspond to a single piece of text detected
                text = result[1]
                confidence = result[2]
                ocr_result = {
                    "text": text,
                    "confidence": float(confidence)
                }
                texts.append(ocr_result)
            return {
                "result": {
                    "texts": texts,
                    "num_texts": len(texts)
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
                    "texts": [],
                    "num_texts": 0
                },
                "last_scheduler_decision": None,
                "last_refresh_frame": None,
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "FAILED",
                "error": str(e)
            }
