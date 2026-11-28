import networkx as nx
import numpy as np
from IPython.display import display

def create_graph(adjacency_matrix, nodes, directed=False, zero_weight_edges=False) -> nx.Graph:
    nodes = list(nodes)
    A = np.asarray(adjacency_matrix, dtype=float)
    if not nodes or len(set(nodes)) != len(nodes) or A.shape != (len(nodes),len(nodes)):
        raise ValueError('Square matrix and unique nonempty node labels required')
    if np.isinf(A).any(): raise ValueError('Use None for missing edges')
    if not directed and not np.array_equal(A,A.T,equal_nan=True):
        raise ValueError('Undirected matrix must be symmetric')
    G = nx.DiGraph() if directed else nx.Graph()
    G.add_nodes_from(nodes)
    for i,u in enumerate(nodes):
        for j,v in enumerate(nodes):
            w=A[i,j]
            if not np.isnan(w) and (w != 0 or (zero_weight_edges and i != j)):
                G.add_edge(u,v,weight=float(w),capacity=float(w))
    return G


def display_adjacency_matrix(graph):
    display(nx.to_pandas_adjacency(graph,nonedge=np.nan))
