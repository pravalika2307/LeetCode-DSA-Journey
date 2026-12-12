# LeetCode: 703
# Title: Kth Largest Element in a Stream
# Difficulty: Easy
# Pattern: Min-Heap
# Time Complexity: O(log k) per add()
# Space Complexity: O(k)

import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
