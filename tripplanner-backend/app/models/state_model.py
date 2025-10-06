from typing import TypedDict, Dict, List

class AgentState(TypedDict):
    messages: List[Dict]  # Stores user input, orchestrator, and agents responses
    orchestrator_response: str
    agent_responses: Dict[str, Dict]  # Stores output of each agent
