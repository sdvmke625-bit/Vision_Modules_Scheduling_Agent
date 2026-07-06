from scene.scene_analyzer import SceneAnalyzer
from runtime_context.runtime_context_builder import RuntimeContextBuilder
from scheduler.gemini_scheduler import GeminiScheduler
from state.memory_manager import MemoryManager
from orchestrator.module_orchestrator import ModuleOrchestrator


VIDEO_PATH = "/Users/settydevesh1236/Desktop/Vision_Scheduler/140912-776415326_medium.mp4"
memory_manager = MemoryManager()
analyzer = SceneAnalyzer(VIDEO_PATH)
scheduler = GeminiScheduler()
runtime_context_builder = RuntimeContextBuilder(memory_manager)
orchestrator = ModuleOrchestrator(memory_manager)
for environment_state in analyzer.analyze():
    runtime_context = runtime_context_builder.build_runtime_context(environment_state)
    schedule = scheduler.schedule(runtime_context)
    orchestrator.apply_schedule(schedule,analyzer.previous_frame)


    
