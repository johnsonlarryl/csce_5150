import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result

def _flow(graph,source,sink,reverse,preferred_paths=()):
    if not graph.is_directed() or source==sink or source not in graph or sink not in graph or list(nx.selfloop_edges(graph)) or graph.in_degree(source) or graph.out_degree(sink): raise ValueError('Invalid lecture flow network')
    if any(w<0 or not float(w).is_integer() for _,_,w in graph.edges(data='capacity')): raise ValueError('Nonnegative integer capacities required')
    R=nx.DiGraph(); R.add_nodes_from(graph); R.add_weighted_edges_from(graph.edges(data='capacity'))
    total=0; rows=[]; snapshots=[]
    while True:
        active=nx.subgraph_view(R,filter_edge=lambda u,v:R[u][v]['weight']>0)
        if not nx.has_path(active,source,sink): break
        if len(rows)<len(preferred_paths): path=list(preferred_paths[len(rows)])
        else: path=nx.shortest_path(active,source,sink) if not reverse else next(nx.all_simple_paths(active,source,sink))
        arcs=list(zip(path,path[1:]))
        if path[0]!=source or path[-1]!=sink or len(set(path))!=len(path) or not all(active.has_edge(*e) for e in arcs): raise ValueError('Invalid preferred path')
        delta=min(R[u][v]['weight'] for u,v in arcs); snapshots.append((active.copy(),arcs,delta))
        for u,v in arcs:
            R[u][v]['weight']-=delta
            if reverse:
                if not R.has_edge(v,u): R.add_edge(v,u,weight=0)
                R[v][u]['weight']+=delta
        total+=delta; rows.append([len(rows)+1,path,delta,total])
    flows={(u,v):max(0,w-R[u][v]['weight']) for u,v,w in graph.edges(data='capacity')}
    for v in graph:
        net=sum(f for (u,w),f in flows.items() if u==v)-sum(f for (u,w),f in flows.items() if w==v)
        assert np.isclose(net,total if v==source else -total if v==sink else 0)
    assert all(0<=f<=graph[u][v]['capacity'] for (u,v),f in flows.items())
    optimum=nx.maximum_flow_value(graph,source,sink,flow_func=nx.algorithms.flow.edmonds_karp)
    if reverse: assert total==optimum
    return Result(pd.DataFrame(rows,columns=['Iteration','Augmenting path','Bottleneck','Total flow']),flow_value=total,optimum=optimum,flows=flows,residual=R,snapshots=snapshots)
