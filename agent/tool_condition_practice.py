from langchain_core.messages import AIMessage
from langgraph.prebuilt import tools_condition


ai_message = AIMessage(
    content="",
    tool_calls=[
        {
            "name": "fetch_logs",
            "args": {"pipeline_name": "LARS"},
            "id": "call_1"
        }
    ]
)
# ai_message = AIMessage(
#     content="The LARS pipeline failed due to a database timeout.",
#     tool_calls=[]
# )

state = {
    "messages":[ai_message]
}

result = tools_condition(state)
print(result)
print(type(result))