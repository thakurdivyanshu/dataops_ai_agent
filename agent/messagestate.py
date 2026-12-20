import operator
from typing import Annotated

from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import HumanMessage, AIMessage

class State(MessagesState):
    numbers: Annotated[list[int],operator.add]

def node1(state: State):
    return {"messages": [AIMessage(content="hello ayush")]}

def node2(state: State):
    return {"messages": [AIMessage(content="hello ashi")],
            "numbers":[9,10]}

graph = StateGraph(State)
graph.add_node("node1",node1)
graph.add_node("node2",node2)

graph.add_edge(START,"node1")
graph.add_edge("node1","node2")
graph.add_edge("node2",END)

app=graph.compile()

for state in app.stream(
    {
        "messages": [HumanMessage(content="this is a user query")],
        "numbers": [5, 6]
    },
    stream_mode="values"
):
    for msg in state["messages"]:
        print(msg.type, ":", msg.content)

    print("Numbers:", state["numbers"])
    print("------------------------")