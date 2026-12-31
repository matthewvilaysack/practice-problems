# 2. Add Two Numbers
# Walk both lists together, adding the two digits plus carry. Keep going while a carry is left.
# Time O(n), where n is the length of the longer list. Space O(n) for the answer list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def addTwoNumbers(l1, l2):
    dummy = ListNode()
    cur = dummy
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry = total // 10
        cur.next = ListNode(total % 10)
        cur = cur.next
    return dummy.next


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


print(to_list(addTwoNumbers(build([2, 4, 3]), build([5, 6, 4]))))   # [7, 0, 8]
print(to_list(addTwoNumbers(build([5]), build([5]))))               # [0, 1], the last carry gets its own node
print(to_list(addTwoNumbers(build([9, 9, 9]), build([1]))))         # [0, 0, 0, 1], different lengths
