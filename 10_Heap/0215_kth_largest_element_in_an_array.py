# LeetCode: 215
# Title: Kth Largest Element in an Array
# Difficulty: Medium
# Pattern: Heap / Priority Queue
# Time Complexity: O(n log k)
# Space Complexity: O(k)

import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = []
        for x in nums:
            heapq.heappush(min_heap, x)
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        return min_heap[0]
