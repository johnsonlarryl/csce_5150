<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Kruskal’s Algorithm (Graph Algorithms Fundamentals)

This document summarizes **Kruskal’s Algorithm**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Minimum Spanning Tree | Greedy / Disjoint Set Union |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Builds a minimum spanning tree by selecting globally lightest edges that do not form cycles.

**Graph requirements:** Undirected weighted graph; disconnected inputs produce a minimum spanning forest.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
w(T)=\sum_{e\in T}w(e)
$$

---

## Algorithmic Steps

### **1. Sort edges by increasing weight.**

---

### **2. Initialize a disjoint set for every vertex.**

---

### **3. Inspect each edge in sorted order.**

---

### **4. Accept it only if its endpoints belong to different sets, then union the sets.**

---

### **5. Stop after V−1 accepted edges for a connected graph.**

---

## Pseudocode

```text
T = empty
make_set(v) for each v
for (u,v,w) in sorted_edges:
    if find(u) != find(v):
        T.add((u,v))
        union(u,v)
return T
```

---

## Worked Example

```mermaid
graph LR
    A ---|1| B
    A ---|4| C
    B ---|2| D
    C ---|1| D
```

Edge labels denote weights where applicable.

Treat edges as undirected. Select AB(1), CD(1), BD(2); reject AC(4) if examined. Total weight = 4.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(E log E) with sorting and optimized union-find |
| Auxiliary space | O(V+E) including sorted edge storage |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Simple global edge ordering; naturally supports forests.
- **Limitations:** Requires sorting edges; does not compute shortest paths.

## Practical Applications

Infrastructure design, single-linkage clustering.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
