# LeetCode: 797
# Title: All Paths From Source to Target
# Difficulty: Medium
# Pattern: Graph DFS / Backtracking
# Time Complexity: O(2^N * N)
# Space Complexity: O(N)

from typing import List


class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        target = len(graph) - 1
        res = []

        def dfs(node, path):
            if node == target:
                res.append(list(path))
                return
            for neighbor in graph[node]:
                path.append(neighbor)
                dfs(neighbor, path)
                path.pop()

        dfs(0, [0])
        return res
