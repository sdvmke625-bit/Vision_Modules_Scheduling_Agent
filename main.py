import cv2
from scene.scene_analyzer import SceneAnalyzer
from runtime_context.runtime_context_builder import RuntimeContextBuilder
from scheduler.gemini_scheduler import GeminiScheduler
from state.memory_manager import MemoryManager
from orchestrator.module_orchestrator import ModuleOrchestrator
VIDEO_PATH = "140912-776415326_medium.mp4"



def main():
    memory_manager = MemoryManager()
    analyzer = SceneAnalyzer()
    scheduler = GeminiScheduler()
    runtime_context_builder = RuntimeContextBuilder(memory_manager)
    orchestrator = ModuleOrchestrator(memory_manager)
    cap = cv2.VideoCapture(0)
    # cap = cv2.VideoCapture("/Users/settydevesh1236/Desktop/Vision_Scheduler/140912-776415326_medium.mp4")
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
        print("-------------------------")
        print(runtime_context)
        print("--------------------------")
        schedule = scheduler.schedule(runtime_context)
        orchestrator.apply_schedule(schedule, frame)
        frame_id += 1
    cap.release()
if __name__ == "__main__":
    main()
