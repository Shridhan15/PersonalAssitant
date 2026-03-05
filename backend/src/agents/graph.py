from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from src.agents.state import ChatState
from src.agents.nodes import chat_node
from src.tools.all_tools import tools

def create_assistant():
    # 1. Initialize Graph
    workflow = StateGraph(ChatState)

    # 2. Add Nodes
    workflow.add_node("chat_node", chat_node)
    workflow.add_node("tools", ToolNode(tools))

    # 3. Add Edges
    workflow.add_edge(START, "chat_node")
    workflow.add_conditional_edges("chat_node", tools_condition)
    workflow.add_edge("tools", "chat_node")

    # 4. Compile
    return workflow.compile()

chatbot = create_assistant()