# Lightweight Environment-Aware Vision Scheduling Agent

> An LLM-powered runtime scheduling framework that intelligently decides **which vision models should execute**, **which cached outputs can be reused**, and **which modules can be skipped**, reducing unnecessary computation while preserving useful perception results.

---

# Overview

Traditional vision pipelines execute every vision model on every frame.

```
Frame
   ↓
YOLO
   ↓
EasyOCR
   ↓
SmolVLM
```

Although simple, this approach wastes computation because many consecutive frames contain very little change.

This project replaces the traditional fixed pipeline with an **LLM-powered scheduling agent** inspired by the scheduling philosophy of the DrivingAgent paper.

Instead of executing every vision module, the scheduler analyzes the current runtime environment and dynamically decides whether each module should:

- **REFRESH** → Execute the module again
- **REUSE** → Use previously cached output
- **SKIP** → Do not execute the module

The result is a lightweight environment-aware scheduling framework that intelligently allocates computation according to scene dynamics.

---

# Features

- Environment-aware scheduling
- Runtime Context Builder
- Memory-based cached outputs
- Independent vision modules
- LLM-based decision making
- Dynamic module orchestration
- Cached result reuse
- Selective execution
- Bootstrap initialization schedule
- Modular architecture

---

# Vision Modules

The framework currently supports three independent perception modules.

## YOLO

Responsibilities:

- Object Detection
- Object Counting

Supported scheduler actions:

- REFRESH
- REUSE
- SKIP

---

## EasyOCR

Responsibilities:

- Text Detection
- OCR Extraction

Supported scheduler actions:

- REFRESH
- REUSE
- SKIP

---

## SmolVLM

Responsibilities:

- Scene Understanding
- Image Captioning

Supported scheduler actions:

- REFRESH
- REUSE
- SKIP

---

# Overall Architecture

<p align="center">
  <img src="Architecture_Diagram.png" alt="Vision Scheduler Architecture" width="900"/>
</p>

The figure below illustrates the overall architecture of the proposed lightweight environment-aware vision scheduling framework.

---

# Project Pipeline

For every incoming frame:

1. Capture frame  
2. Analyze environment  
3. Build runtime context  
4. Check whether a new schedule is required.  
5. Generate a new schedule using the LLM or reuse the previous schedule.  
6. Module Orchestrator executes only required modules  
7. Outputs are stored in memory  
8. Runtime context is updated  
9. Process next frame  

---

# Runtime Context

The scheduler makes scheduling decisions using a structured runtime context consisting of the Environment State, Module State, and Previous Schedule.

Example:

```json
{
    "environment_state": {
        "frame_id": 25,
        "timestamp": "...",
        "scene_difference": 0.09,
        "motion_detected": true,
        "brightness": 164,
        "possible_text_region": false
    },
    "module_state": {
        "yolo": {
            "last_scheduler_decision": "REFRESH",
            "last_refresh_frame": 23,
            "result": {},
            "timestamp": "...",
            "latency": 62,
            "status": "SUCCESS",
            "error": ".."
        },
        "easyocr": {
            "last_scheduler_decision": "REUSE",
            "last_refresh_frame": 8,
            "result": {},
            "timestamp": "...",
            "latency": 410,
            "status": "SUCCESS",
            "error": ".."
        },
        "smolvlm": {
            "last_scheduler_decision": "REFRESH",
            "last_refresh_frame": 23,
            "result": {},
            "timestamp": "...",
            "latency": 1600,
            "status": "SUCCESS",
            "error": ".."
        }
    },
    "previous_schedule": {
        "yolo": "REUSE",
        "easyocr": "REFRESH",
        "smolvlm": "REUSE"
    }
}
```

---

# Scheduler Decisions

Each vision module receives one of the following scheduling decisions.

## REFRESH

Execute the model.

Example:

```
YOLO → REFRESH
```

Fresh output replaces the cached result.

---

## REUSE

Reuse previous output.

No model execution occurs.

Example:

```
SmolVLM → REUSE
```

---

## SKIP

Ignore the module completely.

No execution.

No cached output is returned.

---

# Bootstrap Initialization

Since no cached outputs exist for the very first frame, the scheduler does **not** invoke the LLM.

Instead, a fixed initialization schedule is used:

```
YOLO      → REFRESH
EasyOCR   → REFRESH
SmolVLM   → REFRESH
```

This initializes the memory system with valid outputs for subsequent scheduling.

---

# Memory Manager

The Memory Manager stores the latest outputs of every module.

Stored information includes:

- Latest result
- Timestamp
- Execution latency
- Execution status
- Last scheduler decision
- Last refresh frame

This information becomes part of the runtime context for future scheduling.

---

# LLM Scheduler

The scheduler uses **Llama 3.1:8B** running locally through **Ollama**.

Responsibilities:

- Analyze the complete runtime context
- Inspect cached module outputs
- Reason about cache validity and cache age
- Compare the current environment against previous execution history
- Generate a scheduling plan for all vision modules
- Return a structured JSON schedule

Example response:

```json
{
    "yolo": "REUSE",
    "easyocr": "REFRESH",
    "smolvlm": "REUSE"
}
```

The scheduler returns only scheduling decisions. The Module Orchestrator executes the schedule and the Memory Manager updates runtime state for the next frame.

---

# Project Structure

```
Vision_Scheduler/

│
├── environment/
│
├── scheduler/
│
├── memory/
│
├── modules/
│      ├── yolo
│      ├── easyocr
│      └── smolvlm
│
├── orchestrator/
│
├── runtime_context/
│
├── prompts/
│
├── utils/
│
├── config.py
│
├── main.py
│
└── README.md
```

---

# Technologies Used

- Python
- Ollama
- Llama 3.1:8B
- Ultralytics YOLO
- EasyOCR
- SmolVLM
- OpenCV
- Transformers
- Torch

---

# Installation Guide

Clone the repository.

```bash
git clone <repository-url>
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Install Ollama.

```bash
brew install ollama
```

Pull the LLM scheduler model.

```bash
ollama pull llama3.1:8b
```

Run the Ollama server.

```bash
ollama serve
```

Start the project.

```bash
python main.py
```

---

# Current Version

## Version 1

### Implemented Features

- Environment Analyzer
- Runtime Context Builder
- Memory Manager
- LLM Scheduler
- Module Orchestrator
- YOLO integration
- EasyOCR integration
- SmolVLM integration
- Cached output reuse
- Dynamic scheduling
- Bootstrap initialization
- Previous schedule tracking
- Cache age aware scheduling
- Runtime context driven scheduling
- JSON schedule validation
- Scheduler fallback mechanism
- Schedule reuse policy

---

# Inspiration

This project is inspired by the scheduling concepts introduced in the **DrivingAgent** paper while adapting them to a lightweight, modular vision scheduling framework for general computer vision pipelines.

---

# Author

**Setty Devesh**

Integrated M.Tech in Computer Science and Engineering

University of Hyderabad# Lightweight-Environment-Aware-Vision-Scheduler
