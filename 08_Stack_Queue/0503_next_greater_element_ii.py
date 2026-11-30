# LeetCode: 503
# Title: Next Greater Element II
# Difficulty: Medium
# Pattern: Monotonic Stack (Circular Array)
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        stack = []
        for i in range(2 * n):
            idx = i % n
            while stack and nums[stack[-1]] < nums[idx]:
                res[stack.pop()] = nums[idx]
            if i < n:
                stack.append(idx)
        return res
