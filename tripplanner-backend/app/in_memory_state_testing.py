# Simple in-memory state storage for testing

# _state_store = {}

# def save_state(session_id: str, state: dict):
#     _state_store[session_id] = state

# def load_state(session_id: str) -> dict:
#     return _state_store.get(session_id, {
#         "messages": [],
#         "orchestrator_response": "",
#         "agent_responses": {}
#     })
