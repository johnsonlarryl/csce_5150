import networkx as nx
import pandas as pd
from dataclasses import dataclass, field

@dataclass
class Result:
    iterations: pd.DataFrame = field(default_factory=pd.DataFrame)
    tree: nx.Graph | None = None
    order: list = field(default_factory=list)
    distances: dict = field(default_factory=dict)
    predecessors: dict = field(default_factory=dict)
    paths: dict = field(default_factory=dict)
    matrices: dict = field(default_factory=dict)
    total_weight: float | None = None
    flow_value: float | None = None
    optimum: float | None = None
    flows: dict = field(default_factory=dict)
    residual: nx.DiGraph | None = None
    snapshots: list = field(default_factory=list)
