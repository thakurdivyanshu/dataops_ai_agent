from langchain_core.tools import tool
from langchain_core.messages import AIMessage
from langgraph.prebuilt import ToolNode

@tool
def fetch_logs(pipeline_name: str) -> str:
    """Fetch execution logs for a given ETL pipeline."""
    return f"{pipeline_name} pipeline failed due to upstream dependency failure."

@tool
def check_dependencies(pipeline_name: str) -> str:
    """Check upstream dependencies of an ETL pipeline."""
    return "Customer extraction job failed."

tools = [fetch_logs,check_dependencies]
tool_node = ToolNode(tools)
ai_message = AIMessage(
    content="",
    tool_calls=[
        {
            "name":"fetch_logs",
            "args":{"pipeline_name":"LARS"},
            "id":"call_1"
        }
    ]
)

from langgraph.graph import StateGraph, MessagesState, START, END

# Create graph
graph = StateGraph(MessagesState)

# Register ToolNode
graph.add_node("tools", tool_node)

# Define execution flow
graph.add_edge(START, "tools")
graph.add_edge("tools", END)

# Compile graph
app = graph.compile()

# Invoke graph
result = app.invoke({
    "messages": [ai_message]
})

print(result)