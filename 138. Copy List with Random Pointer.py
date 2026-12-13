"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        HM = {}
        node = head

        while node:
            HM[node] = Node(node.val)
            node = node.next

        new_node = head
        while new_node:
            HM[new_node].next = HM.get(new_node.next)
            HM[new_node].random = HM.get(new_node.random)
            new_node = new_node.next

        return HM.get(head)
                                                                           