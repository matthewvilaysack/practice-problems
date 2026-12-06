"""146. LRU Cache
https://neetcode.io/problems/lru-cache
https://leetcode.com/problems/lru-cache/

get and put must both run in O(1) average time.
Run with: python3 design/lru_cache.py
"""


class Node:
    def __init__(self, key, value):
        self.value = value
        self.key = key
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.tail = Node(-1, -1)
        self.head = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


TESTS = [
    # (operations, arguments, expected), the same shape LeetCode shows
    (
        ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
        [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
        [None, None, None, 1, None, -1, None, -1, 3, 4],
    ),
    # updating an existing key refreshes it, so 2 is the one evicted
    (
        ["LRUCache", "put", "put", "put", "put", "get", "get", "get"],
        [[2], [1, 1], [2, 2], [1, 10], [3, 3], [2], [1], [3]],
        [None, None, None, None, None, -1, 10, 3],
    ),
    # capacity of one
    (
        ["LRUCache", "put", "put", "get", "get"],
        [[1], [1, 1], [2, 2], [1], [2]],
        [None, None, None, -1, 2],
    ),
]


def run(cache_class=LRUCache):
    passed = 0
    for i, (ops, args, expected) in enumerate(TESTS, 1):
        cache = cache_class(*args[0])
        got = [None] + [getattr(cache, op)(*a) for op, a in zip(ops[1:], args[1:])]
        if got == expected:
            passed += 1
            print(f"ok    #{i}")
        else:
            print(f"FAIL  #{i}  expected={expected}  got={got}")
    print(f"{passed}/{len(TESTS)} passed")
    return passed == len(TESTS)


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
