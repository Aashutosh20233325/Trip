# tests/manual_test_state.py
import uuid, json
from app.state_manager import save_state, load_state
from db.mysql_engine import engine
from db.redis_client import redis_client
from app.state_manager import states_table

def manual_test():
    sid = "test-" + uuid.uuid4().hex
    state = {
        "messages": [{"role": "user", "text": "Hello from manual test"}],
        "orchestrator_response": "ok",
        "agent_responses": {}
    }

    print("Saving state to Redis + MySQL for session:", sid)
    save_state(sid, state)
    print("Load from state_manager.load_state():", load_state(sid))

    # Check Redis directly
    r = redis_client.get(sid)
    print("Raw Redis value:", r)

    # Check MySQL directly
    with engine.connect() as conn:
        row = conn.execute(states_table.select().where(states_table.c.session_id == sid)).fetchone()
    print("Row from MySQL:", row)

    # Cleanup
    redis_client.delete(sid)
    with engine.begin() as conn:
        conn.execute(states_table.delete().where(states_table.c.session_id == sid))

if __name__ == "__main__":
    manual_test()
