# 207. Course Schedule
# BFS topological sort (Kahn's algorithm): start from the courses with no prerequisites and
# peel them off; every course gets completed only if the prerequisite graph has no cycle.
# Time O(V + E). Space O(V + E) for the adjacency list and the queue.
from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # O(V+E) BFS soln
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        completed = 0

        for course, prereq in prerequisites:
            adj[prereq].append(course)  # course has an incoming edge from prereq
            indegree[course] += 1

        q = deque([i for i in range(numCourses) if indegree[i] == 0])
        while q:
            course = q.popleft()
            completed += 1

            for neighbor in adj[course]:
                indegree[neighbor] -= 1
                if (indegree[neighbor]) == 0:
                    q.append(neighbor)

        return numCourses == completed


print(Solution().canFinish(2, [[1, 0]]))  # True
print(Solution().canFinish(2, [[1, 0], [0, 1]]))  # False, 0 and 1 need each other
print(Solution().canFinish(1, [[0, 0]]))  # False, requires itself
print(Solution().canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))  # True, a diamond
print(Solution().canFinish(3, []))  # True, no prerequisites
print(Solution().canFinish(3, [[0, 1], [0, 2]]))  # True, 0 needs both 1 and 2
