from state.memory_manager import MemoryManager
from runtime_context.runtime_context_builder import RuntimeContextBuilder


# Create MemoryManager
memory_manager = MemoryManager()


# Dummy YOLO output
yolo_output = {
    "result": {
        "objects": ["person", "car"]
    },
    "timestamp": "2026-07-03T16:00:00",
    "latency": 45.6,
    "status": "SUCCESS",
    "error": None
}

# Dummy EasyOCR output
easyocr_output = {
    "result": {
        "text": ["STOP"]
    },
    "timestamp": "2026-07-03T16:00:00",
    "latency": 80.2,
    "status": "SUCCESS",
    "error": None
}

# Dummy SmolVLM output
smolvlm_output = {
    "result": {
        "caption": "A busy road with vehicles and pedestrians."
    },
    "timestamp": "2026-07-03T16:00:00",
    "latency": 5700.5,
    "status": "SUCCESS",
    "error": None
}


# Update MemoryManager
memory_manager.update_yolo(yolo_output)
memory_manager.update_easyocr(easyocr_output)
memory_manager.update_smolvlm(smolvlm_output)


# Dummy Environment State
environment_state = {
    "scene_changed": True,
    "motion_level": 0.72,
    "frame_number": 100,
    "timestamp": "2026-07-03T16:00:00"
}


# Create Runtime Context Builder
runtime_context_builder = RuntimeContextBuilder(memory_manager)


# Build Runtime Context
runtime_context = runtime_context_builder.build_runtime_context(environment_state)


# Print Result
print(runtime_context)