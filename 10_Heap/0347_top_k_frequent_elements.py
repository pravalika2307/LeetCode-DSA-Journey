# LeetCode: 347
# Title: Top K Frequent Elements
# Difficulty: Medium
# Pattern: Heap / Bucket Sort
# Time Complexity: O(n log k)
# Space Complexity: O(n)

from collections import Counter
import heapq
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = []
        for val, freq in counts.items():
            heapq.heappush(heap, (freq, val))
            if len(heap) > k:
                heapq.heappop(heap)
        return [val for freq, val in heap]
