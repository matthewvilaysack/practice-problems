class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj = [[] for _ in range(numCourses)]
        for course, prerequisite in prerequisites:
            adj[course].append(prerequisite)

        state = [0] * numCourses
        order = []

        def has_cycle(i):
            state[i] = 1

            for next_node in adj[i]:
                if state[next_node] == 1:
                    return True
                if state[next_node] == 0 and has_cycle(next_node):
                    return True
            state[i] = 2
            order.append(i)
            return False

        for i in range(numCourses):
            if state[i] == 0:
                if has_cycle(i):
                    return []
        return order


print(Solution().findOrder(2, [[1, 0]]))
print(Solution().findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
print(Solution().findOrder(2, [[1, 0], [0, 1]]))
print(Solution().findOrder(1, [[0, 0]]))
print(Solution().findOrder(3, []))
