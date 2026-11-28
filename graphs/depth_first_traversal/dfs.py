import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result
from collections import deque

def dfs(graph: nx.Graph, source: Hashable) -> Result:
    tree=nx.dfs_tree(graph,source); order=list(tree); visited=[]; stack=[source]; rows=[]
    def record(action): rows.append([action,visited.copy(),stack.copy(),[v for v in graph if v not in visited]])
    record('Initial')
    while stack:
        u=stack[-1]
        if u not in visited: visited.append(u)
        candidates=[v for v in graph[u] if v not in visited]
        if candidates: stack.append(candidates[0]); record(f'Push {candidates[0]}')
        else: stack.pop(); record(f'Pop {u}')
    assert visited==order
    return Result(pd.DataFrame(rows,columns=['Action','Visited','Stack','Unvisited']),tree,order,predecessors=dict((v,u) for u,v in tree.edges))
