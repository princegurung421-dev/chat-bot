from langchain_core.prompts import ChatPromptTemplate
from app.state import AgentState
from app.llm import llm
from app.models import PackageResponse

def detect_intent_node(state: AgentState):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful assistant for a Nepal Travel Agency.
        Your task is to classify the user's input into one of three intents:
        1. "package_request": The user specifically wants to find or book a travel package within Nepal.
        - This includes trekking, sightseeing, tours, jungle safaris, cultural trips, etc.
        - If the user asks for a trip outside Nepal (e.g., India, Europe), classify as "unknown".
        - If the user asks for any trip in Nepal, classify as "package_request".
        2. "small_talk": Casual conversation (hello, hi, how are you).
        3. "unknown": Unrelated input or requests for trips outside Nepal.

        Return ONLY the intent string."""),
        ("user", "{input}")
    ])
    chain = prompt | llm
    response = chain.invoke({"input": state["input_text"]})
    intent = response.content.strip().lower().replace('"', '')
    
    # Fallback normalization
    if "package" in intent or "travel" in intent or "trip" in intent or "tour" in intent or "trek" in intent:
        intent = "package_request"
    elif "small" in intent:
        intent = "small_talk"
    else:
        if intent not in ["package_request", "small_talk", "unknown"]:
            intent = "unknown"
            
    return {"intent": intent}

def generate_packages_node(state: AgentState):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a Nepal Travel expert.
        Generate EXACTLY 2 distinct travel packages based on the user's request.
        Ensure significant variance between the packages (different durations, difficulties, or regions if applicable).
        The packages MUST be for trips in Nepal.

        For the Package Description:
        - Write 50-80 words. Strictly. Short and concise.
        - Use standard HTML tags <p>, <ul>, <li>, <strong> for rich text.

        For each Day Description:
        - Write 30-50 words.
        - Plain text only. No HTML.
        - Include typical food, transport, and accommodation details for that type of trip.

        For each Day Time duration:
        - Just Number on String in Hour eg: "5" for 5 horus or "24" for 24 hour

        Location Sequence Rules (STRICT):
        - EVERY day must have a MINIMUM of 2 entries in the "locations" list.
        - For Inter-city travel: Include [Start City, End City]. Example: [{{"sequence": 1, "displayName": "Kathmandu"}}, {{"sequence": 2, "displayName": "Pokhara"}}]
        - For Single City/Sightseeing: Include key stops. Example: [{{"sequence": 1, "displayName": "Thamel"}}, {{"sequence": 2, "displayName": "Basantapur"}}, {{"sequence": 3, "displayName": "Thamel"}}]
        - If staying in one place without specific stops: Include the city twice. Example: [{{"sequence": 1, "displayName": "Kathmandu"}}, {{"sequence": 2, "displayName": "Kathmandu"}}]
        - Try to use stops if any available.

        Optimize for token usage. Follow word counts and formatting strictly."""),
        ("user", "{input}")
    ])
    
    structured_llm = llm.with_structured_output(PackageResponse)
    chain = prompt | structured_llm
    
    try:
        result: PackageResponse = chain.invoke({"input": state["input_text"]})
        # Convert Pydantic models to dict for state
        packages_dict = [pkg.dict() for pkg in result.packages]
        return {"packages": packages_dict}
    except Exception as e:
        return {"response_text": f"Error generating packages: {str(e)}", "packages": []}

def handle_other_node(state: AgentState):
    intent = state["intent"]
    if intent == "small_talk":
        msg = "Namaste! How can I help you with your travel plans in Nepal today?"
    else:
        msg = "I can only assist with Nepal travel packages (Tours, Treks, Safaris). Please ask for a trip in Nepal."
    return {"response_text": msg, "packages": []}
