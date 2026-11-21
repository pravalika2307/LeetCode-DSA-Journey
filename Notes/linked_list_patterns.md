# Linked List Patterns

Notes and common templates for Singly and Doubly Linked List problems in Python.

---

## 1. Core Principles

- Linked lists consist of nodes with `val` and `next` pointers.
- Accessing the $k$-th element is $O(k)$, but inserting or deleting a node when given its predecessor is $O(1)$.
- **Key Techniques:**
  1. **Dummy / Sentinel Node:** Eliminates edge cases when modifying the list head or handling empty lists.
  2. **Fast & Slow Pointers (Floyd's Algorithm):** Finds middle node, detects cycles, and detects cycle entry points.
  3. **In-Place Pointer Reversal:** Standard three-pointer iteration (`prev`, `curr`, `nxt`).

---

## 2. In-Place Reversal Pattern

### Reverse Entire Linked List (LeetCode 206)
```python
def reverse_list(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

### Reverse Nodes in k-Group (LeetCode 25)
```python
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy
    
    while True:
        # Check if k nodes remain
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next
        
        # Reverse group
        prev, curr = kth.next, group_prev.next
        while curr != group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
            
        # Re-link boundaries
        tmp = group_prev.next
        group_prev.next = kth
        group_prev = tmp
```

---

## 3. Fast & Slow Pointer Patterns

### Middle of the Linked List (LeetCode 876)
```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### Linked List Cycle Detection & Entry (LeetCode 141 & 142)
```python
def detect_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            # Cycle detected: find entry node
            entry = head
            while entry != slow:
                entry = entry.next
                slow = slow.next
            return entry
    return None
```

---

## 4. Sentinel / Dummy Node Construction

### Merge Two Sorted Lists (LeetCode 21)
```python
def merge_two_lists(list1, list2):
    dummy = ListNode(0)
    tail = dummy
    
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
        
    tail.next = list1 if list1 else list2
    return dummy.next
```

### Remove Nth Node From End of List (LeetCode 19)
Advance `fast` by $n + 1$ steps from `dummy` to position `slow` right before the target node.
```python
def remove_nth_from_end(head, n: int):
    dummy = ListNode(0, head)
    slow = fast = dummy
    
    for _ in range(n + 1):
        fast = fast.next
        
    while fast:
        slow = slow.next
        fast = fast.next
        
    slow.next = slow.next.next
    return dummy.next
```
