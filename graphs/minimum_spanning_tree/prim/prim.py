import networkx as nx
from typing import Hashable
from graphs.result import Result
from graphs.minimum_spanning_tree._mst import _mst

def prim(graph: nx.Graph, source: Hashable) -> Result: return _mst(graph,'prim',source)
