from ai.graphs.state import AgentState
from ai.prompts.utility_prompts import QUERY_REWRITER_PROMPT
from ai.prompt_schemas.schemas import Query_Rewriter_Schema
from ai.brain.llms import call_llm

def query_rewriter_node(state: AgentState) -> dict:
    try:
        response = call_llm(state["query"], QUERY_REWRITER_PROMPT["system"], Query_Rewriter_Schema)
        return {"rewritten_query": [response.rewritten_query]}
    except Exception as e:
        return {"rewritten_query": None}