🌿✨ **Session 1.1: Graph Basics & Representations** ✨🌿

---

### 🎯 Goals

* **Speak the language of graphs**: vertices, edges, directed vs. undirected, weighted vs. unweighted.
* **See two faces of the same coin**: adjacency **list** vs. adjacency **matrix**, and when to choose each.

---

### 📝 Key Concepts (Glossary)

1. **Vertex (Node)**: A fundamental unit, like a point on a map.
2. **Edge**: A connection between two vertices.
3. **Directed** (*digraph*): Edges have an orientation (A → B).
4. **Undirected**: Edges don’t care about direction (A — B).
5. **Weighted**: Each edge carries a “cost” or “distance” (e.g., 5 km).
6. **Unweighted**: All edges are equal (just “there” or “not there”).

---

### 🔍 Representations

| Representation                      | Storage                           | Pros                                | Cons |
| ----------------------------------- | --------------------------------- | ----------------------------------- | ---- |
| **Adjacency List**                  | List of Lists / dict              | ✓ Space‑efficient for sparse graphs |      |
| ✓ Easy to iterate neighbors         | ✗ Slower “isConnected?” check     |                                     |      |
| ✗ Can be verbose to print           |                                   |                                     |      |
| **Adjacency Matrix**                | 2D List (V×V)                     | ✓ O(1) to check if edge exists      |      |
| ✓ Simple & compact for dense graphs | ✗ O(V²) space—even when few edges |                                     |      |
| ✗ Iterating neighbors is O(V)       |                                   |                                     |      |

---

### 🌱 Python Code Stubs

```python
from dataclasses import dataclass


# Represents an edge (optionally weighted)
@dataclass
class Edge:
    frm: int          # "from" is a reserved word in Python
    to: int
    weight: int = 1   # 1 if unweighted


# Graph using adjacency list & matrix
class Graph:
    def __init__(self, v: int, use_matrix: bool):
        self.v = v              # number of vertices
        self.adj_list = None    # adjacency list
        self.adj_matrix = None  # adjacency matrix

        if use_matrix:
            self.adj_matrix = [[0] * v for _ in range(v)]
        else:
            self.adj_list = [[] for _ in range(v)]

    # Add an undirected edge
    def add_edge(self, u: int, v: int, w: int) -> None:
        if self.adj_list is not None:
            self.adj_list[u].append(Edge(u, v, w))
            self.adj_list[v].append(Edge(v, u, w))
        if self.adj_matrix is not None:
            self.adj_matrix[u][v] = w
            self.adj_matrix[v][u] = w

    # Print adjacency list
    def print_adj_list(self) -> None:
        print("Adjacency List:")
        for i in range(self.v):
            print(f"{i}: ", end="")
            for e in self.adj_list[i]:
                print(f"→{e.to}({e.weight}) ", end="")
            print()

    # Print adjacency matrix
    def print_adj_matrix(self) -> None:
        print("Adjacency Matrix:")
        for row in self.adj_matrix:
            print(row)
```

---

### 🔨 Build & Traverse a Simple Graph

```python
def main():
    nodes = 5
    g_list = Graph(nodes, False)
    g_matrix = Graph(nodes, True)

    # Sample edges
    edges = [
        (0, 1, 1), (0, 2, 3),
        (1, 3, 2), (2, 3, 4),
        (3, 4, 5),
    ]
    for u, v, w in edges:
        g_list.add_edge(u, v, w)
        g_matrix.add_edge(u, v, w)

    # Visualize both representations
    g_list.print_adj_list()
    g_matrix.print_adj_matrix()


if __name__ == "__main__":
    main()
```

---

### 🖋️ Diagram (5‑Node Example)

```
   (0)
   / \
1 /   \3
 /     \
(1)──2─>(3)──5──(4)
  \
   2
    \
    (2)
```

* **List view**:

    * 0: →1(1) →2(3)
    * 1: →0(1) →3(2) →2(2)
    * …
* **Matrix view**:

    * Row 0: \[0, 1, 3, 0, 0]
    * Row 1: \[1, 0, 2, 2, 0]
    * …

---

