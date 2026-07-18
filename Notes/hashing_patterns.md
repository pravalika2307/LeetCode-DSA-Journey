# Hashing & Frequency Map Patterns

Notes and common templates for Hash Table, Hash Set, and Frequency Map problems in Python.

---

## 1. Core Principles

- Hash tables (`dict` / `set` in Python) provide average $O(1)$ lookups, insertions, and deletions.
- Primary use cases:
  1. **Complement Lookups:** Check if target partner `target - x` exists.
  2. **Frequency Counting:** Track occurrences of elements with `collections.Counter` or `collections.defaultdict(int)`.
  3. **Prefix Sum + Hash Map:** Count subarrays matching specific sum criteria in $O(n)$ time.
  4. **Bijective Mapping:** Verify one-to-one character mappings (Isomorphic Strings, Word Pattern).

---

## 2. Complement Lookup (Two Sum Pattern)

Instead of comparing every pair with nested loops in $O(n^2)$, store previously seen numbers in a hash map for $O(n)$ solution.

```python
def two_sum(nums, target):
    seen = {}  # val -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

---

## 3. Prefix Sum + Hash Map Pattern

Used to count or find subarrays whose sum equals $k$, or has specific remainder properties.

### Subarray Sum Equals K (LeetCode 560)
The equation $\text{prefix}[j] - \text{prefix}[i] = k$ rearranges to $\text{prefix}[i] = \text{prefix}[j] - k$.
```python
from collections import defaultdict

def subarray_sum(nums, k: int) -> int:
    prefix_counts = defaultdict(int)
    prefix_counts[0] = 1  # Base case: empty prefix has sum 0
    
    current_sum = 0
    total_count = 0
    
    for x in nums:
        current_sum += x
        target = current_sum - k
        if target in prefix_counts:
            total_count += prefix_counts[target]
        prefix_counts[current_sum] += 1
        
    return total_count
```

### Contiguous Array (LeetCode 525 - Equal 0s and 1s)
Treat `0` as `-1` and `1` as `+1`. If prefix sum repeats at index $j$ as it was at index $i$, then subarray `nums[i+1...j]` has equal count of 0s and 1s.
```python
def find_max_length(nums) -> int:
    first_seen = {0: -1}
    max_len = current_sum = 0
    
    for i, x in enumerate(nums):
        current_sum += 1 if x == 1 else -1
        if current_sum in first_seen:
            max_len = max(max_len, i - first_seen[current_sum])
        else:
            first_seen[current_sum] = i
            
    return max_len
```

---

## 4. Bijective Mapping (Two-Way Hash)

Ensure both forward mapping `s -> t` and backward mapping `t -> s` are unique.

```python
def is_isomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
        
    map_s_to_t = {}
    map_t_to_s = {}
    
    for ch_s, ch_t in zip(s, t):
        if (ch_s in map_s_to_t and map_s_to_t[ch_s] != ch_t) or \
           (ch_t in map_t_to_s and map_t_to_s[ch_t] != ch_s):
            return False
        map_s_to_t[ch_s] = ch_t
        map_t_to_s[ch_t] = ch_s
        
    return True
```
