class ModuleState:
    def __init__(self):
        self.yolo_state = None
        self.easyocr_state = None
        self.smolvlm_state = None
    def update_yolo(self, output):
        self.yolo_state = output


    def update_easyocr(self, output):
        self.easyocr_state = output


    def update_smolvlm(self, output):
        self.smolvlm_state = output    


    def get_yolo(self):
        return self.yolo_state


    def get_easyocr(self):
        return self.easyocr_state


    def get_smolvlm(self):
        return self.smolvlm_state 


    def clear(self):
        self.yolo_state = None
        self.easyocr_state = None
        self.smolvlm_state = None  