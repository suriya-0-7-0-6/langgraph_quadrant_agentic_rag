from ai.graphs.main_graph.main_graph import main_graph_workflow


if __name__ == '__main__':
    # response = main_graph_workflow.invoke({"query": "What are the side effects of natural disaster on human life?"})
    # print(response)
    response = main_graph_workflow.invoke({"query": "Explain me about this API references and best practices?"})
    print(response)