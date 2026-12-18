from email import message

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import BaseMessage, HumanMessage, ToolMessage

from utils.agent_tools import (
    inspect_downstream_dependencies,
    inspect_pipeline_logs,
    inspect_schema_history,
    inspect_table_metadata,
    inspect_upstream_dependencies,
    tool_registry,
)

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

llm_with_tools = llm.bind_tools([
    inspect_pipeline_logs,
    inspect_upstream_dependencies,
    inspect_downstream_dependencies,
    inspect_table_metadata,
    inspect_schema_history
])

question = """
Investigate why the customer_transactions pipeline failed.
Identify the likely root cause using available evidence
and identify its downstream dependencies.
"""

 
messages: list[BaseMessage] = [HumanMessage(content=question)]

#add the execution loop
max_iterations = 5
for iteration in range(max_iterations):

    print(f"\nIteration: {iteration + 1}", flush=True)

    response = llm_with_tools.invoke(messages)

    print("LLM content:", repr(response.content))
    print("Tool calls:", response.tool_calls)

    messages.append(response)

    if not response.tool_calls:
        print("Final ans:")
        print(response.content)
        break

    for tool_call in response.tool_calls:

        print("Executing tool:", tool_call["name"])
        print("Arguments:", tool_call["args"])

        selected_tool = tool_registry[tool_call["name"]]

        try:
            tool_result = selected_tool.invoke(tool_call["args"])

        except (ValueError, FileNotFoundError) as e:
            tool_result = f"Tool execution failed: {str(e)}"

        print("Tool result:", tool_result)

        tool_message = ToolMessage(
            content=str(tool_result),
            tool_call_id=tool_call["id"]
        )

        messages.append(tool_message)