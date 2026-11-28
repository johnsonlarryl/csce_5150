<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Dijkstra’s Algorithm (Graph Algorithms Fundamentals)

This document summarizes **Dijkstra’s Algorithm**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Shortest Path | Greedy / Priority Queue |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Finalizes the nearest unsettled vertex and relaxes its outgoing edges.

**Graph requirements:** All edge weights must be nonnegative.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
d[v] = \min(d[v],d[u]+w(u,v))
$$

---

## Algorithmic Steps

### **1. Initialize distances and insert the source into a min-heap.**

---

### **2. Extract the vertex with smallest tentative distance.**

---

### **3. Skip stale heap entries.**

---

### **4. Relax outgoing edges and insert improved distances.**

---

### **5. Repeat until the heap is empty; optionally stop when the target is extracted with its current distance.**

---

## Pseudocode

```text
d[s] = 0; all other d = infinity
Q = min_heap((0,s))
while Q not empty:
    (cost,u) = Q.pop_min()
    if cost != d[u]: continue
    for (v,w) in Adj[u]:
        if cost+w < d[v]:
            d[v] = cost+w
            Q.push((d[v],v))
return d
```

---

## Worked Example

```mermaid
graph LR
    A -->|1| B
    A -->|4| C
    B -->|2| D
    C -->|1| D
```

Edge labels denote weights where applicable.

Extract A(0), B(1), D(3), C(4). Shortest A→D is A→B→D with cost 3.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O((V+E) log V) for a simple graph with binary heap |
| Auxiliary space | O(V+E) with lazy heap entries |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Efficient for nonnegative weighted graphs; supports early target termination.
- **Limitations:** Negative weights invalidate the greedy guarantee.

## Practical Applications

Road routing, network routing, weighted pathfinding.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
