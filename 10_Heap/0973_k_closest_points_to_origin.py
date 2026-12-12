# LeetCode: 973
# Title: K Closest Points to Origin
# Difficulty: Medium
# Pattern: Max-Heap / Quickselect
# Time Complexity: O(n log k)
# Space Complexity: O(k)

import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            dist = -(x * x + y * y)
            heapq.heappush(heap, (dist, [x, y]))
            if len(heap) > k:
                heapq.heappop(heap)
        return [pt for dist, pt in heap]
