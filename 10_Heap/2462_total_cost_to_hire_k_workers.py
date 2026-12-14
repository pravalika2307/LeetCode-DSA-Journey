# LeetCode: 2462
# Title: Total Cost to Hire K Workers
# Difficulty: Medium
# Pattern: Two Heaps / Priority Queue
# Time Complexity: O(k log candidates)
# Space Complexity: O(candidates)

import heapq
from typing import List


class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        n = len(costs)
        i = candidates
        j = n - candidates - 1
        head_workers = costs[:candidates]
        tail_workers = costs[max(candidates, n - candidates):]
        heapq.heapify(head_workers)
        heapq.heapify(tail_workers)

        ans = 0
        for _ in range(k):
            if not tail_workers or (head_workers and head_workers[0] <= tail_workers[0]):
                ans += heapq.heappop(head_workers)
                if i <= j:
                    heapq.heappush(head_workers, costs[i])
                    i += 1
            else:
                ans += heapq.heappop(tail_workers)
                if i <= j:
                    heapq.heappush(tail_workers, costs[j])
                    j -= 1
        return ans
