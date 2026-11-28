import networkx as nx
from graphs.result import Result
from graphs.minimum_spanning_tree._mst import _mst

def kruskal(graph: nx.Graph) -> Result: return _mst(graph,'kruskal')
