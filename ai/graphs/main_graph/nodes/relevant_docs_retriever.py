from ai.graphs.state import SubqueryState
from ai.graphs.sub_graphs.retriever_sub_graph import subgraph_workflow


def relevant_docs_retriever_node(state: SubqueryState) -> dict:
    retrieved_docs = subgraph_workflow.invoke(state)
    return {"retrieved_docs": [retrieved_docs]}

    