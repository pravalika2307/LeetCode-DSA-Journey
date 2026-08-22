# Two Pointers Patterns

Notes and common templates for Two-Pointer techniques in Python.

---

## 1. Core Principles

Two-pointer techniques reduce time complexity from $O(n^2)$ to $O(n)$ by leveraging sorted order, directional invariants, or step-size differences.

### Primary Categorization:
1. **Opposite-Direction Pointers:** One at start, one at end; move towards the center (e.g., Two Sum on sorted array, Container With Most Water, Trapping Rain Water).
2. **Same-Direction (Fast & Slow) Pointers:** Both start at the beginning; one advances faster or selectively (e.g., Remove Duplicates, Move Zeroes, Cycle Detection).
3. **Expand Around Center:** Start together and move outward (e.g., Longest Palindromic Substring).

---

## 2. Opposite-Direction Pointers

### Two Sum on Sorted Array (LeetCode 167)
```python
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []
```

### 3Sum (LeetCode 15)
Sort first, fix one element, and apply two pointers on the remainder while skipping duplicates.
```python
def three_sum(nums):
    nums.sort()
    res = []
    n = len(nums)
    
    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
            
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                res.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
                
    return res
```

### Container With Most Water (LeetCode 11)
Always advance the pointer with the smaller height, since the width is shrinking and keeping the shorter line cannot yield a larger area.
```python
def max_area(height):
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        max_water = max(max_water, width * h)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_water
```

---

## 3. Same-Direction (Reader/Writer) Pointers

### Remove Duplicates from Sorted Array (LeetCode 26)
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    slow = 0  # Points to last unique element
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1
```

---

## 4. Trapping Rain Water (LeetCode 42)

Maintain running maximums `left_max` and `right_max` from both sides.
```python
def trap(height):
    if not height:
        return 0
    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]
    water = 0
    
    while left < right:
        if left_max <= right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            
    return water
```
