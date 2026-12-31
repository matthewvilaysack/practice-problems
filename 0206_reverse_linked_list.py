# 206. Reverse Linked List
# Recurse to the last node, then flip one arrow on the way back up.
# Time O(n). Space O(n) for the recursion stack.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverseList(head):
    if head is None or head.next is None:
        return head
    new_head = reverseList(head.next)
    head.next.next = head
    head.next = None
    return new_head


def build(vals):
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


print(to_list(reverseList(build([1, 2, 3]))))   # [3, 2, 1]
print(to_list(reverseList(build([1]))))         # [1]
print(to_list(reverseList(build([]))))          # []
