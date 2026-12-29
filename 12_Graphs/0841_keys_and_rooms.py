# LeetCode: 841
# Title: Keys and Rooms
# Difficulty: Medium
# Pattern: Graph BFS / DFS
# Time Complexity: O(N + K) where K is number of keys
# Space Complexity: O(N)

from typing import List


class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        visited = set([0])
        stack = [0]
        while stack:
            curr = stack.pop()
            for key in rooms[curr]:
                if key not in visited:
                    visited.add(key)
                    stack.append(key)
        return len(visited) == len(rooms)
