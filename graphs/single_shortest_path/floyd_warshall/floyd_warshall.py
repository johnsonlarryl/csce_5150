import networkx as nx
import numpy as np
import pandas as pd
from typing import Hashable
from graphs.result import Result

def floyd_warshall(graph: nx.Graph) -> Result:
    if nx.negative_edge_cycle(graph.copy(),weight='weight'): raise ValueError('Negative cycle')
    pred,dist=nx.floyd_warshall_predecessor_and_distance(graph)
    nodes=list(graph); D=nx.to_numpy_array(graph,nonedge=np.inf); np.fill_diagonal(D,np.minimum(D.diagonal(),0))
    matrices={'D0':pd.DataFrame(D.copy(),index=nodes,columns=nodes)}
    for k,v in enumerate(nodes):
        D=np.minimum(D,D[:,k,None]+D[None,k,:]); matrices[f'D{k+1} via {v}']=pd.DataFrame(D.copy(),index=nodes,columns=nodes)
    assert np.allclose(D,[[dist[u][v] for v in nodes] for u in nodes])
    paths={u:{v:([u] if u==v else nx.reconstruct_path(u,v,pred)) for v in nodes if np.isfinite(dist[u][v])} for u in nodes}
    return Result(distances={u:dict(dist[u]) for u in nodes},predecessors=pred,paths=paths,matrices=matrices)
