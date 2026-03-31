from ai.graphs.state import AgentState
from ai.prompts.utility_prompts import TOPIC_VALIDATOR_PROMPT
from ai.prompt_schemas.schemas import Topic_Validator_Schema
from ai.brain.llms import call_llm

def topic_validator_node(state: AgentState) -> dict:
    try:
        response = call_llm(state["query"], TOPIC_VALIDATOR_PROMPT["system"], Topic_Validator_Schema)
        print(response)
        return {"on_topic": response.on_topic}
    except Exception as e:
        return {"on_topic": False}