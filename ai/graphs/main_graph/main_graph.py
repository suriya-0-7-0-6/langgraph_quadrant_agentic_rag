from langgraph.graph import StateGraph
from ai.graphs.state import AgentState
from langgraph.graph import START, END
from ai.graphs.main_graph.nodes.router_functions import on_topic_router
from ai.graphs.main_graph.nodes.query_rewriter import query_rewriter_node
from ai.graphs.main_graph.nodes.topic_validator import topic_validator_node
from ai.graphs.main_graph.nodes.subquery_generator import subquery_generator_node
from ai.graphs.main_graph.nodes.relevant_docs_retriever import relevant_docs_retriever_node
from ai.graphs.main_graph.nodes.utility import fanout

main_graph_workflow = StateGraph(AgentState)

main_graph_workflow.add_node("topic_validator", topic_validator_node)
main_graph_workflow.add_node("query_rewriter", query_rewriter_node)
main_graph_workflow.add_node("subquery_generator", subquery_generator_node)
main_graph_workflow.add_node("relevant_docs_retriever", relevant_docs_retriever_node)

main_graph_workflow.add_edge(START, "topic_validator")
main_graph_workflow.add_conditional_edges(
    "topic_validator",
    on_topic_router,
    {
        "query_rewriter": "query_rewriter",
        "END": END
    }
)
main_graph_workflow.add_edge("query_rewriter", "subquery_generator")
main_graph_workflow.add_conditional_edges("subquery_generator", fanout)
main_graph_workflow.add_edge("relevant_docs_retriever", END)

main_graph_workflow.set_entry_point("topic_validator")
main_graph_workflow = main_graph_workflow.compile()

