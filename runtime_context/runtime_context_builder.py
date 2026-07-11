from state.memory_manager import MemoryManager
class RuntimeContextBuilder:
    def __init__(self, memory_manager):
        self.memory_manager = memory_manager
        self.previous_schedule = None

    def update_previous_schedule(self, schedule):
        self.previous_schedule = schedule


    def build_runtime_context(self, environment_state):
        runtime_context = {
            "environment_state": environment_state,
            "module_state": {
                "yolo": self.memory_manager.get_yolo(),
                "easyocr": self.memory_manager.get_easyocr(),
                "smolvlm": self.memory_manager.get_smolvlm()
            },
            "previous_schedule" : self.previous_schedule
        }
        return runtime_context