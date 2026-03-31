from ai.graphs.state import SubqueryState

def dense_vector_search_retriever(state: SubqueryState) -> dict:
    results = f"retrieved_docs for subquery: {state['subquery']}"
    return {"retrieved_docs": [results]}
