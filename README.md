# Agentic AI System

## Overview

This project is a multi-agent AI system built using FastAPI and Python.

The system accepts a complex user query, decomposes it into multiple subtasks, assigns each subtask to specialized AI agents, processes them asynchronously, analyzes the collected information, and finally generates a professional report.

---

## Features

* Multi-Agent Architecture
* Planner Agent
* Retriever Agent
* Analyzer Agent
* Writer Agent
* Task Decomposition
* Async Execution
* Retry Mechanism
* Batch Processing
* Streaming Updates
* Graceful Failure Handling
* Gemini API Integration
* FastAPI REST API

---

## Project Structure

```
app/
│
├── agents/
│   ├── planner.py
│   ├── retriever.py
│   ├── analyzer.py
│   └── writer.py
│
├── orchestrator/
├── api/
├── stream/
├── utils/
│   ├── retry.py
│   ├── batching.py
│   └── llm.py
│
docs/
│
├── architecture.md
├── dataflow.md
└── postmortem.md
```

---

## Installation

```
git clone <repository>

cd agentic-ai-system

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

---

## API

POST

```
/run
```

Example Request

```json
{
    "query":"Compare NVIDIA, AMD and Intel AI Chips"
}
```

---

## Technologies

* Python
* FastAPI
* Gemini API
* AsyncIO
* Uvicorn

---

## Workflow

User Query

↓

Planner Agent

↓

Retriever Agent

↓

Analyzer Agent

↓

Writer Agent

↓

Final Report

---

## Author

Tharani Chandan
