from state.memory_manager import MemoryManager
class RuntimeContextBuilder:
    def __init__(self, memory_manager):
        self.memory_manager = memory_manager


    def build_runtime_context(self, environment_state):
        # module_state = self.memory_manager.get_module_state()
        runtime_context = {
            "environment_state": environment_state,
            "module_state": {
                "yolo": self.memory_manager.get_yolo(),
                "easyocr": self.memory_manager.get_easyocr(),
                "smolvlm": self.memory_manager.get_smolvlm()
            }
        }
        return runtime_context