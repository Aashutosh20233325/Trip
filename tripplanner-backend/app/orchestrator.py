import json
import requests
from typing import Dict

# ----------------------------------------------------------------------
# 1️⃣  Imports – Groq instead of Google‑Gemini
# ----------------------------------------------------------------------
from groq import Groq   # <-- the Groq client
from langchain_core.messages import HumanMessage   # unchanged

# ----------------------------------------------------------------------
# 2️⃣  Your own project imports (unchanged)
# ----------------------------------------------------------------------
from app.config import MCP_SERVER_URL, GROQ_API_KEY   # <-- rename the env var
from app.state_manager import load_state, save_state
from mcp_server.tools_schema import TOOLS_SCHEMA

print("TOOLS_SCHEMA:", TOOLS_SCHEMA)

# ----------------------------------------------------------------------
# 3️⃣  Initialise the Groq LLM
# ----------------------------------------------------------------------
# Groq’s models are identified by the “model” field. The most capable
# (and cheapest) model at the time of writing is `llama3-8b-8192`.
# Feel free to swap it for `mixtral-8x7b-32768` or any other model you have access to.
groq_client = Groq(api_key=GROQ_API_KEY)

def _groq_chat(messages: list[HumanMessage]) -> str:
    """
    Helper that sends a list of HumanMessage objects to Groq and returns the
    raw content string of the assistant’s reply.
    """
    # Convert LangChain messages → the dict format Groq expects
    groq_messages = [{"role": "user", "content": m.content} for m in messages]

    # Groq uses the same payload shape as OpenAI
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",          # <-- pick the model you want
        messages=groq_messages,
        temperature=0.2,                # keep it deterministic for tool‑calling
        max_tokens=2048,
    )
    # The SDK returns an object with `choices[0].message.content`
    return response.choices[0].message.content


# ----------------------------------------------------------------------
# 4️⃣  Helper that talks to the MCP‑server tools (unchanged)
# ----------------------------------------------------------------------
def call_agent(tool_name: str, params: Dict) -> Dict:
    """Call MCP server tool."""
    endpoint = TOOLS_SCHEMA.get(tool_name, {}).get("endpoint")
    if not endpoint:
        return {"error": f"No endpoint found for tool {tool_name}"}

    try:
        resp = requests.post(f"{MCP_SERVER_URL}{endpoint}", json=params)
        return resp.json()
    except Exception as e:
        return {"error": str(e)}


# ----------------------------------------------------------------------
# 5️⃣  Orchestrator – only the LLM call changes
# ----------------------------------------------------------------------
def run_orchestrator(session_id: str, user_input: Dict) -> Dict:
    """
    Core orchestration loop:
      1. Load (or create) session state
      2. Build a prompt that contains the tool schema + conversation history
      3. Send the prompt to Groq
      4. Parse the JSON response
      5. Call the requested tools
      6. Store the new state and return it
    """
    # ------------------------------------------------------------------
    # Load / initialise session state
    # ------------------------------------------------------------------
    state = load_state(session_id) or {
        "messages": [],
        "orchestrator_response": "",
        "agent_responses": {}
    }

    # ------------------------------------------------------------------
    # Build the system‑style prompt (still a plain string)
    # ------------------------------------------------------------------
    prompt = f"""
You are an advanced trip‑planner orchestrator.
You have access to the following tools with their schema:

{json.dumps(TOOLS_SCHEMA, indent=2)}

Use request:
{json.dumps(user_input, indent=2)}

Conversation history:
{json.dumps(state['messages'], indent=2)}

Task:
1. Decide which tools to call and in what order.
2. Generate the required parameters for each tool call.
3. Produce a final day‑by‑day itinerary.

Output format must be JSON:
{{
    "tool_calls": [
        {{"tool": "tool_name", "params": {{}}}}
    ],
    "itinerary": "Final itinerary text"
}}
"""

    # ------------------------------------------------------------------
    # 1️⃣  Send the prompt to Groq
    # ------------------------------------------------------------------
    llm_output = ""
    try:
        # Groq expects a list of messages; we only have a single user message.
        llm_output = _groq_chat([HumanMessage(content=prompt)])
    except Exception as e:
        llm_output = f"Error from Groq LLM: {str(e)}"

    # ------------------------------------------------------------------
    # 2️⃣  Parse the (hopefully) JSON response
    # ------------------------------------------------------------------
    parsed_output = {"tool_calls": [], "itinerary": llm_output}
    if llm_output.strip():
        try:
            parsed_output = json.loads(llm_output)
        except json.JSONDecodeError:
            # If the model didn’t obey the JSON contract we fall back to a
            # plain‑text itinerary and no tool calls.
            parsed_output = {"tool_calls": [], "itinerary": llm_output}

    # ------------------------------------------------------------------
    # 3️⃣  Execute any tool calls the model requested
    # ------------------------------------------------------------------
    agent_responses = {}
    for call in parsed_output.get("tool_calls", []):
        tool_name = call.get("tool")
        params = call.get("params", {})
        agent_responses[tool_name] = call_agent(tool_name, params)

    # ------------------------------------------------------------------
    # 4️⃣  Update the session state
    # ------------------------------------------------------------------
    itinerary = parsed_output.get("itinerary", "")

    state["messages"].append({
        "user": user_input,
        "orchestrator": itinerary,
        "agents": agent_responses
    })
    state["orchestrator_response"] = itinerary
    state["agent_responses"] = agent_responses

    save_state(session_id, state)

    return state