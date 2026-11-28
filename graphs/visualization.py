import networkx as nx
import matplotlib.pyplot as plt

def visualize_graph(graph: nx.Graph, selected=(), title='Original graph', labels=None, pos=None):
    if pos is None: pos=nx.spring_layout(graph,seed=42,weight=None)
    fig,ax=plt.subplots(figsize=(8,5))
    nx.draw_networkx(graph,pos,ax=ax,node_color='#dbeafe',node_size=850,edge_color='#9ca3af')
    if selected: nx.draw_networkx_edges(graph,pos,ax=ax,edgelist=list(selected),edge_color='#dc2626',width=3)
    if labels is None: labels={(u,v):f"{d.get('weight',1):g}" for u,v,d in graph.edges(data=True)}
    nx.draw_networkx_edge_labels(graph,pos,ax=ax,edge_labels=labels)
    ax.set_title(title); ax.set_axis_off(); plt.show(); plt.close(fig)


def visualize_tree(graph, tree):
    visualize_graph(graph,list(tree.edges),title='Solution tree')


def visualize_path(graph,path):
    visualize_graph(graph,list(zip(path,path[1:])),title='Selected path')


def visualize_flow(graph,result,show_steps=True):
    pos=nx.spring_layout(graph,seed=42,weight=None)
    if show_steps:
        for i,(residual,arcs,delta) in enumerate(result.snapshots,1): visualize_graph(residual,arcs,f'Iteration {i}: bottleneck {delta:g}',pos=pos)
    visualize_graph(graph,[e for e,f in result.flows.items() if f>0],'Final flow / capacity',{(u,v):f"{f:g}/{graph[u][v]['capacity']:g}" for (u,v),f in result.flows.items()},pos)
    visualize_graph(nx.subgraph_view(result.residual,filter_edge=lambda u,v:result.residual[u][v]['weight']>0),title='Final residual graph',pos=pos)
