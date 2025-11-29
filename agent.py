import os
from typing import TypedDict, Annotated, List
from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, AnyMessage
from langchain_core.prompts import ChatPromptTemplate

from tools import lookup_info

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not set. Please add it to the .env file.")

# Define AgentState
class AgentState(TypedDict):
    messages: List[AnyMessage]

# Initialize LLM
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0, api_key=api_key)

# Bind tools
tools = [lookup_info]
llm_with_tools = llm.bind_tools(tools)

# System Message
sys_msg = SystemMessage(content="You are a helpful assistant. You MUST use the lookup_info tool if the user asks about exams, library, or emails.")

# Define Nodes
def chatbot(state: AgentState):
    return {"messages": [llm_with_tools.invoke([sys_msg] + state["messages"])]}

# Graph Construction
builder = StateGraph(AgentState)

builder.add_node("chatbot", chatbot)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "chatbot")
builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)
builder.add_edge("tools", "chatbot")

# Memory
memory = MemorySaver()
agent_app = builder.compile(checkpointer=memory)
