# String Manipulation Patterns

Notes and common templates for String processing, matching, and transformation problems in Python.

---

## 1. Core Principles

- In Python, strings are **immutable**. Concatenating strings in a loop creates new string copies, resulting in $O(n^2)$ time. Always accumulate characters in a `list` and use `''.join(...)`.
- Character frequency counting can be done using `collections.Counter` or a fixed-size array of length 26 (`[0] * 26`) for lowercase English letters.
- Common techniques include Two Pointers (palindromes), Hash Tables (anagrams, isomorphic strings), and Rolling Hash / KMP for substring search.

---

## 2. Palindrome Patterns

### Two-Pointer Verification & Expansion
```python
def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```

### Expand Around Center (LeetCode 5 & 647)
Every palindrome has either an odd center `(i, i)` or an even center `(i, i + 1)`.
```python
def count_palindromic_substrings(s: str) -> int:
    def expand(left: int, right: int) -> int:
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        return count

    ans = 0
    for i in range(len(s)):
        ans += expand(i, i)      # Odd length
        ans += expand(i, i + 1)  # Even length
    return ans
```

---

## 3. Anagrams & Frequency Matching

Two strings are anagrams if their character frequency counts are identical.

### Group Anagrams (LeetCode 49)
Use sorted tuple or frequency tuple as a hash map key:
```python
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for word in strs:
        # 26-element character count tuple as immutable hash key
        count = [0] * 26
        for ch in word:
            count[ord(ch) - ord('a')] += 1
        groups[tuple(count)].append(word)
    return list(groups.values())
```

---

## 4. Substring Search & Rolling Hash (Rabin-Karp)

When searching for pattern $P$ of length $m$ inside text $T$ of length $n$:
- Standard slice comparison takes $O(n \cdot m)$.
- Rabin-Karp computes a rolling polynomial hash in $O(1)$ per step, reducing expected time to $O(n + m)$.

```python
def str_str(haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)
    if m == 0:
        return 0
    if n < m:
        return -1

    base = 31
    mod = 10**9 + 7
    
    needle_hash = 0
    window_hash = 0
    power = 1  # base^(m-1) % mod

    for i in range(m):
        needle_hash = (needle_hash * base + ord(needle[i])) % mod
        window_hash = (window_hash * base + ord(haystack[i])) % mod
        if i < m - 1:
            power = (power * base) % mod

    for i in range(n - m + 1):
        if window_hash == needle_hash:
            if haystack[i:i + m] == needle:
                return i
        if i + m < n:
            window_hash = (window_hash - ord(haystack[i]) * power) % mod
            window_hash = (window_hash * base + ord(haystack[i + m])) % mod
            window_hash = (window_hash + mod) % mod
            
    return -1
```
