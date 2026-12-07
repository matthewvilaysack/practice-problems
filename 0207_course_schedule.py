# 207. Course Schedule
# DFS cycle detection: the courses can all be finished only if the prerequisite graph has no cycle.
# path marks the courses on the current DFS path, visited marks the ones already fully explored.
# Time O(V + E). Space O(V + E) for the adjacency list and the recursion stack.


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for course, prerequisite in prerequisites:
            adj[course].append(prerequisite)
        # numCourses = 2, prerequisites = [[1, 0]]
        # numCourses = 2, prerequisites = [[1, 0], [0, 1]]
        # [[1, 1]]
        # 0 -> 1 -> 0
        path = [False] * numCourses
        visited = [False] * numCourses

        def has_cycle(i):
            path[i] = True
            visited[i] = True

            # Completing the next courses
            for next_node in adj[i]:
                # neighbor on current path
                if path[next_node]:
                    return True
                # Not explored yet,
                # explore it; if a cycle is found down there, pass it up
                if not visited[next_node] and has_cycle(next_node):
                    return True
            path[i] = False
            return False

        # Try to check if there is a cycle starting from course i
        for i in range(numCourses):
            if not visited[i]:
                if has_cycle(i):
                    return False
        return True


print(Solution().canFinish(2, [[1, 0]]))  # True
print(Solution().canFinish(2, [[1, 0], [0, 1]]))  # False, 0 and 1 need each other
print(Solution().canFinish(1, [[0, 0]]))  # False, requires itself
print(Solution().canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))  # True, a diamond
print(Solution().canFinish(3, []))  # True, no prerequisites
