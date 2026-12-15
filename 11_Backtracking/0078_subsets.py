# LeetCode: 78
# Title: Subsets
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(n * 2^n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(start, path):
            res.append(list(path))
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
        backtrack(0, [])
        return res
