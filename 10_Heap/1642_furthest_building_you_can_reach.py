# LeetCode: 1642
# Title: Furthest Building You Can Reach
# Difficulty: Medium
# Pattern: Min-Heap / Greedy
# Time Complexity: O(n log ladders)
# Space Complexity: O(ladders)

import heapq
from typing import List


class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        ladder_allocations = []
        for i in range(len(heights) - 1):
            diff = heights[i + 1] - heights[i]
            if diff > 0:
                heapq.heappush(ladder_allocations, diff)
                if len(ladder_allocations) > ladders:
                    bricks -= heapq.heappop(ladder_allocations)
                if bricks < 0:
                    return i
        return len(heights) - 1
