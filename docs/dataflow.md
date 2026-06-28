# Data Flow

## Overview

The Agentic AI System processes a user's request through multiple specialized agents.

## Workflow

1. User submits a query through the FastAPI `/run` endpoint.
2. The Orchestrator receives the query.
3. The Planner Agent decomposes the query into smaller tasks.
4. Tasks are grouped into batches for efficient execution.
5. The Retriever Agent gathers information using the Gemini API.
6. The Analyzer Agent processes and summarizes the retrieved information.
7. The Writer Agent generates the final executive report.
8. The final report is returned as a JSON response.

## Data Flow Diagram

```text
User
   │
   ▼
FastAPI
   │
   ▼
Orchestrator
   │
   ▼
Planner
   │
   ▼
Task List
   │
   ▼
Batch Processing
   │
   ▼
Retriever
   │
   ▼
Analyzer
   │
   ▼
Writer
   │
   ▼
JSON Response
```
