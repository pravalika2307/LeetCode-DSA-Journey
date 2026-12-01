# LeetCode: 901
# Title: Online Stock Span
# Difficulty: Medium
# Pattern: Monotonic Stack
# Time Complexity: O(1) amortized per next()
# Space Complexity: O(n)


class StockSpanner:
    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
