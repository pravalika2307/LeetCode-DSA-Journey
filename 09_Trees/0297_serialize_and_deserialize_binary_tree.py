# LeetCode: 297
# Title: Serialize and Deserialize Binary Tree
# Difficulty: Hard
# Pattern: Tree BFS / Serialization
# Time Complexity: O(n)
# Space Complexity: O(n)

from collections import deque


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Codec:
    def serialize(self, root):
        if not root:
            return ""
        q = deque([root])
        res = []
        while q:
            node = q.popleft()
            if node:
                res.append(str(node.val))
                q.append(node.left)
                q.append(node.right)
            else:
                res.append("#")
        return ",".join(res)

    def deserialize(self, data):
        if not data:
            return None
        nodes = data.split(",")
        root = TreeNode(int(nodes[0]))
        q = deque([root])
        idx = 1
        while q and idx < len(nodes):
            curr = q.popleft()
            if nodes[idx] != "#":
                curr.left = TreeNode(int(nodes[idx]))
                q.append(curr.left)
            idx += 1
            if idx < len(nodes) and nodes[idx] != "#":
                curr.right = TreeNode(int(nodes[idx]))
                q.append(curr.right)
            idx += 1
        return root
