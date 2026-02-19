from langchain.tools import tool


@tool
def create_reservation(client_name: str, location: str, date: str) -> str:
    return f" Reservation created for {client_name} at {location} on {date}"


@tool
def cancel_reservation(client_name: str) -> str:
    return f" Reservation cancelled for {client_name}"
