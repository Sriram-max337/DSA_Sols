class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        HM = {}

        def MPS(x,y):
            if x == 0 and y == 0:
                return grid[x][y]

            if x < 0 or y < 0:
                return float("inf")

            if (x,y) not in HM:
                HM[(x,y)] = grid[x][y] + min(MPS(x-1,y),MPS(x,y-1))

            return HM[(x,y)]

        
        min_path_sum = MPS(m-1,n-1)

        return min_path_sum