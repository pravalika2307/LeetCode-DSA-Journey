# LeetCode: 257
# Title: Binary Tree Paths
# Difficulty: Easy
# Pattern: Tree DFS
# Time Complexity: O(n)
# Space Complexity: O(h)

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        if not root:
            return []
        paths = []
        def dfs(node, current):
            if not node.left and not node.right:
                paths.append(current + str(node.val))
                return
            if node.left:
                dfs(node.left, current + str(node.val) + "->")
            if node.right:
                dfs(node.right, current + str(node.val) + "->")
        dfs(root, "")
        return paths
