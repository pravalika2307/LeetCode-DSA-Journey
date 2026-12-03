# LeetCode: 106
# Title: Construct Binary Tree from Inorder and Postorder Traversal
# Difficulty: Medium
# Pattern: Tree DFS / Divide and Conquer
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        in_map = {val: idx for idx, val in enumerate(inorder)}

        def helper(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            val = postorder.pop()
            root = TreeNode(val)
            mid = in_map[val]
            root.right = helper(mid + 1, right)
            root.left = helper(left, mid - 1)
            return root

        return helper(0, len(inorder) - 1)
