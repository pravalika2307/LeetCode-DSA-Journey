# LeetCode: 64
# Title: Minimum Path Sum
# Difficulty: Medium
# Pattern: 2D Dynamic Programming
# Time Complexity: O(m * n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [float('inf')] * n
        dp[0] = 0

        for r in range(m):
            dp[0] += grid[r][0]
            for c in range(1, n):
                dp[c] = min(dp[c], dp[c - 1]) + grid[r][c]
        return dp[-1]
