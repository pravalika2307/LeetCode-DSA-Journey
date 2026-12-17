# LeetCode: 131
# Title: Palindrome Partitioning
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(n * 2^n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def is_palindrome(sub):
            return sub == sub[::-1]

        def backtrack(start, path):
            if start == len(s):
                res.append(list(path))
                return
            for end in range(start + 1, len(s) + 1):
                piece = s[start:end]
                if is_palindrome(piece):
                    path.append(piece)
                    backtrack(end, path)
                    path.pop()
        backtrack(0, [])
        return res
