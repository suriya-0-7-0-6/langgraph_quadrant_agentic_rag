from ai.graphs.state import AgentState
from langgraph.types import Send

def fanout(state: AgentState) -> list[Send]:
    return [
        Send(
            "relevant_docs_retriever",
            {
                "subquery": subquery,
                "metadata_filters": [],
                "retrieved_docs": []
            }
        ) for subquery in state["subqueries"]
    ]
 

