from fastapi import FastAPI, Request
from pydantic import BaseModel
import uuid

from app.orchestrator import run_orchestrator
from app.state_manager import load_state, save_state
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"[REQUEST] {request.method} {request.url}")
    response = await call_next(request)
    print(f"[RESPONSE] {request.method} {request.url} - Status code: {response.status_code}")
    return response
class UserInput(BaseModel):
    session_id: str
    input_text: str


# @app.post("/orchestrate")
# async def orchestrate(input_data: UserInput):
#     state = load_state(input_data.session_id)
#     print("calling orchestrator with state:", state)
#     # Pass session_id correctly to orchestrator
#     new_state = run_orchestrator(input_data.session_id, input_data.dict())

#     save_state(input_data.session_id, new_state)
#     return {
#         "session_id": input_data.session_id,
#         "orchestrator_response": new_state["orchestrator_response"],
#         "agent_responses": new_state["agent_responses"]
#     }
@app.post("/orchestrate")
async def orchestrate(input_data: UserInput):
    state = load_state(input_data.session_id)
    print("calling orchestrator with state:", state)

    # Run orchestrator
    new_state = run_orchestrator(input_data.session_id, input_data.dict())
    print("PRINTING NEW STATE")
    print(new_state)
    save_state(input_data.session_id, new_state)

    # --- 🧩 Ensure orchestrator_response is JSON (not a raw string)

    orchestrator_response = new_state.get("orchestrator_response", "")
    print("orchesterator response")
    print(orchestrator_response)
    parsed_response = None

    try:
        parsed_response = json.loads(orchestrator_response)
        print("parsed response")
        print(parsed_response)
    except Exception:
        print("exception in parsing")
        parsed_response = {"itinerary": orchestrator_response, "tool_calls": []}
    

    return {
        "session_id": input_data.session_id,
        "orchestrator_response": parsed_response,  # ✅ always an object
        "agent_responses": new_state["agent_responses"],
    }


@app.post("/start_session")
async def start_session():
    session_id = str(uuid.uuid4())
    save_state(session_id, {"messages": [], "orchestrator_response": "", "agent_responses": {}})
    return {"session_id": session_id}


