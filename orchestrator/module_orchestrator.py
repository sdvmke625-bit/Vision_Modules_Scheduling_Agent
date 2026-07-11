from vision_modules.yolo_module import YOLOModule
from vision_modules.easyocr_module import EasyOCRModule
from vision_modules.smolvlm_module import SmolVLMModule

class ModuleOrchestrator:
    def __init__(self, memory_manager):
        self.memory_manager = memory_manager
        self.yolo = YOLOModule()
        self.easyocr = EasyOCRModule()
        self.smolvlm = SmolVLMModule()


    def apply_schedule(self, schedule, frame, frame_id):
        print("\n================ MODULE ORCHESTRATOR ================")
        print("\nSchedule received from Ollama(Llama 3.1:8B)\n")
        for module, decision in schedule.items():
            print(f"{module.upper():<10}: {decision}")
        print("\n-----------------------------------------------------")
        self._apply_yolo(schedule["yolo"], frame, frame_id)
        self._apply_easyocr(schedule["easyocr"], frame, frame_id)
        self._apply_smolvlm(schedule["smolvlm"], frame, frame_id)
        print("=====================================================\n")


    def _apply_yolo(self, instruction, frame, frame_id):
        print("\nYOLO")
        print("------")
        print(f"Decision : {instruction}\n")
        if instruction == "REFRESH":
            result = self.yolo.run(frame)
            result["last_scheduler_decision"] = "REFRESH"
            result["last_refresh_frame"] = frame_id
            self.memory_manager.update_yolo(result)
            output = result
        elif instruction == "REUSE":
            output = self.memory_manager.get_yolo()
            if output is not None:
                output["last_scheduler_decision"] = "REUSE"
        elif instruction == "SKIP":
            cached = self.memory_manager.get_yolo()
            if cached is not None:
                cached["last_scheduler_decision"] = "SKIP"
            output = None
        else:
            print("Invalid instruction received for YOLO.")
            return
        print("Module Output :")
        print(output)
        print("-----------------------------------------------------")


    def _apply_easyocr(self, instruction, frame, frame_id):
        print("\nEasyOCR")
        print("--------")
        print(f"Decision : {instruction}\n")
        if instruction == "REFRESH":
            result = self.easyocr.run(frame)
            result["last_scheduler_decision"] = "REFRESH"
            result["last_refresh_frame"] = frame_id
            self.memory_manager.update_easyocr(result)
            output = result
        elif instruction == "REUSE":
            output = self.memory_manager.get_easyocr()
            if output is not None:
                output["last_scheduler_decision"] = "REUSE"
        elif instruction == "SKIP":
            cached = self.memory_manager.get_easyocr()
            if cached is not None:
                cached["last_scheduler_decision"] = "SKIP"
            output = None
        else:
            print("Invalid instruction received for EasyOCR.")
            return
        print("Module Output :")
        print(output)
        print("-----------------------------------------------------")


    def _apply_smolvlm(self, instruction, frame, frame_id):
        print("\nSmolVLM")
        print("--------")
        print(f"Decision : {instruction}\n")
        if instruction == "REFRESH":
            result = self.smolvlm.run(frame)
            result["last_scheduler_decision"] = "REFRESH"
            result["last_refresh_frame"] = frame_id
            self.memory_manager.update_smolvlm(result)
            output = result
        elif instruction == "REUSE":
            output = self.memory_manager.get_smolvlm()
            if output is not None:
                output["last_scheduler_decision"] = "REUSE"
        elif instruction == "SKIP":
            cached = self.memory_manager.get_smolvlm()
            if cached is not None:
                cached["last_scheduler_decision"] = "SKIP"
            output = None
        else:
            print("Invalid instruction received for SmolVLM.")
            return
        print("Module Output :")
        print(output)
        print("-----------------------------------------------------")
