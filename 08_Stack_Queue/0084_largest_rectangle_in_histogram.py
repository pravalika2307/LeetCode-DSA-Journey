# LeetCode: 84
# Title: Largest Rectangle in Histogram
# Difficulty: Hard
# Pattern: Monotonic Stack
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        heights = heights + [0]
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, prev_h = stack.pop()
                max_area = max(max_area, prev_h * (i - idx))
                start = idx
            stack.append((start, h))
        return max_area
