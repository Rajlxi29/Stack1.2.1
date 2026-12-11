import networkx as nx
from src.utils.config import GRAPH_DIR

graph_path = GRAPH_DIR / "knowledge_graph.graphml"
if not graph_path:
    raise ValueError("This file is not created please use the graph_builder before retrieval")
graph = nx.read_graphml(graph_path)

def load_graph():
    graph_path = GRAPH_DIR / "knowledge_graph.graphml"
    if not graph_path:
        raise ValueError("This file is not created please use the graph_builder before retrieval")
    graph = nx.read_graphml(graph_path)
    return graph

def node_details(graph, node_id):
    if node_id not in graph:
        return None

    return{
        "node_id": node_id,
        **graph.nodes[node_id]
    }

def related_nodes(graph, node_id):

    related_nodes = []

    
    for _, neighbours, edge_data in graph.out_edges(node_id, data=True):
        related_nodes.append({
            "node_id": neighbours,
            "direction": "incoming",
            **edge_data
        })

    
    for _, neighbours, edge_data in graph.in_edges(node_id, data=True):
        related_nodes.append({
            "node_id": neighbours,
            "direction": "incoming"
        })

    return related_nodes

def get_author_commits(graph, author):
    if author not in graph or graph.nodes["author"].get("type") != 'File':
        return []

    commits = []
    
    for node in graph.predecessors(author):
        if graph.nodes[node].get("type") == "Commit":
            commits.append(node_details(graph, node))
    return commits
        

def get_file_commits(graph, file_path):
    if file_path not in graph or graph.nodes[file_path].get("type") != "File":
        return []

    commits = []

    for node in graph.successors(file_path):
        if graph.nodes[node].get("type") == "Commit":
            commits.append(node_details(graph, node))

    return commits

def get_file_dependencies(graph, node_type):

    return[{
            "node": node,
            **attributes
        }
        for node, attributes in graph.nodes(data = True)
        if attributes.get("type") == node_type
    ]

if __name__ == "__main__":

    graph = load_graph()

    print(f"Number of node present in graph {graph.number_of_nodes()}")
    print(f"Number of edges present in graph {graph.number_of_edges()}")

    node_types = set(
        data.get("type")
        for _, data in graph.nodes(data=True)
    )

    print(node_types)
