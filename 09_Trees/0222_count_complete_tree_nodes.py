# LeetCode: 222
# Title: Count Complete Tree Nodes
# Difficulty: Easy
# Pattern: Tree / Binary Search
# Time Complexity: O(log^2 n)
# Space Complexity: O(log n)

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        left_h = 0
        curr = root
        while curr:
            left_h += 1
            curr = curr.left
        right_h = 0
        curr = root
        while curr:
            right_h += 1
            curr = curr.right
        if left_h == right_h:
            return (1 << left_h) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
