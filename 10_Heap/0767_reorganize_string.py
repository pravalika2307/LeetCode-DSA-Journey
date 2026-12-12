# LeetCode: 767
# Title: Reorganize String
# Difficulty: Medium
# Pattern: Max-Heap / Greedy
# Time Complexity: O(n log A) where A is alphabet size
# Space Complexity: O(A)

from collections import Counter
import heapq


class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        heap = [(-count, ch) for ch, count in counts.items()]
        heapq.heapify(heap)

        prev_count, prev_ch = 0, ""
        res = []
        while heap:
            count, ch = heapq.heappop(heap)
            res.append(ch)
            if prev_count < 0:
                heapq.heappush(heap, (prev_count, prev_ch))
            prev_count = count + 1
            prev_ch = ch

        result = "".join(res)
        return result if len(result) == len(s) else ""
