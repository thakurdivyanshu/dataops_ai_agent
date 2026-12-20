from langgraph.graph import MessagesState

from utils.agent_tools import tool_registry
from langgraph.prebuilt import ToolNode, tools_condition

tools = list(tool_registry.values())

tool_node = ToolNode(
    tools,
    handle_tool_errors=(ValueError, FileNotFoundError)
)

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)

def llm_node(state: MessagesState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages":[response]}

from langgraph.graph import StateGraph, START,END

graph=StateGraph(MessagesState)
graph.add_node("llm",llm_node)
graph.add_node("tools",tool_node)

graph.add_edge(START,"llm")
graph.add_conditional_edges("llm",tools_condition)
graph.add_edge("tools","llm")

app=graph.compile()

from langchain_core.messages import HumanMessage

question = """
Investigate why the customer_transactions pipeline failed.
"""

result = app.invoke({
    "messages":[HumanMessage(content=question)]
})

for msg in result["messages"]:
    msg.pretty_print()