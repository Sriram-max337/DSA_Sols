class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        HM = {}
        def traverse_triangle(x,y):
            if x == 0 and y == 0:
                return triangle[x][y]
                
            if x < 0 or y < 0 or y > x:
                return float("inf")

            if (x,y) not in HM:
                HM[(x,y)] = triangle[x][y] + min(traverse_triangle(x-1,y),traverse_triangle(x-1,y-1))

            return HM[(x,y)]

        last_row = len(triangle)-1
        min_sum = float("inf")

        for i in range(len(triangle[last_row])):
            min_sum = min(min_sum, traverse_triangle(last_row, i))

        return min_sum