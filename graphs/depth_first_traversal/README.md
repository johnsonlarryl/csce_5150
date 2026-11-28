<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Depth-First Search (DFS) (Graph Algorithms Fundamentals)

This document summarizes **Depth-First Search (DFS)**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Graph Traversal | Stack / Recursion |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Explores a branch as deeply as possible before backtracking.

**Graph requirements:** Directed or undirected graphs; weights are ignored.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
visited[u] = true
$$

---

## Algorithmic Steps

### **1. Initialize an empty visited set.**

---

### **2. Visit the source and mark it visited.**

---

### **3. Recursively visit each unvisited neighbor.**

---

### **4. Backtrack when no unvisited neighbor remains.**

---

### **5. Repeat from unvisited vertices if a full traversal is required.**

---

## Pseudocode

```text
DFS(u):
    visited.add(u)
    for v in Adj[u]:
        if v not in visited:
            DFS(v)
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

With alphabetical neighbors, starting at A, visit A, B, D, C (D has no outgoing edge).

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(V+E) |
| Auxiliary space | O(V) |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Simple recursive structure; useful for structural analysis.
- **Limitations:** Does not guarantee shortest paths; deep recursion can overflow.

## Practical Applications

Cycle detection, topological sorting (DAGs), connected components.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
