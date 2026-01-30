import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model


fallback_llm = ChatGoogleGenerativeAI(
    api_key=os.environ.get("AI_API_KEY"),
    model="gemini-2.5-flash-lite", 
    temperature=0.4,
    max_retries=3,  
)

# llm = primary_llm.with_fallbacks([fallback_llm])
llm = fallback_llm
