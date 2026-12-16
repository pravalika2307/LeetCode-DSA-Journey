# LeetCode: 79
# Title: Word Search
# Difficulty: Medium
# Pattern: Backtracking / DFS
# Time Complexity: O(m * n * 4^L)
# Space Complexity: O(L)

from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, idx):
            if idx == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
                return False
            temp = board[r][c]
            board[r][c] = "#"
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if dfs(r + dr, c + dc, idx + 1):
                    board[r][c] = temp
                    return True
            board[r][c] = temp
            return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
