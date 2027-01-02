# Dynamic Programming Patterns

Notes on DP identification, state transitions, and common problem archetypes.

---

## 1. When to Use DP

1. **Optimal Substructure:** Optimal solution to problem contains optimal solutions to subproblems.
2. **Overlapping Subproblems:** Subproblems repeat many times during naive recursion.

---

## 2. 1D Dynamic Programming

### House Robber (LeetCode 198)
State transition: `dp[i] = max(dp[i-1], dp[i-2] + nums[i])`
Space optimization to $O(1)$:
```python
def rob(nums):
    rob1, rob2 = 0, 0
    for n in nums:
        temp = max(n + rob1, rob2)
        rob1 = rob2
        rob2 = temp
    return rob2
```

### Coin Change (Unbounded Knapsack - LeetCode 322)
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```

---

## 3. 2D Grid DP

### Unique Paths (LeetCode 62)
Transition: `dp[r][c] = dp[r-1][c] + dp[r][c-1]`
Can be compressed to a single row:
```python
def unique_paths(m, n):
    row = [1] * n
    for _ in range(m - 1):
        for j in range(1, n):
            row[j] += row[j - 1]
    return row[-1]
```

---

## 4. Longest Common Subsequence (LCS)

For two strings `text1` and `text2`:
- If `text1[i] == text2[j]`: `dp[i][j] = 1 + dp[i-1][j-1]`
- Else: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`
