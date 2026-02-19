from typing import TypedDict


class AgentState(TypedDict):
    user_input: str
    parsed: dict
    result: str
