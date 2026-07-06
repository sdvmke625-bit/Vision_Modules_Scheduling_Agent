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
                bounding_box = result[0]
                text = result[1]
                confidence = result[2]
                top_left, top_right, bottom_right, bottom_left = bounding_box
                bounding_box = {
                    "top_left": {
                        "x": int(top_left[0]),
                        "y": int(top_left[1])
                    },
                    "top_right": {
                        "x": int(top_right[0]),
                        "y": int(top_right[1])
                    },
                    "bottom_right": {
                        "x": int(bottom_right[0]),
                        "y": int(bottom_right[1])
                    },
                    "bottom_left": {
                        "x": int(bottom_left[0]),
                        "y": int(bottom_left[1])
                    }
                }
                ocr_result = {
                    "text": text,
                    "confidence": float(confidence),
                    "bounding_box": bounding_box
                }
                texts.append(ocr_result)
            return {
                "result": {
                    "texts": texts,
                    "num_texts": len(texts)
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
                    "texts": [],
                    "num_texts": 0
                },
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "FAILED",
                "error": str(e)
            }

