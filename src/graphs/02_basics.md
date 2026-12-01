🌿✨ **Session 1.2: Depth‑First Search (DFS)** ✨🌿

---

### 📝 Core Ideas

1. **Recursive DFS**:

    * Dive deep: call DFS on each unvisited neighbor.
    * Backtrack naturally as the call stack unwinds.
2. **Iterative DFS**:

    * Simulate recursion with an explicit **stack** (a Python `list`).
    * Handy when recursion depth is a worry.
3. **Visited List / Set**:

    * Prevent infinite loops by marking vertices.
4. **Connected Components**:

    * Run DFS from every unvisited vertex—each launch marks a new component.

---

### 🌱 Python Implementation

```python
class GraphDFS:
    def __init__(self, v: int):
        self.v = v
        self.adj_list = [[] for _ in range(v)]

    def add_edge(self, u: int, v: int) -> None:
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)  # remove for directed

    # Recursive DFS
    def dfs_recursive(self, u: int, visited: list[bool]) -> None:
        visited[u] = True
        print(u, end=" ")
        for v in self.adj_list[u]:
            if not visited[v]:
                self.dfs_recursive(v, visited)

    # Iterative DFS
    def dfs_iterative(self, start: int) -> None:
        visited = [False] * self.v
        stack = [start]

        while stack:
            u = stack.pop()
            if not visited[u]:
                visited[u] = True
                print(u, end=" ")
                # Push neighbors (in reverse order to match recursive)
                for v in reversed(self.adj_list[u]):
                    if not visited[v]:
                        stack.append(v)

    # Count connected components
    def count_components(self) -> int:
        visited = [False] * self.v
        count = 0
        for i in range(self.v):
            if not visited[i]:
                count += 1
                print(f"Component {count}: ", end="")
                self.dfs_recursive(i, visited)
                print()
        return count


# Demo
if __name__ == "__main__":
    g = GraphDFS(6)
    edges = [
        (0, 1), (0, 2), (1, 3),
        (2, 3), (4, 5),
    ]
    for u, v in edges:
        g.add_edge(u, v)

    print("Recursive DFS from 0: ", end="")
    g.dfs_recursive(0, [False] * g.v)
    print()

    print("Iterative DFS from 0: ", end="")
    g.dfs_iterative(0)
    print("\n")

    comps = g.count_components()
    print("Total components:", comps)
```

---

### 🖋️ Diagram (Sample Graph & DFS Tree)

```
    0──1
    │  │
    2──3

    4──5
```

* **DFS Recursive (from 0)**: 0 → 1 → 3 → 2
* **Component Trees**:

    * Component 1: (0, 1, 3, 2)
    * Component 2: (4, 5)

---

🌾✨ **Session 2.1: Breadth‑First Search (BFS)** ✨🌾

---

### 🌊 The Essence of BFS

Imagine dropping a pebble in a still pond. Ripples spread evenly in all directions, reaching every point at the same “distance” before moving on. That’s BFS in a graph: from a chosen start node, you visit every neighbor, then every neighbor of those neighbors, and so on—never leaping deeper until every node at the current depth is explored.

---

### 📜 Step‑by‑Step Journey

1. **Initialize**

    * Mark all vertices as unvisited.
    * Prepare an empty **queue** (`collections.deque`).
2. **Start Point**

    * Choose a source node; mark it visited and enqueue it.
3. **Wave Expansion**

    * **While** the queue isn’t empty:

        1. **Dequeue** the front node (call it “current”).
        2. **Process**: record its value, or update distance.
        3. **Enqueue Neighbors**: for each adjacent node not yet visited, mark it visited and enqueue.
4. **Completion**

    * When the queue drains, every vertex reachable from the source has been touched in order of increasing distance.

---

### 🌟 Why BFS Shines

* **Shortest Path in Unweighted Graphs**
  Each layer you traverse increments the distance by exactly one edge. The first time you reach a target, you’ve found the shortest route.
* **Connectivity & Components**
  Run BFS from an unvisited node; all nodes you reach form one connected component.
* **Level‑Order Traversal**
  Ideal for scenarios where you must process or group nodes by their “depth”—for example, in social networks (friends of friends), organizational charts, or puzzle solvers.

---

### 🕰️ Complexity & Considerations

* **Time**: O(V + E) — every vertex and edge is considered at most once.
* **Space**: O(V) for the queue and visited markers.
* **Trade‑off vs. DFS**

    * BFS uses more memory (holds an entire frontier), but guarantees minimal steps to targets.
    * DFS uses less immediate memory but dives deep, which can miss the shallow shortest path.

---

### ✨ Real‑World Inspirations

* **GPS Navigation**: Finding the fewest turns on a grid‑like street map.
* **Peer‑to‑Peer Networks**: Broadcasting a message in layers so every peer hears it in the fewest hops.
* **AI Pathfinding**: Early moves in maze‑solving games to guarantee shortest moves.

---
