from dotenv import load_dotenv
# Load environment variables first
load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.graph import app as graph_app
from typing import Dict, Any, List, Optional

app = FastAPI(
    title="Nepal Travel Chatbot API",
    description="API for fetching Nepal travel packages (Trekking, Tours, Sightseeing).",
    version="1.0.0"
)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
async def root():
    return {"message": "Nepal Travel AI Agent API is running.", "docs_url": "/docs"}

class ChatRequest(BaseModel):
    input_text: str

class ChatResponse(BaseModel):
    intent: str
    message: Optional[str] = None
    packages: List[Dict[str, Any]] = []

from fastapi.responses import StreamingResponse
import json

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    async def event_generator():
        initial_state = {
            "input_text": request.input_text,
            "intent": "",
            "packages": [],
            "response_text": None
        }
        
        # Stream events from LangGraph
        async for event in graph_app.astream_events(initial_state, version="v1"):
            kind = event["event"]
            
            # Send "Thinking..." updates based on node transitions
            if kind == "on_chain_start":
                node_name = event.get("name")
                if node_name == "detect_intent":
                    yield json.dumps({"type": "thinking", "message": "Analyzing your request..."}) + "\n"
                elif node_name == "generate_packages":
                    yield json.dumps({"type": "thinking", "message": "Designing your itinerary..."}) + "\n"
                elif node_name == "handle_other":
                    yield json.dumps({"type": "thinking", "message": "Formulating response..."}) + "\n"
            
            # Capture the final output
            elif kind == "on_chain_end" and event.get("name") == "LangGraph":
                output = event["data"].get("output")
                if output:
                    # Output is nested by node name e.g. {"node_name": {...updates}}
                    data = {}
                    if isinstance(output, dict):
                        for key, value in output.items():
                            if isinstance(value, dict):
                                data.update(value)
                    else:
                        # Fallback if output is already flat or other format
                        data = output

                    final_response = {
                        "type": "result",
                        "intent": data.get("intent", "unknown"),
                        "message": data.get("response_text"),
                        "packages": data.get("packages", [])
                    }
                    yield json.dumps(final_response) + "\n"

    return StreamingResponse(event_generator(), media_type="application/x-ndjson")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
