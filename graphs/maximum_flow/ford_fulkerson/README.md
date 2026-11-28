<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Ford–Fulkerson Method (Graph Algorithms Fundamentals)

This document summarizes **Ford–Fulkerson Method**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Maximum Flow | Residual Network / Augmenting Paths |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Increases flow along residual source-to-sink paths until none remain.

**Graph requirements:** Directed network with nonnegative capacities; integer capacities guarantee termination.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
\Delta=\min_{(u,v)\in P}c_f(u,v)
$$

---

## Algorithmic Steps

### **1. Initialize all flows to zero.**

---

### **2. Build the residual network with forward and reverse residual arcs.**

---

### **3. Find any residual path from source to sink.**

---

### **4. Compute its bottleneck and augment, updating both residual directions.**

---

### **5. Repeat until no residual path remains.**

---

## Pseudocode

```text
initialize residual network R
F = 0
while residual path P from s to t exists:
    delta = min(residual capacity on P)
    for arc (u,v) in P:
        R[u,v] -= delta
        R[v,u] += delta
    F += delta
return F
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

For flow algorithms, edge labels denote capacities; A is the source and D is the sink.

Augment A→B→D by 1 and A→C→D by 1. No further residual source-to-sink path exists; maximum flow is 2.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(EF) for integer capacities and linear-time path searches, F = maximum flow |
| Auxiliary space | O(V+E) |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Reverse arcs allow earlier routing decisions to be corrected.
- **Limitations:** Arbitrary path selection is pseudo-polynomial for integer capacities and may not terminate for irrational capacities.

## Practical Applications

Network throughput, bipartite matching, resource allocation.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
