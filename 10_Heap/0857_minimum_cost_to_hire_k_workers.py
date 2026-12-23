# LeetCode: 857
# Title: Minimum Cost to Hire K Workers
# Difficulty: Hard
# Pattern: Heap / Greedy
# Time Complexity: O(n log n + n log k)
# Space Complexity: O(n + k)

import heapq
from typing import List


class Solution:
    def mincostToHireWorkers(self, quality: List[int], wage: List[int], k: int) -> float:
        workers = sorted([(w / q, q) for q, w in zip(quality, wage)])
        max_heap = []
        total_q = 0
        min_cost = float('inf')

        for ratio, q in workers:
            heapq.heappush(max_heap, -q)
            total_q += q
            if len(max_heap) > k:
                total_q += heapq.heappop(max_heap)
            if len(max_heap) == k:
                min_cost = min(min_cost, total_q * ratio)

        return float(min_cost)
