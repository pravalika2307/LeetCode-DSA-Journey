# LeetCode: 145
# Title: Binary Tree Postorder Traversal
# Difficulty: Easy
# Pattern: Tree Traversal / DFS
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            dfs(node.right)
            res.append(node.val)
        dfs(root)
        return res
