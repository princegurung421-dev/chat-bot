# Project Report: Nepal Travel AI Agent

**Course**: Artificial Intelligence/Software Engineering Project
**Date**: January 2026

---

## 1. Executive Summary

The **Nepal Travel AI Agent** is a state-of-the-art conversational interface designed to revolutionize how tourists plan their trips to Nepal. By integrating modern Large Language Models (LLMs) with a robust graph-based state machine, the system offers personalized, context-aware travel advice and itinerary generation that surpasses traditional static booking sites.

## 2. Problem Statement

Planning a trip to Nepal involves complex logistics: choosing between trekking regions, understanding difficulty levels, and arranging daily schedules. Tourists often face:
*   Information overload from disparate sources.
*   Generic packages that don't fit specific needs.
*   Lack of immediate, interactive support.

## 3. Proposed Solution

Our solution is a chatbot that acts as a knowledgeable travel agent. Key capabilities include:
*   **Natural Language Understanding**: Users can speak naturally (e.g., "I have 5 days, show me a moderate trek").
*   **Structured Output**: Converts unstructured constraints into concrete travel packages (JSON format).
*   **Stateful Interaction**: Remembers context within the conversation session.

## 4. System Architecture

The system follows a decoupled Client-Server architecture:

### 4.1. Backend (The Brain)
*   **FastAPI**: Serves as the REST/WebSocket gateway. Chosen for its high performance and async capabilities.
*   **LangGraph**: Implements the core logic as a directed cyclic graph (DAG).
    *   **Nodes**: `detect_intent`, `generate_packages`, `handle_other`.
    *   **Edges**: Conditional routing based on user intent.
*   **State Management**: `AgentState` TypedDict maintains the conversation history and generated data.

### 4.2. Frontend (The Face)
*   **Next.js 14**: Utilizes Server Components for performance and Client Components for interactivity.
*   **Streaming UI**: Consumes NDJSON (Newline Delimited JSON) streams to show "Thinking..." states before the final answer arrives, masking latency.

## 5. Key Features & Implementation Details

### 5.1. Intent Detection
We use an LLM chain to classify user input into distinct categories (e.g., `package_request`, `general_inquiry`). This ensures that the expensive package generation node is only triggered when necessary.

### 5.2. Package Generation
When a package request is detected, the system extracts constraints (destination, duration, budget) and prompts the LLM to generate a JSON-compliant itinerary.

## 6. Future Enhancements

*   **Database Integration**: Storing user bookings and preferences in PostgreSQL/MongoDB.
*   **RAG (Retrieval-Augmented Generation)**: Ingesting real-time weather and flight data.
*   **Voice Interface**: Adding speech-to-text allowing hands-free interaction.

## 7. Conclusion

The Nepal Travel AI Agent demonstrates the practical application of Agentic AI in the tourism sector. By combining structured logic (LangGraph) with creative generation (LLMs), it delivers a tool that is both reliable and engaging.
