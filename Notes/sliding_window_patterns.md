# Sliding Window Patterns

Notes and common templates for Sliding Window problems in Python.

---

## 1. Core Principles

The Sliding Window pattern is used for finding contiguous subsegments (subarrays or substrings) that satisfy given constraints.
- **Fixed Window Size $K$:** Window expands to size $K$ and then slides forward by adding the incoming element and removing the outgoing element each step.
- **Variable Window Size (Dynamic):**
  - **Expand** `right` pointer to include new elements until a constraint is violated or satisfied.
  - **Shrink** `left` pointer to restore valid state or minimize length.
  - Overall time complexity is $O(n)$ because both `left` and `right` traverse the array at most once.

---

## 2. Fixed-Size Sliding Window

### Template
```python
def fixed_sliding_window(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]  # Add incoming, subtract outgoing
        max_sum = max(max_sum, window_sum)
        
    return max_sum
```

---

## 3. Dynamic Sliding Window (Maximize Window)

### Longest Substring Without Repeating Characters (LeetCode 3)
```python
def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    max_len = 0
    
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        max_len = max(max_len, right - left + 1)
        
    return max_len
```

---

## 4. Dynamic Sliding Window (Minimize Window)

### Minimum Size Subarray Sum (LeetCode 209)
```python
def min_sub_array_len(target: int, nums) -> int:
    left = 0
    current_sum = 0
    min_len = float('inf')
    
    for right in range(len(nums)):
        current_sum += nums[right]
        while current_sum >= target:
            min_len = min(min_len, right - left + 1)
            current_sum -= nums[left]
            left += 1
            
    return min_len if min_len != float('inf') else 0
```

---

## 5. Exact Count via `atMost(K) - atMost(K - 1)`

When asked for subarrays with **exactly $K$** distinct elements (LeetCode 992) or odd numbers (LeetCode 1248):
$$\text{count(exact } K) = \text{count(at most } K) - \text{count(at most } K - 1)$$

```python
def subarrays_with_k_distinct(nums, k: int) -> int:
    def at_most(k_limit):
        from collections import defaultdict
        count = defaultdict(int)
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            if count[val] == 0:
                k_limit -= 1
            count[val] += 1
            while k_limit < 0:
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    k_limit += 1
                left += 1
            ans += right - left + 1
        return ans

    return at_most(k) - at_most(k - 1)
```

---

## 6. Monotonic Deque for Sliding Window Maximum (LeetCode 239)

Maintain elements in strictly decreasing order in a deque:
```python
from collections import deque

def max_sliding_window(nums, k: int):
    q = deque()  # Stores indices
    res = []
    
    for i, x in enumerate(nums):
        # Remove elements outside current window
        if q and q[0] <= i - k:
            q.popleft()
        # Maintain monotonic decreasing order
        while q and nums[q[-1]] < x:
            q.pop()
        q.append(i)
        
        if i >= k - 1:
            res.append(nums[q[0]])
            
    return res
```
