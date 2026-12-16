# LeetCode: 90
# Title: Subsets II
# Difficulty: Medium
# Pattern: Backtracking (Deduplication)
# Time Complexity: O(n * 2^n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        def backtrack(start, path):
            res.append(list(path))
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
        backtrack(0, [])
        return res
