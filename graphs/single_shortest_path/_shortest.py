import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result

def _shortest(graph,source,method):
    if method=='dijkstra' and any(w<0 for _,_,w in graph.edges(data='weight')): raise ValueError('Negative weights not supported by Dijkstra')
    solver=nx.single_source_dijkstra if method=='dijkstra' else nx.single_source_bellman_ford
    lengths,paths=solver(graph,source,weight='weight')
    d=dict.fromkeys(graph,np.inf); d[source]=0; p=dict.fromkeys(graph,None); rows=[]
    def snap(step): rows.append({'Step':step,**{v:(d[v],p[v]) for v in graph}})
    def relax(u,v,w):
        if d[u]+w<d[v]: d[v]=d[u]+w; p[v]=u
    snap('Initial')
    if method=='dijkstra':
        remaining=set(graph)
        while remaining:
            u=min((v for v in graph if v in remaining),key=d.get)
            if not np.isfinite(d[u]): break
            remaining.remove(u)
            for v,a in graph[u].items(): relax(u,v,a['weight'])
            snap(u)
    else:
        edges=list(graph.edges(data='weight'))
        if not graph.is_directed(): edges += [(v,u,w) for u,v,w in edges]
        for i in range(len(graph)-1):
            for u,v,w in edges: relax(u,v,w)
            snap(i+1)
    assert all(np.isclose(d[v],lengths.get(v,np.inf)) for v in graph)
    pred={v:paths[v][-2] if v in paths and len(paths[v])>1 else None for v in graph}
    tree=nx.DiGraph() if graph.is_directed() else nx.Graph(); tree.add_nodes_from(paths); tree.add_edges_from((u,v) for v,u in pred.items() if u is not None)
    return Result(pd.DataFrame(rows).set_index('Step'),tree,distances=d,predecessors=pred,paths=paths)
