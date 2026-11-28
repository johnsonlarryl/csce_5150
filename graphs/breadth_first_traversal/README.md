<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Breadth-First Search (BFS) (Graph Algorithms Fundamentals)

This document summarizes **Breadth-First Search (BFS)**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Graph Traversal | Queue / Level-order Search |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Explores vertices in increasing number of edges from the source.

**Graph requirements:** Directed or undirected graphs; shortest paths require unweighted or equal-weight edges.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
d[v] = d[u]+1
$$

---

## Algorithmic Steps

### **1. Initialize distances to infinity and source distance to zero.**

---

### **2. Enqueue the source.**

---

### **3. Dequeue the next vertex.**

---

### **4. Discover unvisited neighbors, assign distances and enqueue them.**

---

### **5. Continue until the queue is empty.**

---

## Pseudocode

```text
BFS(s):
    d = {v: infinity for v in V}
    d[s] = 0
    Q = queue(s)
    while Q not empty:
        u = Q.dequeue()
        for v in Adj[u]:
            if d[v] == infinity:
                d[v] = d[u] + 1
                Q.enqueue(v)
    return d
```

---

## Worked Example

```mermaid
graph LR
    A --> B
    A --> C
    B --> D
    C --> D
```

Edge labels denote weights where applicable.

Starting at A, visit A, B, C, D. Distances are 0, 1, 1, 2 respectively.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(V+E) |
| Auxiliary space | O(V) |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Finds shortest paths by edge count.
- **Limitations:** Does not minimize arbitrary weighted costs; frontier can be large.

## Practical Applications

Unweighted routing, degrees of separation, level discovery.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
