from ai.graphs.state import SubqueryState
from langgraph.graph import StateGraph, START, END
from ai.graphs.sub_graphs.nodes.vector_search_retriever import dense_vector_search_retriever

subgraph_workflow = StateGraph(SubqueryState)

subgraph_workflow.add_node("dense_vector_search_retriever", dense_vector_search_retriever)

subgraph_workflow.add_edge(START, "dense_vector_search_retriever")
subgraph_workflow.add_edge("dense_vector_search_retriever", END)

subgraph_workflow.set_entry_point("dense_vector_search_retriever")
subgraph_workflow = subgraph_workflow.compile()