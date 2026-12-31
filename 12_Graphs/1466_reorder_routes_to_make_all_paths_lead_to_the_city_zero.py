# LeetCode: 1466
# Title: Reorder Routes to Make All Paths Lead to the City Zero
# Difficulty: Medium
# Pattern: Graph DFS / Tree Traversal
# Time Complexity: O(n)
# Space Complexity: O(n)

from collections import defaultdict
from typing import List


class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        adj = defaultdict(list)
        for u, v in connections:
            adj[u].append((v, 1))  # original direction requires reorder
            adj[v].append((u, 0))  # reverse direction already points toward root

        self.changes = 0

        def dfs(node, parent):
            for neighbor, cost in adj[node]:
                if neighbor != parent:
                    self.changes += cost
                    dfs(neighbor, node)

        dfs(0, -1)
        return self.changes
