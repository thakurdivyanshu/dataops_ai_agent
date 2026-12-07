from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, ToolMessage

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
Investigate the customer_transactions pipeline failure.

You must complete both of the following tasks:

1. Inspect its execution logs using inspect_pipeline_logs.
   Identify failed executions and their error messages.

2. Identify its downstream dependencies using
   inspect_downstream_dependencies.

After retrieving the information from both tools:

- Summarize the pipeline failures.
- List the downstream pipelines.
- Clearly distinguish verified facts from possible causes.
- Do not assume information that is not present in the tool results.

Provide a consolidated investigation report.
"""

response = llm_with_tools.invoke(question)
print(response.tool_calls,"\n") 
tool_messages=[]
for tool_call in response.tool_calls:
    selected_tool = tool_registry[tool_call["name"]]
    tool_result = selected_tool.invoke(tool_call["args"])
    tool_messages.append(
        ToolMessage(
            content=str(tool_result),
            tool_call_id = tool_call["id"])
    )
# for message in tool_messages:
#     print(message.content)

#return to llm the tool result 
# final_response = llm_with_tools.invoke([
#     HumanMessage(content=question),
#     response,
#     *tool_messages
# ])

# final_response = llm_with_tools.invoke([
#     HumanMessage(content=question),
#     response,
#     *tool_messages,
#     HumanMessage(
#         content="You have received the requested tool results. "
#                 "Now analyse these results and provide your final answer. "
#                 "Do not call any more tools."
#     )
# ])



# print(final_response.content)