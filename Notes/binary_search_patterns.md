# Binary Search Patterns

Notes and common templates for Binary Search and Search on Answer Space in Python.

---

## 1. Core Principles

Binary Search reduces search spaces from $O(n)$ to $O(\log n)$ by discarding half the candidates at each step.
- Key prerequisite: The search space or condition must be **monotonic** (e.g., sorted array, or a boolean function $f(x)$ that transitions once from `False` to `True`).
- Prevent integer overflow: In Python integers have arbitrary precision, but standard convention is `mid = left + (right - left) // 2`.

---

## 2. Standard Binary Search Template

```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

---

## 3. Boundary Search (Lower & Upper Bound)

### First Element Satisfying Condition (Lower Bound / `bisect_left`)
Find first index where `nums[i] >= target`:
```python
def lower_bound(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] >= target:
            right = mid  # mid could be answer
        else:
            left = mid + 1
    return left
```

### First Element Exceeding Condition (Upper Bound / `bisect_right`)
Find first index where `nums[i] > target`:
```python
def upper_bound(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > target:
            right = mid
        else:
            left = mid + 1
    return left
```

---

## 4. Binary Search on Answer Space

When asked to "minimize the maximum" or "maximize the minimum", search over possible numerical answers rather than indices.

### General Answer Search Template
```python
def minimize_feasible_answer(low, high, is_valid_fn):
    left, right = low, high
    ans = right
    
    while left <= right:
        mid = left + (right - left) // 2
        if is_valid_fn(mid):
            ans = mid         # Feasible, try to find a smaller valid answer
            right = mid - 1
        else:
            left = mid + 1    # Infeasible, answer must be larger
            
    return ans
```

### Classic Problems
- **Koko Eating Bananas (LeetCode 875):** Search speed $k \in [1, \max(\text{piles})]$. Feasibility: `sum(ceil(p / k)) <= h`.
- **Capacity To Ship Packages Within D Days (LeetCode 1011):** Search capacity $c \in [\max(\text{weights}), \sum \text{weights}]$.
- **Split Array Largest Sum (LeetCode 410):** Search max subarray sum $s \in [\max(\text{nums}), \sum \text{nums}]$.

---

## 5. Rotated Sorted Array

In a rotated sorted array without duplicates, at least one half (`[left...mid]` or `[mid...right]`) is always strictly sorted.

```python
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
                
    return -1
```
