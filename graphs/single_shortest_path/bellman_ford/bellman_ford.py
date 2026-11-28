import networkx as nx
from typing import Hashable
from graphs.result import Result
from graphs.single_shortest_path._shortest import _shortest

def bellman_ford(graph: nx.Graph, source: Hashable) -> Result: return _shortest(graph,source,'bellman_ford')
