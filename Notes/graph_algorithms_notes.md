# Graph Algorithms & Traversal Patterns

Notes on Graph representations, traversals, and cycle detection in Python.

---

## 1. Graph Representations

In Python, an adjacency list using `collections.defaultdict(list)` is standard:
```python
from collections import defaultdict
adj = defaultdict(list)
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)  # undirected
```

---

## 2. BFS vs DFS for Graphs

| Algorithm | Best For | Data Structure |
| :--- | :--- | :--- |
| **BFS** | Shortest path in unweighted graphs, multi-source flood fill | `collections.deque` |
| **DFS** | Connected components, cycle detection, path existence | Recursion / Stack |

### Multi-source BFS Template (Rotting Oranges - LeetCode 994)
```python
from collections import deque

def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    time = 0
    while q and fresh > 0:
        time += 1
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
    return time if fresh == 0 else -1
```

---

## 3. Topological Sort (Kahn's Algorithm)

Used for Directed Acyclic Graphs (DAG) to determine dependency order (e.g. Course Schedule):
1. Compute in-degree for every vertex.
2. Initialize queue with vertices having `in_degree == 0`.
3. Process vertices; reduce in-degree of neighbors; add neighbors with `in_degree == 0` to queue.
4. If processed count matches total vertices, no cycle exists.

---

## 4. Disjoint Set Union (Union-Find)

Optimal for dynamic connectivity and finding redundant connections in $O(lpha(N))$:
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # cycle detected
        self.parent[rx] = ry
        return True
```
