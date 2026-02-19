from .llm import llm
from .schemas import ReservationRequest
from .tools import create_reservation, cancel_reservation


def parse_input(state):
    structured_llm = llm.with_structured_output(ReservationRequest)
    parsed = structured_llm.invoke(state["user_input"])
    return {"parsed": parsed.dict()}


def execute_action(state):
    data = state["parsed"]

    if data["action"] == "create":
        result = create_reservation.invoke({
            "client_name": data["client_name"],
            "location": data["location"],
            "date": data["date"],
        })

    elif data["action"] == "cancel":
        result = cancel_reservation.invoke({
            "client_name": data["client_name"]
        })

    else:
        result = "Unknown action"

    return {"result": result}
