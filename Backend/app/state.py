from typing import List, Optional, TypedDict, Dict, Any

class AgentState(TypedDict):
    input_text: str
    intent: str
    packages: Optional[List[Dict[str, Any]]] # JSON serializable
    response_text: Optional[str]
