from ai.graphs.main_graph.main_graph import main_graph_workflow
from dbs.qdrant.client_connector import get_qdrant_client
from dbs.qdrant.collections_manager import create_collection, delete_collection, list_collections, collection_info



if __name__ == '__main__':
    client = get_qdrant_client()
    if client:
        print("Qdrant client created successfully") 
        print("Collections: ", list_collections(client))
        create_collection(client)
        print("Collection info: ", collection_info(client))
        delete_collection(client)
    # response = main_graph_workflow.invoke({"query": "What are the side effects of natural disaster on human life?"})
    # print(response)
    # response = main_graph_workflow.invoke({"query": "Explain me about this API references and best practices?"})
    # print(response)