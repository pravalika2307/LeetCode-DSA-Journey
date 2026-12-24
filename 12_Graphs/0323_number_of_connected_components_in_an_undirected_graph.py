# LeetCode: 323
# Title: Number of Connected Components in an Undirected Graph
# Difficulty: Medium
# Pattern: Union-Find
# Time Complexity: O(E * alpha(V))
# Space Complexity: O(V)

from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        self.count = n

        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                self.count -= 1

        for u, v in edges:
            union(u, v)

        return self.count
