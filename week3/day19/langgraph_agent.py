from typing import TypedDict
from langgraph.graph import END, StateGraph

class State(TypedDict):
    number: int

def double(state: State) -> dict:
    boardNum = state["number"]
    newNum = boardNum * 2

    print("In double: ", newNum)

    return {"number": newNum}

def finish(state: State) -> dict:
    boardNum = state["number"]

    print(boardNum)

    return {"number": boardNum}

def decision(state: State) -> str:
    if state["number"] < 100:
        return "double"
    else:
        return "finish"

builder = StateGraph(State)
builder.add_node("double", double)
builder.add_node("finish", finish)

builder.set_entry_point("double")

builder.add_conditional_edges(
    "double",
    decision,
    {"double": "double", "finish": "finish"}
)

builder.add_edge("finish", END)

graph = builder.compile()

if __name__ == "__main__":
    result = graph.invoke({"number": 5})