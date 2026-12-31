"""146. LRU Cache
https://neetcode.io/problems/lru-cache
https://leetcode.com/problems/lru-cache/

get and put must both run in O(1) average time.
Run with: python3 lru_cache.py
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
        self.cache = {}

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.add(node)
            return node.value
        return -1

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add(self, node):
        self.head.next.prev = node
        node.next = self.head.next
        self.head.next = node
        node.prev = self.head

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.add(node)
            return
        if len(self.cache) == self.capacity:
            lru = self.tail.prev
            self.remove(lru)
            del self.cache[lru.key]

        node = Node(key, value)
        self.cache[key] = node
        self.add(node)
        return


TESTS = [
    (
        ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
        [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
        [None, None, None, 1, None, -1, None, -1, 3, 4],
    ),
    (
        ["LRUCache", "put", "put", "put", "put", "get", "get", "get"],
        [[2], [1, 1], [2, 2], [1, 10], [3, 3], [2], [1], [3]],
        [None, None, None, None, None, -1, 10, 3],
    ),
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
