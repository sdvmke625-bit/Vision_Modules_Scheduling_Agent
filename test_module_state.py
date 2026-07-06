from state.module_state import ModuleState

state = ModuleState()

print(state.get_yolo())
print(state.get_ocr())
print(state.get_blip())
state.update_yolo({"status": "SUCCESS"})

print(state.get_yolo())