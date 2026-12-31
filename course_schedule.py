class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for course, prerequisite in prerequisites:
            adj[course].append(prerequisite)
        path = [False] * numCourses
        visited = [False] * numCourses

        def has_cycle(i):
            path[i] = True
            visited[i] = True

            for next_node in adj[i]:
                if path[next_node]:
                    return True
                if not visited[next_node] and has_cycle(next_node):
                    return True
            path[i] = False
            return False

        for i in range(numCourses):
            if not visited[i] and has_cycle(i):
                return False
        return True


print(Solution().canFinish(2, [[1, 0]]))
print(Solution().canFinish(2, [[1, 0], [0, 1]]))
print(Solution().canFinish(1, [[0, 0]]))
print(Solution().canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
print(Solution().canFinish(3, []))
