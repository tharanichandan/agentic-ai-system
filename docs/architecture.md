# System Architecture

## Overview

The Agentic AI System follows a modular multi-agent architecture.

Each agent performs one dedicated responsibility.

```
                User
                  │
                  ▼
            FastAPI Endpoint
                  │
                  ▼
            Orchestrator
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
 Planner      Retriever    Analyzer
      │                       │
      └──────────► Writer ◄───┘
                  │
                  ▼
            Final Report
```

## Components

### Planner Agent

* Receives the user query
* Breaks the query into smaller subtasks

### Retriever Agent

* Retrieves information for every task
* Uses Gemini API

### Analyzer Agent

* Analyzes retrieved information
* Produces structured insights

### Writer Agent

* Generates the final executive report

### Orchestrator

Coordinates all agents, batching, retries, and workflow execution.

### Utilities

* Retry mechanism
* Batch processing
* LLM integration
* Streaming support
