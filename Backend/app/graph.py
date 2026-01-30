from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.nodes import detect_intent_node, generate_packages_node, handle_other_node

# --- Graph Construction ---

workflow = StateGraph(AgentState)

workflow.add_node("detect_intent", detect_intent_node)
workflow.add_node("generate_packages", generate_packages_node)
workflow.add_node("handle_other", handle_other_node)

workflow.set_entry_point("detect_intent")

def route_intent(state: AgentState):
    intent = state["intent"]
    if intent == "package_request":
        return "generate_packages"
    return "handle_other"

workflow.add_conditional_edges(
    "detect_intent",
    route_intent,
    {
        "generate_packages": "generate_packages",
        "handle_other": "handle_other"
    }
)

workflow.add_edge("generate_packages", END)
workflow.add_edge("handle_other", END)

app = workflow.compile()
