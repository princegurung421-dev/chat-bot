# Nepal Travel AI Agent

A sophisticated AI-powered chatbot designed to help travelers plan their perfect trip to Nepal. This application leverages advanced Large Language Models (LLMs) and a graph-based workflow to provide personalized trekking, tour, and sightseeing recommendations.

## 🚀 Features

*   **Intelligent Intent Detection**: Accurately understands user requests (e.g., "I want to go regarding Everest Base Camp" vs "Tell me about yourself").
*   **Dynamic Itinerary Generation**: Creates custom travel packages with detailed daily itineraries, costs, and difficulty levels.
*   **Real-time Streaming**: Provides a responsive chat experience with real-time feedback (e.g., "Designing your itinerary...").
*   **Interactive UI**: A beautiful, responsive frontend built with Next.js and Tailwind CSS featuring a mountain-themed backdrop.

## 🛠️ Technology Stack

### Backend
*   **Language**: Python 3.9+
*   **Framework**: FastAPI
*   **AI Orchestration**: LangGraph
*   **Data Validation**: Pydantic
*   **LLM Integration**: LangChain

### Frontend
*   **Framework**: Next.js (React)
*   **Language**: TypeScript
*   **Styling**: Tailwind CSS
*   **Communication**: Server-Sent Events (NDJSON)

## 📦 Installation & Setup

### Prerequisites
*   Node.js & npm
*   Python 3.9+
*   Virtual Environment (optional but recommended)

### Backend Setup
1.  Navigate to the `Backend` directory:
    ```bash
    cd Backend
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up environment variables:
    *   Create a `.env` file.
    *   Add your API keys (e.g., `GROQ_API_KEY`, `OPENAI_API_KEY`).
4.  Run the server:
    ```bash
    python api.py
    ```

### Frontend Setup
1.  Navigate to the `Frontend` directory:
    ```bash
    cd Frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Run the development server:
    ```bash
    npm run dev
    ```

## 📝 Roadmap
*   User Authentication
*   Booking Integration
*   Multi-language Support
*   Map Visualization
