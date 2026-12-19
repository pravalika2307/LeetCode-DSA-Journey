# Backtracking & Heap Patterns

Notes on backtracking decision trees and priority queue patterns in Python.

---

## 1. Backtracking Template

Backtracking explores all potential candidate solutions by building incrementally and abandoning candidates that fail constraints.

### Standard Template
```python
def backtrack(start, path, result):
    # Base case: valid solution found
    if is_solution(path):
        result.append(list(path))
        return

    for i in range(start, len(candidates)):
        if not is_valid(candidates[i]):
            continue

        # Choose
        path.append(candidates[i])
        # Explore
        backtrack(i + 1, path, result)  # (or i if elements can be reused)
        # Unchoose
        path.pop()
```

### Common Variants
- **Subsets (LeetCode 78):** Every state in the tree is a valid subset.
- **Subsets II (LeetCode 90):** Sort first; skip duplicates with `if i > start and nums[i] == nums[i-1]: continue`.
- **Combinations (LeetCode 77):** Stop when `len(path) == k`. Prune loop range `n + 1 - (k - len(path)) + 1`.
- **Word Search / Grid DFS (LeetCode 79):** Mark visited in-place with `#` and restore after DFS.

---

## 2. Heap / Priority Queue Patterns

Python's `heapq` module implements a **min-heap** by default.

### Key Heap Techniques
- **Top K Elements:** Maintain a min-heap of size $K$. When size exceeds $K$, pop the smallest element. At the end, the heap contains the $K$ largest elements in $O(N \log K)$.
- **Max-Heap in Python:** Negate values on push and negate back on pop (`-val`).
- **Two-Heap Pattern (LeetCode 295 - Median Finder):**
  - `small`: max-heap storing the smaller half of numbers.
  - `large`: min-heap storing the larger half of numbers.
  - Keep sizes balanced (`len(small) == len(large)` or `len(small) == len(large) + 1`).
