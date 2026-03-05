import os
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from src.agents.state import ChatState

# Use the more powerful 70B model for reliable tool calling
llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

def chat_node(state: ChatState):
    """The logic node that decides which tool to use."""
    from src.tools.all_tools import tools # Circular import prevention
    
    messages = state["messages"]
    
    system_prompt = SystemMessage(
        content=(
            "You are a high-performance personal assistant with access to Gmail, GitHub, and Calendar.\n"
            "Format your responses beautifully using Markdown.\n"
            "If a user asks to send an email, ensure you have the recipient and body."
        )
    )

    llm_with_tools = llm.bind_tools(tools)
    response = llm_with_tools.invoke([system_prompt] + messages)
    return {"messages": [response]}