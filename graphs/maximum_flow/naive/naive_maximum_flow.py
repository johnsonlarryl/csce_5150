import networkx as nx
from typing import Hashable
from graphs.result import Result
from graphs.maximum_flow._flow import _flow

def naive_maximum_flow(graph: nx.DiGraph, source: Hashable, sink: Hashable, preferred_paths=()) -> Result: return _flow(graph,source,sink,False,preferred_paths)
