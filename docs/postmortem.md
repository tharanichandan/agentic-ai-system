# Postmortem

## Challenges Faced

### 1. Import Errors

Initially, module import errors occurred due to incorrect package structure. This was resolved by reorganizing the project and using proper Python package imports.

### 2. Agent Communication

Passing data correctly between Planner, Retriever, Analyzer, and Writer required careful coordination of response formats.

### 3. Gemini API Quota

The free Gemini API quota was exceeded during testing. To prevent application crashes, graceful fallback handling was implemented so the workflow continues even when the API is unavailable.

### 4. Retry Mechanism

A retry utility was added to automatically retry failed retrieval operations before terminating.

### 5. Batch Processing

Task batching was introduced to efficiently process multiple retrieval tasks asynchronously.

## Lessons Learned

* Multi-agent systems benefit from modular design.
* Async execution improves scalability.
* Retry logic increases reliability.
* Graceful error handling provides a better user experience.
* External APIs require fallback mechanisms because they may fail or reach quota limits.

## Future Improvements

* Integrate vector databases for Retrieval-Augmented Generation (RAG).
* Add memory for long-running conversations.
* Support multiple LLM providers.
* Implement real-time streaming from each agent.
* Deploy the application on a cloud platform.
