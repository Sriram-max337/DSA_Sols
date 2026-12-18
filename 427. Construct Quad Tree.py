# Definition for a QuadTree node.
"""class Node:
#     def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
#         self.val = val
#         self.isLeaf = isLeaf
#         self.topLeft = topLeft
#         self.topRight = topRight
#         self.bottomLeft = bottomLeft
#         self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def QuadTree(row, col, size):
            ref_ele = grid[row][col]
            for i in range(row, row+size):
                for j in range(col, col+size):
                    if grid[i][j] != ref_ele:
                        node = Node()
                        node.isLeaf = False
                        node.val = None
                        div = int(4 ** 0.5)
                        node.topLeft = QuadTree(row, col, size//div)
                        node.topRight = QuadTree(row, col+size//div, size//div)
                        node.bottomLeft = QuadTree(row+size//div,col, size//div)
                        node.bottomRight = QuadTree(row+size//div, col+size//div, size//div) 
                        return node
            else:
                leaf = Node()
                leaf.isLeaf = True
                leaf.val = ref_ele
                leaf.topLeft = None
                leaf.topRight = None
                leaf.bottomLeft = None
                leaf.bottomRight = None
                return leaf

        return QuadTree(0,0,len(grid))