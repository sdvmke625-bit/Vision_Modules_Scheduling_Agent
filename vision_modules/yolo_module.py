import time
from ultralytics import YOLO
from datetime import datetime
class YOLOModule:
    """
    Vision module responsible for performing object detection by using a pretrained YOLO model.
    """


    def __init__(self,model_name = "yolo11s.pt"):
        self.model_name = model_name
        self.model = YOLO(model_name)


    def run(self,frame):
        start_time = time.perf_counter()
        try:
            if frame is None:
                raise ValueError("Input frame is None.")    
            results = self.model(frame)
            result = results[0]
            end_time = time.perf_counter()
            latency = (end_time - start_time)*1000 
            boxes = result.boxes
            detections = []
            for box in boxes:# each box correspond to each single object detected
                class_id = int(box.cls[0])
                class_name = result.names[class_id]
                confidence = float(box.conf[0])
                coordinates = box.xyxy[0]
                bounding_box = {
                    "x1": float(coordinates[0]),
                    "y1": float(coordinates[1]),
                    "x2": float(coordinates[2]),
                    "y2": float(coordinates[3]),
                }
                detection = {
                    "class_id": class_id,
                    "class_name": class_name,
                    "confidence": confidence,
                    "bounding_box": bounding_box,
                }
                detections.append(detection)
            return {
                "result": {
                "detections": detections,
                "num_detections": len(detections),
            },
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "SUCCESS",
                "error": None,
        }
        except Exception as e:
            end_time = time.perf_counter()
            latency = (end_time - start_time)* 1000
            return {
                "result": {
                    "detections": [],
                    "num_detections": 0,
                },
                "timestamp": datetime.now().isoformat(),
                "latency": latency,
                "status": "FAILED",
                "error": str(e),
            }
            