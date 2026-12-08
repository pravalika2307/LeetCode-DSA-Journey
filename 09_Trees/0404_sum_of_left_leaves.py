# LeetCode: 404
# Title: Sum of Left Leaves
# Difficulty: Easy
# Pattern: Tree DFS
# Time Complexity: O(n)
# Space Complexity: O(h)

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        ans = 0
        if root.left and not root.left.left and not root.left.right:
            ans += root.left.val
        return ans + self.sumOfLeftLeaves(root.left) + self.sumOfLeftLeaves(root.right)
