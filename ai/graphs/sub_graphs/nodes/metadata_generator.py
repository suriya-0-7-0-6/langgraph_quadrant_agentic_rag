from ai.graphs.state import AgentState
from ai.brain.llms import call_llm
from ai.prompts.utility_prompts import METADATA_GENERATOR_PROMPT
from ai.prompt_schemas.schemas import Metadata_Generator_Schema

def metadata_generator_node(state: AgentState) -> dict:
    try:
        response = call_llm(state["subqueries"], METADATA_GENERATOR_PROMPT["system"], Metadata_Generator_Schema)
        return {"metadata": response.metadata}
    except Exception as e:
        return {"metadata": None}


