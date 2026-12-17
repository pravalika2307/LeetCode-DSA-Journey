# LeetCode: 93
# Title: Restore IP Addresses
# Difficulty: Medium
# Pattern: Backtracking
# Time Complexity: O(1) bounded by 3^4
# Space Complexity: O(1)

from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []
        def backtrack(start, parts):
            if len(parts) == 4:
                if start == len(s):
                    res.append(".".join(parts))
                return
            for length in range(1, 4):
                if start + length > len(s):
                    break
                part = s[start:start + length]
                if (len(part) > 1 and part[0] == '0') or int(part) > 255:
                    continue
                backtrack(start + length, parts + [part])
        backtrack(0, [])
        return res
