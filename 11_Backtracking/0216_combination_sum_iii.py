# LeetCode: 216
# Title: Combination Sum III
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(C(9, k))
# Space Complexity: O(k)

from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        def backtrack(start, path, target):
            if len(path) == k:
                if target == 0:
                    res.append(list(path))
                return
            for num in range(start, 10):
                if num > target:
                    break
                path.append(num)
                backtrack(num + 1, path, target - num)
                path.pop()
        backtrack(1, [], n)
        return res
