import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from src.agents.graph import chatbot

app = FastAPI(title="Sushruta AI Backend")

# Enable React to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_user"

@app.post("/ask")
async def ask_assistant(request: ChatRequest):
    # Invoke the LangGraph agent
    inputs = {"messages": [HumanMessage(content=request.message)]}
    config = {"configurable": {"thread_id": request.thread_id}}
    
    result = await chatbot.ainvoke(inputs, config=config)
    
    # Return the last message from the assistant
    return {
        "response": result["messages"][-1].content,
        "history_length": len(result["messages"])
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)