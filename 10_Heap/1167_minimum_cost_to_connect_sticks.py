# LeetCode: 1167
# Title: Minimum Cost to Connect Sticks
# Difficulty: Medium
# Pattern: Min-Heap / Greedy
# Time Complexity: O(n log n)
# Space Complexity: O(n)

import heapq
from typing import List


class Solution:
    def connectSticks(self, sticks: List[int]) -> int:
        heapq.heapify(sticks)
        total_cost = 0
        while len(sticks) > 1:
            first = heapq.heappop(sticks)
            second = heapq.heappop(sticks)
            cost = first + second
            total_cost += cost
            heapq.heappush(sticks, cost)
        return total_cost
