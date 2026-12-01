# LeetCode: 101
# Title: Symmetric Tree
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
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        def is_mirror(t1, t2):
            if not t1 and not t2:
                return True
            if not t1 or not t2 or t1.val != t2.val:
                return False
            return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)
        return is_mirror(root.left, root.right)
