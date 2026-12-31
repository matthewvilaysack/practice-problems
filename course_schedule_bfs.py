from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        completed = 0

        for course, prereq in prerequisites:
            adj[prereq].append(course)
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


print(Solution().canFinish(2, [[1, 0]]))
print(Solution().canFinish(2, [[1, 0], [0, 1]]))
print(Solution().canFinish(1, [[0, 0]]))
print(Solution().canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
print(Solution().canFinish(3, []))
print(Solution().canFinish(3, [[0, 1], [0, 2]]))
