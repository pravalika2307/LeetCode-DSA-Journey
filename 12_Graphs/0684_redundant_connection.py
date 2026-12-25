# LeetCode: 684
# Title: Redundant Connection
# Difficulty: Medium
# Pattern: Union-Find
# Time Complexity: O(n * alpha(n))
# Space Complexity: O(n)

from typing import List


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = list(range(len(edges) + 1))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv:
                return [u, v]
            parent[ru] = rv
        return []
