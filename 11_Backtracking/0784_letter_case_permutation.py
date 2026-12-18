# LeetCode: 784
# Title: Letter Case Permutation
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(n * 2^n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        res = []
        def backtrack(idx, path):
            if idx == len(s):
                res.append("".join(path))
                return
            ch = s[idx]
            if ch.isalpha():
                path.append(ch.lower())
                backtrack(idx + 1, path)
                path.pop()
                path.append(ch.upper())
                backtrack(idx + 1, path)
                path.pop()
            else:
                path.append(ch)
                backtrack(idx + 1, path)
                path.pop()
        backtrack(0, [])
        return res
