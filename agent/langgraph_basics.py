from typing import TypedDict
from langgraph.graph import StateGraph,START,END

#define the state
class State(TypedDict):
    number: int
    name: str

def multiply(state: State):
    return {"number":state["number"]*5,"name":"changed_from_ayush_to_ashi"}

def add(state: State):
    return {"number":state["number"]+1,"name":"changed_from_ashi_to_ayush"}

#initialise the graph
graph=StateGraph(State)

graph.add_node("multiply_wala_node",multiply)
graph.add_node("add_wala_node",add)


graph.add_edge(START,"add_wala_node")

graph.add_conditional_edges("add_wala_node",lambda state:"add_wala_node" if state["number"]<=5 else END)

# graph.add_edge("add_wala_node",END)

app=graph.compile()
inp = int(input("enter a number "))
# result = app.invoke({"number":inp,"name":"ayush"})

for event in app.stream(
    {"number": inp, "name": "ayush"},
    stream_mode="updates",
    config={"recursion_limit":10}
):
    print(event)
