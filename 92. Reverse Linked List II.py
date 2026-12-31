# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if not head or left == right:
            return head

        prev = None
        node = head
        val = head
        x = 0
        left_ll = None
        right_ll = None
        mid_ll = None

        while node:
            x+=1
            if x == left - 1:
                left_ll = node

            if x == right + 1:
                right_ll = node

            if left <= x <= right:
                if x == left:
                    mid_ll = node
                val = node
                nxt = val.next
                val.next = prev
                prev = val
                val = nxt
                node = nxt
            else:
                node = node.next

        mid_ll.next = right_ll
        if left_ll:
            left_ll.next = prev
            return head
        return prev