# LeetCode: 739
# Title: Daily Temperatures
# Difficulty: Medium
# Pattern: Monotonic Stack
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prev_i = stack.pop()
                ans[prev_i] = i - prev_i
            stack.append(i)
        return ans
