# Array & Matrix Patterns

Notes and common templates for Array and 2D Matrix problems in Python.

---

## 1. Core Principles

- Arrays provide $O(1)$ random access by index, but insertions and deletions in the middle cost $O(n)$.
- When dealing with subarrays, consider **Prefix Sums** ($O(1)$ range queries) or **Sliding Window** / **Two Pointers**.
- For 2D matrices, visualize coordinates as `(row, col)` with boundary guards `0 <= r < m and 0 <= c < n`.

---

## 2. Prefix Sum & Running Calculations

Allows answering range sum queries `sum(nums[i...j])` in $O(1)$ after $O(n)$ preprocessing.

### 1D Prefix Sum Template
```python
def prefix_sum(nums):
    prefix = [0] * (len(nums) + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    
    # Query sum in range [left, right]
    def query(left, right):
        return prefix[right + 1] - prefix[left]
    return query
```

### 2D Prefix Sum Template
```python
def matrix_prefix_sum(matrix):
    m, n = len(matrix), len(matrix[0])
    p = [[0] * (n + 1) for _ in range(m + 1)]
    for r in range(m):
        for c in range(n):
            p[r + 1][c + 1] = matrix[r][c] + p[r][c + 1] + p[r + 1][c] - p[r][c]
            
    def query(r1, c1, r2, c2):
        return p[r2 + 1][c2 + 1] - p[r1][c2 + 1] - p[r2 + 1][c1] + p[r1][c1]
    return query
```

---

## 3. Kadane's Algorithm (Maximum Subarray)

Computes the maximum subarray sum in $O(n)$ time and $O(1)$ space.

```python
def max_sub_array(nums):
    current_sum = max_sum = nums[0]
    for x in nums[1:]:
        current_sum = max(x, current_sum + x)
        max_sum = max(max_sum, current_sum)
    return max_sum
```

---

## 4. In-Place Array Mutation & Cyclic Indexing

When $O(1)$ auxiliary space is required and elements are in range `[1, n]`:
- Use indices as hash keys (e.g. negating values: `nums[abs(x) - 1] = -abs(nums[abs(x) - 1])`).
- **First Missing Positive (LeetCode 41):** Place each value `x` into its correct index `x - 1` via swapping.

### First Missing Positive Template
```python
def first_missing_positive(nums):
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            target_idx = nums[i] - 1
            nums[i], nums[target_idx] = nums[target_idx], nums[i]
            
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1
```

---

## 5. Matrix Traversal Patterns

- **Spiral Matrix (LeetCode 54):** Maintain 4 boundaries (`top`, `bottom`, `left`, `right`) and contract inward.
- **Rotate Image (LeetCode 48):** Transpose the matrix (`matrix[i][j] = matrix[j][i]`) then reverse each row.
- **Set Matrix Zeroes (LeetCode 73):** Use the first row and first column as marker flags to achieve $O(1)$ extra space.
