import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result
from collections import deque

def bfs(graph: nx.Graph, source: Hashable) -> Result:
    tree=nx.bfs_tree(graph,source); order=list(tree); queue=deque([source]); seen={source}; visited=[]; rows=[]
    while queue:
        u=queue.popleft(); visited.append(u)
        for v in graph[u]:
            if v not in seen: seen.add(v); queue.append(v)
        rows.append([u,visited.copy(),list(queue),[v for v in graph if v not in seen]])
    assert visited==order
    d=nx.single_source_shortest_path_length(graph,source)
    return Result(pd.DataFrame(rows,columns=['Processed','Visited','Queue','Undiscovered']),tree,order,distances={v:d.get(v,np.inf) for v in graph},predecessors=dict((v,u) for u,v in tree.edges))
