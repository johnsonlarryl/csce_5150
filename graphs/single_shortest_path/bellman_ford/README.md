<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Bellman–Ford Algorithm (Graph Algorithms Fundamentals)

This document summarizes **Bellman–Ford Algorithm**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Shortest Path | Repeated Edge Relaxation |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Computes single-source shortest paths, including negative edge weights.

**Graph requirements:** Weighted directed graphs; finite shortest paths require no reachable negative cycle affecting the destination.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
d[v] = \min(d[v], d[u]+w(u,v))
$$

---

## Algorithmic Steps

### **1. Initialize source distance to zero and all others to infinity.**

---

### **2. Relax every edge up to V−1 times, skipping unreachable tails.**

---

### **3. Stop early if no distance changes.**

---

### **4. Scan edges once more to detect reachable negative cycles.**

---

## Pseudocode

```text
d[s] = 0; all other d = infinity
repeat V-1 times:
    changed = false
    for (u,v,w) in E:
        if d[u] != infinity and d[u]+w < d[v]:
            d[v] = d[u]+w
            changed = true
    if not changed: break
for (u,v,w) in E:
    if d[u] != infinity and d[u]+w < d[v]:
        report reachable negative cycle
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

For the illustrated graph, distances from A are A=0, B=1, C=4, D=3. If B→D changes to −2, D becomes −1.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(VE) |
| Auxiliary space | O(V) |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Supports negative weights and detects reachable negative cycles.
- **Limitations:** Slower than Dijkstra on nonnegative graphs.

## Practical Applications

Distance-vector routing, difference constraints, negative-cycle detection.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
