# LeetCode: 261
# Title: Graph Valid Tree
# Difficulty: Medium
# Pattern: Union-Find / Graph BFS
# Time Complexity: O(V + E)
# Space Complexity: O(V)

from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        parent = list(range(n))

        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        for u, v in edges:
            root_u = find(u)
            root_v = find(v)
            if root_u == root_v:
                return False
            parent[root_u] = root_v
        return True
