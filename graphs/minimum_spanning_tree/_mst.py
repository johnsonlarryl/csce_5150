import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result

def _mst(graph,method,source=None):
    if graph.is_directed() or not nx.is_connected(graph): raise ValueError('Connected undirected graph required')
    reference=nx.minimum_spanning_tree(graph,algorithm=method); rows=[]; chosen=[]; total=0
    if method=='prim':
        if source not in graph: raise ValueError('Invalid source')
        seen={source}
        while len(seen)<len(graph):
            u,v,w=min(((u,v,a['weight']) for u in graph if u in seen for v,a in graph[u].items() if v not in seen),key=lambda e:e[2])
            seen.add(v); chosen.append((u,v)); total+=w; rows.append([u,v,w,'Accepted',total])
    else:
        uf=nx.utils.UnionFind(graph)
        for u,v,w in sorted(graph.edges(data='weight'),key=lambda e:e[2]):
            accepted=uf[u]!=uf[v]
            if accepted: uf.union(u,v); chosen.append((u,v)); total+=w
            rows.append([u,v,w,'Accepted' if accepted else 'Rejected: cycle',total])
    tree=graph.edge_subgraph(chosen).copy(); tree.add_nodes_from(graph)
    assert nx.is_tree(tree) and np.isclose(total,reference.size(weight='weight'))
    return Result(pd.DataFrame(rows,columns=['From','To','Weight','Decision','Running total']),tree,total_weight=total)
