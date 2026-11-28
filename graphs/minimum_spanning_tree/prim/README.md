<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Prim’s Algorithm (Graph Algorithms Fundamentals)

This document summarizes **Prim’s Algorithm**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Minimum Spanning Tree | Greedy / Priority Queue |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Grows a tree by choosing the lightest edge crossing from the tree to an outside vertex.

**Graph requirements:** Connected, undirected, weighted graph; negative weights are allowed.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
e^*=\arg\min_{u\in S,v\notin S}w(u,v)
$$

---

## Algorithmic Steps

### **1. Choose any starting vertex.**

---

### **2. Insert its incident edges into a min-heap.**

---

### **3. Extract the lightest edge leading outside the tree.**

---

### **4. Add that edge and vertex; insert new candidate edges.**

---

### **5. Repeat until V−1 edges are selected.**

---

## Pseudocode

```text
S = {s}; T = empty
Q = min_heap(edges from s)
while Q not empty and len(S) < V:
    (w,u,v) = Q.pop_min()
    if v in S: continue
    T.add((u,v)); S.add(v)
    push edges from v to vertices outside S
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

Treat edges as undirected. Starting at A, choose AB(1), BD(2), DC(1). Total weight = 4.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(E log V) for a simple connected graph with binary heap |
| Auxiliary space | O(V+E) with lazy edge heap |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Efficient adjacency-based tree growth.
- **Limitations:** Requires connectivity for a spanning tree; otherwise restart for a forest.

## Practical Applications

Network design, wiring, clustering.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
