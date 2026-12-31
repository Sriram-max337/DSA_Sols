# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head:
            return

        prev = None
        nxt = None
        node = head
        val = head
        start_node = node
        ll_tail = None
        end_ll = None
        x = 0

        while node:
            x += 1
            if x == k:
                grp_start = start_node
                end_node = node
                while start_node:
                    #reverse upto the end node
                    if prev == end_node:
                        break

                    val = start_node
                    nxt = val.next
                    val.next = prev
                    prev = val
                    val = nxt
                    start_node = nxt

                #connect the tails
                grp_start.next = nxt
                if ll_tail:
                    ll_tail.next = end_node
                else:
                    head = end_node

                #update the starting node and tail
                start_node = nxt
                ll_tail = grp_start
                prev = None
                x = 0
                node = nxt
                continue

            node = node.next
        
        return head