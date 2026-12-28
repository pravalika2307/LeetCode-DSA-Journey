# LeetCode: 785
# Title: Is Graph Bipartite?
# Difficulty: Medium
# Pattern: Graph Coloring / BFS
# Time Complexity: O(V + E)
# Space Complexity: O(V)

from collections import deque
from typing import List


class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color = {}
        for node in range(len(graph)):
            if node not in color:
                color[node] = 0
                queue = deque([node])
                while queue:
                    curr = queue.popleft()
                    for neighbor in graph[curr]:
                        if neighbor not in color:
                            color[neighbor] = 1 - color[curr]
                            queue.append(neighbor)
                        elif color[neighbor] == color[curr]:
                            return False
        return True
