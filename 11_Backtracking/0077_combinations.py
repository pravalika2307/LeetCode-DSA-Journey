# LeetCode: 77
# Title: Combinations
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(k * C(n, k))
# Space Complexity: O(k)

from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def backtrack(start, current):
            if len(current) == k:
                res.append(list(current))
                return
            for i in range(start, n + 1 - (k - len(current)) + 1):
                current.append(i)
                backtrack(i + 1, current)
                current.pop()
        backtrack(1, [])
        return res
