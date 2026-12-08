# LeetCode: 173
# Title: Binary Search Tree Iterator
# Difficulty: Medium
# Pattern: BST / Stack Iterator
# Time Complexity: O(1) amortized
# Space Complexity: O(h)

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        top = self.stack.pop()
        if top.right:
            self._push_left(top.right)
        return top.val

    def hasNext(self) -> bool:
        return len(self.stack) > 0
