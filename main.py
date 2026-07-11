import cv2
from scene.scene_analyzer import SceneAnalyzer
from runtime_context.runtime_context_builder import RuntimeContextBuilder
from scheduler.ollama_scheduler import OllamaScheduler
from state.memory_manager import MemoryManager
from orchestrator.module_orchestrator import ModuleOrchestrator
VIDEO_PATH = "140912-776415326_medium.mp4"
def main():
    memory_manager = MemoryManager()
    analyzer = SceneAnalyzer()
    scheduler = OllamaScheduler()
    runtime_context_builder = RuntimeContextBuilder(memory_manager)
    orchestrator = ModuleOrchestrator(memory_manager)
    # cap = cv2.VideoCapture(0) # This corresponds to live web cam
    cap = cv2.VideoCapture("sample.mp4")
    if not cap.isOpened():
        raise ValueError(f"Unable to open video: {VIDEO_PATH}")
    frame_id = 0
    while True:
        success, frame = cap.read()
        if not success:
            break
        timestamp = cap.get(cv2.CAP_PROP_POS_MSEC)/1000
        environment_state = analyzer.analyze(frame,frame_id,timestamp)
        runtime_context = runtime_context_builder.build_runtime_context(environment_state)
        print("\n================ RUNTIME CONTEXT ================")
        print(runtime_context)
        print("================================================\n")
        schedule = scheduler.schedule(runtime_context)
        orchestrator.apply_schedule(schedule, frame, frame_id)
        runtime_context_builder.update_previous_schedule(schedule)
        frame_id += 1
    cap.release()
if __name__ == "__main__":
    main()
