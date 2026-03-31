from ai.graphs.state import AgentState
from ai.prompts.utility_prompts import SUBQUERY_GENERATOR_PROMPT
from ai.prompt_schemas.schemas import Subquery_Generator_Schema
from ai.brain.llms import call_llm


def subquery_generator_node(state: AgentState) -> dict:
    try:
        response = call_llm(state["rewritten_query"], SUBQUERY_GENERATOR_PROMPT["system"], Subquery_Generator_Schema)
        return {"subqueries": response.subqueries}
    except Exception as e:
        return {"subqueries": [state["rewritten_query"]]}
