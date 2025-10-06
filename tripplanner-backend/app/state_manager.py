import json
from sqlalchemy import  Table, Column, String ,Text

from db.redis_client import redis_client
from db.mysql_engine import engine, metadata,SessionLocal

# ---------------------- MySQL Setup ----------------------

states_table = Table(
    "states",
    metadata,
    Column("session_id", String(255), primary_key=True),
    Column("state_json", Text)
)

metadata.create_all(engine)

# ---------------------- Redis Setup ----------------------


# ---------------------- Save State ----------------------
def save_state(session_id: str, state: dict):
    json_state = json.dumps(state, default=str)

    # Cache in Redis for quick access (expires in 1 hour)
    redis_client.set(session_id, json_state, ex=3600)

    # Sync to MySQL for long-term persistence
    with engine.begin() as conn:  # begin() auto-commits/rollbacks safely
        existing = conn.execute(
            states_table.select().where(states_table.c.session_id == session_id)
        ).fetchone()

        if existing:
            conn.execute(
                states_table.update()
                .where(states_table.c.session_id == session_id)
                .values(state_json=json_state)
            )
        else:
            conn.execute(
                states_table.insert().values(session_id=session_id, state_json=json_state)
            )

# ---------------------- Load State ----------------------
def load_state(session_id: str) -> dict:
    # 1️⃣ Try Redis
    state_json = redis_client.get(session_id)
    if state_json:
        return json.loads(state_json)

    # 2️⃣ Fallback to MySQL
    with engine.connect() as conn:
        row = conn.execute(
            states_table.select().where(states_table.c.session_id == session_id)
        ).fetchone()
        if row:
            state = json.loads(row.state_json)
            # re-cache in Redis
            redis_client.set(session_id, row.state_json, ex=3600)
            return state

    # 3️⃣ Default state
    return {"messages": [], "orchestrator_response": "", "agent_responses": {}}
