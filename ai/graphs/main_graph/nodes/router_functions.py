from ai.graphs.state import AgentState


def on_topic_router(state: AgentState) -> str:
    if state["on_topic"]:
        return "query_rewriter"
    else:
        return "END"

