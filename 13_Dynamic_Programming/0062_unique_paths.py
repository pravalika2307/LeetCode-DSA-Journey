# LeetCode: 62
# Title: Unique Paths
# Difficulty: Medium
# Pattern: 2D Dynamic Programming / Combinatorics
# Time Complexity: O(m * n)
# Space Complexity: O(n)


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n
        for _ in range(m - 1):
            new_row = [1] * n
            for j in range(1, n):
                new_row[j] = new_row[j - 1] + row[j]
            row = new_row
        return row[-1]
