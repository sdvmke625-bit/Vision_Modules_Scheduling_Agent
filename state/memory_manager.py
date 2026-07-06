from state.module_state import ModuleState
class MemoryManager:
    def __init__(self):
        self.module_state = ModuleState()


    def _validate_output(self, output):
        if output.get("status") != "SUCCESS":
            return False
        return True
    

    def update_yolo(self, output):
        if not self._validate_output(output):
            return
        self.module_state.update_yolo(output)


    def update_easyocr(self, output):
        if not self._validate_output(output):
            return
        self.module_state.update_easyocr(output)


    def update_smolvlm(self, output):
        if not self._validate_output(output):
            return
        self.module_state.update_smolvlm(output)


    def get_yolo(self):
        return self.module_state.get_yolo()


    def get_easyocr(self):
        return self.module_state.get_easyocr()


    def get_smolvlm(self):
        return self.module_state.get_smolvlm()
    

    def clear(self):
        self.module_state.clear()


    def get_module_state(self):
        return self.module_state    
