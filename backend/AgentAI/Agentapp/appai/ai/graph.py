from langgraph.graph import StateGraph
from .state import AgentState
from .nodes import parse_input, execute_action


builder = StateGraph(AgentState)

builder.add_node("parse", parse_input)
builder.add_node("execute", execute_action)

builder.set_entry_point("parse")
builder.add_edge("parse", "execute")

graph = builder.compile()
