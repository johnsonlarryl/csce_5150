<!-- ABOUT THE PROJECT -->

## About The Project
<div id="readme-top"></div>

# Naive Maximum Flow (Graph Algorithms Fundamentals)

This document summarizes **Naive Maximum Flow**, its fundamental concepts, mathematical formulation, and algorithmic steps.

---

<b>Table 1 – Graph Algorithms Project Archetype</b>

| Type | Sub Type | Concept |
|---|---|---|
| Graph Algorithms | Maximum Flow | Exhaustive Search / Brute Force |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

---

## Overview

Enumerates every integral edge-flow assignment and retains the largest feasible source-to-sink flow.

**Graph requirements:** Finite nonnegative integer capacities; this is a brute-force baseline, not a standard uniquely named algorithm.

### Mathematical Representation

Let $G=(V,E)$ be a graph, where $V$ is the vertex set and $E$ is the edge set. In complexity expressions, $V$ and $E$ denote their respective sizes.

$$
\max |f|,\quad 0\le f(e)\le c(e)
$$

---

## Algorithmic Steps

### **1. Enumerate integer flows from zero through capacity for every edge.**

---

### **2. Reject assignments violating conservation at intermediate vertices.**

---

### **3. Compute net outgoing flow at the source.**

---

### **4. Keep the largest feasible value and its assignment.**

---

### **5. Return the best assignment after enumeration.**

---

## Pseudocode

```text
best = 0
for f in CartesianProduct(range(c[e]+1) for e in E):
    if conservation holds at all v except s,t:
        value = outgoing(s,f) - incoming(s,f)
        if value > best:
            best = value
return best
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

Assign AB=1, BD=1, AC=1, CD=1. Net source flow is 2. Since the sink cut can carry 3 but B can receive only 1 and C can send only 1, no assignment exceeds 2.

---

## Complexity Analysis

| Metric | Complexity |
|---|---|
| Time | O((V+E) × product over edges of (c(e)+1)) |
| Auxiliary space | O(V+E) with streamed enumeration |

Input graph storage is excluded unless explicitly noted.

---

## Advantages and Limitations

- **Advantages:** Exact for integer capacities; useful as a tiny-instance verification baseline.
- **Limitations:** Combinatorial explosion; not practical for large capacities or graphs.

## Practical Applications

Testing optimized flow solvers on tiny networks.

---

## Acknowledgements

* Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. *Introduction to Algorithms*, 4th Edition (general graph algorithm background).

<p align="right">(<a href="#readme-top">back to top</a>)</p>
