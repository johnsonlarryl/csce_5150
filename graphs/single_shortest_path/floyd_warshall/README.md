<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Floyd–Warshall Algorithm (Graph Algorithms Fundamentals)

This document summarizes **Floyd–Warshall Algorithm**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Shortest Path | Dynamic Programming / All-Pairs |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Computes shortest distances between every pair of vertices.

**Graph requirements:** Supports negative edges; negative cycles make affected pair distances undefined.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
D_{ij}^{(k)}=\min(D_{ij}^{(k-1)},D_{ik}^{(k-1)}+D_{kj}^{(k-1)})
$$

---

## Algorithmic Steps

### **1. Initialize a distance matrix with zero diagonal, edge weights, and infinity for missing edges.**

---

### **2. Consider each vertex k as an intermediate vertex.**

---

### **3. Update every pair i,j using the route through k.**

---

### **4. Check whether any diagonal entry is negative.**

---

## Pseudocode

```text
D = initial_distance_matrix()
for k in V:
    for i in V:
        for j in V:
            D[i,j] = min(D[i,j], D[i,k]+D[k,j])
return D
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

Initially A→D is infinity. Considering B makes it 1+2=3. Considering C offers 4+1=5, so 3 remains.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O(V^3) |
| Auxiliary space | O(V^2) |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Computes all pairs with a compact recurrence.
- **Limitations:** Cubic runtime and quadratic memory; negative cycles require special handling.

## Practical Applications

All-pairs routing, dense graph analysis, distance matrices.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
