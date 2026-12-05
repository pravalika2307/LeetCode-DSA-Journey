# Binary Tree & BST Patterns

Notes on common patterns and templates for Tree problems in Python.

---

## 1. Tree Traversals

### DFS Traversals (Recursive)
- **Inorder (Left -> Node -> Right):** Crucial for BSTs because it yields sorted values.
- **Preorder (Node -> Left -> Right):** Useful for serialization and copying trees.
- **Postorder (Left -> Right -> Node):** Best for bottom-up calculations (e.g., diameter, maximum path sum).

### BFS / Level Order Traversal Template
```python
from collections import deque

def level_order(root):
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res
```

---

## 2. Bottom-Up Recursion (Postorder)

When the current node's answer depends on its children's answers.

### Max Depth / Height
```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### Diameter of Binary Tree
```python
def diameter_of_binary_tree(root):
    diameter = 0
    def dfs(node):
        nonlocal diameter
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        diameter = max(diameter, left + right)
        return 1 + max(left, right)
    dfs(root)
    return diameter
```

---

## 3. Binary Search Tree (BST) Properties

1. **Ordering Rule:** `left.val < node.val < right.val` for all subtrees.
2. **Validation:** Pass `(low, high)` ranges down recursively:
```python
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if not root:
        return True
    if not (low < root.val < high):
        return False
    return is_valid_bst(root.left, low, root.val) and is_valid_bst(root.right, root.val, high)
```
3. **Lowest Common Ancestor in BST:**
   - If both `p` and `q` are smaller, search left.
   - If both are greater, search right.
   - Otherwise, the current node is the LCA split point.
